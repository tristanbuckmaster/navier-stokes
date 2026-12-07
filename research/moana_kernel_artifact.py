"""Bounded immutable Linux snapshots for explicitly approved native kernels.

This freezes the selected shared object only. It does not authenticate a
publisher, sandbox native code, or freeze dynamic-loader dependencies.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import os
import stat
import sys
import threading
from types import ModuleType


DEFAULT_ARTIFACT_BYTES = 64 * 1024 * 1024
MAX_ARTIFACT_BYTES = 256 * 1024 * 1024
MAX_PROCESS_ARTIFACTS = 64
MAX_PROCESS_ARTIFACT_BYTES = 256 * 1024 * 1024
COPY_CHUNK_BYTES = 64 * 1024
# Linux UAPI include/uapi/linux/fcntl.h and asm-generic/fcntl.h. Some
# statically linked Python builds omit these named constants while exposing
# fcntl itself. The numeric ABI is fixed; kernel rejection still fails closed.
LINUX_F_ADD_SEALS = 1033
LINUX_F_GET_SEALS = 1034
REQUIRED_SEALS = 0x0001 | 0x0002 | 0x0004 | 0x0008


class ArtifactError(RuntimeError):
    pass


@dataclass(frozen=True)
class NativeArtifactIdentity:
    """Approval must bind sha256/size or read snapshot_path, not source_path.

    source_* metadata describe the descriptor opened before copying. They
    identify its provenance; they do not authenticate or freeze that source.
    snapshot_path identifies the sealed bytes that will be passed to dlopen.
    """
    source_path: str
    snapshot_path: str
    sha256: str
    size_bytes: int
    source_device: int
    source_inode: int
    source_mode: int
    source_mtime_ns: int
    snapshot_mode: int
    seals: int


# Package-relative and script imports can load this source under two names.
# They must share one budget and one retained-fd registry in the interpreter.
_REGISTRY_NAME = "_moana_native_artifact_budget_v1"
_new_registry = ModuleType(_REGISTRY_NAME)
_new_registry.lock = threading.Lock()
_new_registry.reserved_count = 0
_new_registry.reserved_bytes = 0
_new_registry.retained = []
_registry = sys.modules.setdefault(_REGISTRY_NAME, _new_registry)
_budget_lock = _registry.lock
_retained = _registry.retained
del _new_registry


def native_artifact_usage():
    """Interpreter-wide counts (process-wide for one interpreter); no paths/bytes."""
    with _budget_lock:
        return {"reserved_count": _registry.reserved_count, "reserved_bytes": _registry.reserved_bytes,
                "retained_count": len(_retained),
                "retained_bytes": sum(item.identity.size_bytes for item in _retained),
                "max_count": MAX_PROCESS_ARTIFACTS,
                "max_bytes": MAX_PROCESS_ARTIFACT_BYTES}


def _reserve(size):
    with _budget_lock:
        if (_registry.reserved_count + 1 > MAX_PROCESS_ARTIFACTS
                or _registry.reserved_bytes + size > MAX_PROCESS_ARTIFACT_BYTES):
            raise ArtifactError("native artifact process budget exhausted")
        _registry.reserved_count += 1
        _registry.reserved_bytes += size


def _release(size):
    with _budget_lock:
        _registry.reserved_count -= 1
        _registry.reserved_bytes -= size


class _SealedArtifact:
    def __init__(self, descriptor, identity):
        self._descriptor = descriptor
        self.identity = identity
        self._retained = False
        self._closed = False

    def retain_for_loader(self):
        """Pin this alias before any loader call, including a failed attempt.

        ctypes does not promise dlclose on garbage collection. Reusing a proc-fd
        pathname can otherwise select a prior cached mapping. No automatic
        unmapping is attempted. Retention is bounded per interpreter above.
        """
        with _budget_lock:
            if self._closed or self._retained:
                raise ArtifactError("artifact is closed or already retained")
            _retained.append(self)
            self._retained = True

    def close_if_unloaded(self):
        with _budget_lock:
            if self._closed or self._retained:
                return
            self._closed = True
        try:
            os.close(self._descriptor)
        finally:
            _release(self.identity.size_bytes)


def snapshot_native_artifact(path, max_bytes=DEFAULT_ARTIFACT_BYTES):
    """Copy a bounded regular file, seal it, and return the exact load identity.

    Use close_if_unloaded in a finally block. Once retain_for_loader is called,
    the descriptor and reservation deliberately persist until process exit.
    All transient failures release descriptors and reservation capacity.
    """
    if type(path) is not str or not path or "\0" in path or len(path) > 4096:
        raise ArtifactError("native source must be a bounded nonempty path string")
    if type(max_bytes) is not int or not 1 <= max_bytes <= MAX_ARTIFACT_BYTES:
        raise ArtifactError("invalid native artifact byte limit")
    if sys.platform != "linux" or not hasattr(os, "memfd_create"):
        raise ArtifactError("immutable native artifacts require Linux memfd sealing")
    try:
        import fcntl
        flags = os.MFD_CLOEXEC | os.MFD_ALLOW_SEALING
    except (ImportError, AttributeError) as exc:
        raise ArtifactError("required memfd seals are unavailable") from exc

    source = descriptor = None
    reserved_size = None
    try:
        # Nonblocking open prevents a FIFO from blocking before fstat rejects it.
        source = os.open(path, os.O_RDONLY | os.O_CLOEXEC | os.O_NONBLOCK)
        info = os.fstat(source)
        if not stat.S_ISREG(info.st_mode):
            raise ArtifactError("native source is not a regular file")
        if not 1 <= info.st_size <= max_bytes:
            raise ArtifactError("native source size is outside the artifact byte limit")
        _reserve(info.st_size)
        reserved_size = info.st_size
        descriptor = os.memfd_create("moana-kernel", flags)
        digest = hashlib.sha256()
        remaining = info.st_size
        while remaining:
            chunk = os.read(source, min(COPY_CHUNK_BYTES, remaining))
            if not chunk:
                raise ArtifactError("native source shrank during snapshot")
            digest.update(chunk)
            written = 0
            while written < len(chunk):
                amount = os.write(descriptor, chunk[written:])
                if amount <= 0:
                    raise ArtifactError("native snapshot write made no progress")
                written += amount
            remaining -= len(chunk)
        if os.read(source, 1):
            raise ArtifactError("native source grew during snapshot")
        os.fchmod(descriptor, 0o500)
        fcntl.fcntl(descriptor, LINUX_F_ADD_SEALS, REQUIRED_SEALS)
        applied = fcntl.fcntl(descriptor, LINUX_F_GET_SEALS)
        if applied & REQUIRED_SEALS != REQUIRED_SEALS:
            raise ArtifactError("native snapshot did not retain every required seal")
        os.lseek(descriptor, 0, os.SEEK_SET)
        alias = "/proc/self/fd/" + str(descriptor)
        # Ensure the alias resolves to this descriptor before giving it to a
        # verifier. A missing/unavailable procfs is a hard denial, never fallback.
        alias_info, snapshot_info = os.stat(alias), os.fstat(descriptor)
        if (alias_info.st_dev, alias_info.st_ino) != (snapshot_info.st_dev, snapshot_info.st_ino):
            raise ArtifactError("native snapshot alias does not identify the sealed descriptor")
        identity = NativeArtifactIdentity(
            path, alias, digest.hexdigest(), info.st_size, info.st_dev, info.st_ino,
            stat.S_IMODE(info.st_mode), info.st_mtime_ns,
            stat.S_IMODE(snapshot_info.st_mode), applied)
        closing_source, source = source, None
        os.close(closing_source)
        artifact = _SealedArtifact(descriptor, identity)
        descriptor = None
        reserved_size = None
        return artifact
    except OSError as exc:
        raise ArtifactError("immutable native artifact creation failed") from exc
    finally:
        try:
            if source is not None:
                os.close(source)
        finally:
            try:
                if descriptor is not None:
                    os.close(descriptor)
            finally:
                if reserved_size is not None:
                    _release(reserved_size)
