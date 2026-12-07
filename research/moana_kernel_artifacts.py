"""Digest-verified Linux artifact snapshots for the Moana native bridge.

The host verifier must authenticate the returned SHA-256, for example against
a signed manifest. This module checks captured bytes against that digest; it
does not establish signer trust or sandbox native code.
"""
from __future__ import annotations

import ctypes
import hashlib
import os
import re
import stat
import sys
import tempfile
import weakref
from dataclasses import asdict, dataclass, field
from pathlib import Path

from moana_kernel_loader import KernelError, KernelManager
from moana_kernel_artifact import ArtifactError, snapshot_native_artifact


_SHA256 = re.compile(r"[0-9a-f]{64}\Z")
_CHUNK_BYTES = 64 * 1024
_MAX_CONFIG_BYTES = 256 * 1024 * 1024
DEFAULT_ARTIFACT_BYTES = 16 * 1024 * 1024
DEFAULT_TOTAL_BYTES = 64 * 1024 * 1024
DEFAULT_ARTIFACT_COUNT = 8
_DEFAULT_NATIVE_LIBRARY_LOADER = ctypes.CDLL


@dataclass(frozen=True)
class _Artifact:
    source_path: str
    path: str
    sha256: str
    size_bytes: int
    owner: tempfile.TemporaryDirectory = field(repr=False, compare=False)

    def receipt(self):
        return {
            "source_path": self.source_path,
            "artifact_path": self.path,
            "sha256": self.sha256,
            "size_bytes": self.size_bytes,
        }


def _regular_source(path: str):
    # O_NONBLOCK prevents a FIFO from blocking before fstat can reject it.
    # Parent-directory symlinks and hostile same-UID changes are not isolated.
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
    fd = os.open(path, flags)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise KernelError("kernel artifact source must be a regular file")
        return os.fdopen(fd, "rb")
    except BaseException:
        os.close(fd)
        raise


def _copy_and_hash(source, destination, limit: int):
    digest = hashlib.sha256()
    size = 0
    while True:
        # One extra byte detects growth beyond the limit without an unbounded
        # allocation or trusting an earlier stat size.
        chunk = source.read(min(_CHUNK_BYTES, limit - size + 1))
        if not chunk:
            break
        size += len(chunk)
        if size > limit:
            raise KernelError("kernel artifact exceeds configured byte budget")
        digest.update(chunk)
        if destination is not None:
            destination.write(chunk)
    if size == 0:
        raise KernelError("kernel artifact source is empty")
    return digest.hexdigest(), size


class DigestVerifiedKernelManager(KernelManager):
    """Load bounded captured bytes authenticated by a host digest verifier.

    ``digest_verifier(absolute_source_path)`` must return exactly 64 lowercase
    hexadecimal SHA-256 characters, not a Boolean or a hash computed without
    authenticating a trusted manifest. A changed source is never loaded in
    place: each new digest has a unique private directory and read-only file.

    The inherited single native-operation slot covers verification, capture,
    loading, ABI inspection, self-test and publication. Old handles retain
    their artifact directories through a reference on their CDLL object.

    The cache is bounded for the manager's lifetime, including authenticated
    candidates whose ABI/self-test later fails. No forced dlclose is attempted.
    With the default ctypes loader, the final approved bytes are additionally
    sealed in a memfd and their digest checked before dlopen. Selected-object
    filesystem replacement cannot alter that load. Native threads, transitive
    dependencies, and explicitly injected loader adapters remain outside this
    protection. Sealed descriptors have separate process-wide retention caps.
    """

    def __init__(
        self,
        *,
        digest_verifier,
        max_artifact_bytes: int = DEFAULT_ARTIFACT_BYTES,
        max_total_bytes: int = DEFAULT_TOTAL_BYTES,
        max_artifacts: int = DEFAULT_ARTIFACT_COUNT,
        staging_parent: str | Path | None = None,
        library_loader=_DEFAULT_NATIVE_LIBRARY_LOADER,
        **manager_options,
    ):
        if not sys.platform.startswith("linux") or any(
            not hasattr(os, name) for name in ("O_NOFOLLOW", "O_NONBLOCK", "O_CLOEXEC")
        ):
            raise KernelError("digest-verified artifact loading requires Linux file semantics")
        if not callable(digest_verifier):
            raise ValueError("digest_verifier must be callable")
        if not callable(library_loader):
            raise ValueError("library_loader must be callable")
        for name, value, maximum in (
            ("max_artifact_bytes", max_artifact_bytes, _MAX_CONFIG_BYTES),
            ("max_total_bytes", max_total_bytes, _MAX_CONFIG_BYTES),
            ("max_artifacts", max_artifacts, 64),
        ):
            if type(value) is not int or not 1 <= value <= maximum:
                raise ValueError(f"{name} must be an integer in [1, {maximum}]")
        self._digest_verifier = digest_verifier
        self._native_library_loader = library_loader
        self._max_artifact_bytes = max_artifact_bytes
        self._max_total_bytes = max_total_bytes
        self._max_artifacts = max_artifacts
        self._staging_parent = staging_parent
        self._artifacts: dict[str, _Artifact] = {}
        super().__init__(
            library_loader=self._load_snapshot,
            manifest_verifier=self._is_snapshot,
            **manager_options,
        )

    def _is_snapshot(self, path):
        with self._lock:
            return any(artifact.path == path for artifact in self._artifacts.values())

    def _load_snapshot(self, path):
        with self._lock:
            artifact = next((item for item in self._artifacts.values() if item.path == path), None)
        if artifact is None:
            raise KernelError("native loader received an unverified artifact path")
        # Detect accidental changes to our private cache before invoking native
        # code. This is not protection against a hostile writer racing dlopen.
        with _regular_source(path) as source:
            digest, size = _copy_and_hash(source, None, self._max_artifact_bytes)
        if digest != artifact.sha256 or size != artifact.size_bytes:
            raise KernelError("staged kernel artifact changed after verification")
        if self._native_library_loader is _DEFAULT_NATIVE_LIBRARY_LOADER:
            snapshot = None
            try:
                snapshot = snapshot_native_artifact(path, self._max_artifact_bytes)
                identity = snapshot.identity
                if identity.sha256 != artifact.sha256 or identity.size_bytes != artifact.size_bytes:
                    raise KernelError("sealed kernel bytes do not match authenticated digest")
                snapshot.retain_for_loader()
                library = self._native_library_loader(identity.snapshot_path)
                library._moana_native_artifact_identity = identity
            except ArtifactError as exc:
                raise KernelError(str(exc)) from exc
            finally:
                if snapshot is not None:
                    snapshot.close_if_unloaded()
        else:
            # Explicit injected adapters are trusted caller code. Their file
            # handling is not represented as immutable native loading.
            library = self._native_library_loader(path)
        # A leased handle can outlive the manager. Keep the snapshot's temporary
        # directory alive with the actual library object, not only its manager.
        library._moana_verified_artifact = artifact
        return library

    def _load_candidate(self, source_path):
        try:
            source_path = os.path.abspath(os.fspath(source_path))
        except (TypeError, ValueError) as exc:
            raise KernelError("kernel source path must be a filesystem path") from exc
        if type(source_path) is not str:
            raise KernelError("kernel source path must be text")
        try:
            expected = self._digest_verifier(source_path)
        except Exception as exc:
            raise KernelError("authenticated artifact digest verifier failed") from exc
        if type(expected) is not str or _SHA256.fullmatch(expected) is None:
            raise KernelError("artifact verifier must return an authenticated lowercase SHA-256")

        with self._lock:
            artifact = self._artifacts.get(expected)
            if artifact is None and len(self._artifacts) >= self._max_artifacts:
                raise KernelError("kernel artifact count budget exhausted")
            retained_bytes = sum(item.size_bytes for item in self._artifacts.values())
        capture_limit = self._max_artifact_bytes
        if artifact is None:
            capture_limit = min(capture_limit, self._max_total_bytes - retained_bytes)
        if capture_limit <= 0:
            raise KernelError("kernel artifact total byte budget exhausted")

        owner = None
        try:
            with _regular_source(source_path) as source:
                size_hint = os.fstat(source.fileno()).st_size
                if size_hint > capture_limit:
                    raise KernelError("kernel artifact exceeds configured byte budget")
                if artifact is None:
                    owner = tempfile.TemporaryDirectory(
                        prefix="moana-kernel-", dir=self._staging_parent,
                    )
                    # A hidden pending file is not a loadable registry entry.
                    # O_EXCL prevents replacing any existing staging file.
                    pending = Path(owner.name) / "capture.pending"
                    fd = os.open(pending, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC, 0o600)
                    try:
                        destination = os.fdopen(fd, "wb")
                    except BaseException:
                        # fdopen transfers ownership only after it succeeds.
                        os.close(fd)
                        raise
                    with destination:
                        actual, size = _copy_and_hash(source, destination, capture_limit)
                else:
                    actual, size = _copy_and_hash(source, None, capture_limit)
            if actual != expected:
                raise KernelError("captured kernel bytes do not match authenticated digest")
            if artifact is None:
                final_path = Path(owner.name) / f"{expected}.so"
                os.chmod(pending, 0o400)
                # link is an atomic, exclusive publication of the verified
                # inode; it never overwrites an existing digest pathname.
                os.link(pending, final_path, follow_symlinks=False)
                pending.unlink()
                artifact = _Artifact(source_path, str(final_path), expected, size, owner)
                # Artifact lifetime intentionally owns directory lifetime. Make
                # that ownership explicit rather than relying on a temporary
                # directory's warning-producing implicit finalizer.
                weakref.finalize(artifact, owner.cleanup)
                with self._lock:
                    self._artifacts[expected] = artifact
                owner = None  # Lifetime is now held by the cached artifact.
        except OSError as exc:
            raise KernelError("unable to capture a regular kernel artifact") from exc
        finally:
            if owner is not None:
                owner.cleanup()

        # KernelManager.swap holds the same gate before reaching this override.
        # Its verifier now checks our already authenticated snapshot identity.
        handle = super()._load_candidate(artifact.path)
        handle.artifact_identity = getattr(handle.library, "_moana_native_artifact_identity", None)
        return handle

    @property
    def current_artifact(self):
        """Copy of the active captured-artifact identity, or None."""
        with self._lock:
            if self._current is None:
                return None
            receipt = self._current.library._moana_verified_artifact.receipt()
            if self._current.artifact_identity is not None:
                receipt["immutable_snapshot"] = asdict(self._current.artifact_identity)
            return receipt

    @property
    def artifact_count(self):
        with self._lock:
            return len(self._artifacts)

    @property
    def artifact_bytes(self):
        with self._lock:
            return sum(item.size_bytes for item in self._artifacts.values())
