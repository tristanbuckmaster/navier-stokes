"""Fail-closed ctypes loader for versioned Moana Zig kernels."""
from __future__ import annotations

import contextlib
import ctypes
import threading
from dataclasses import dataclass, field

try:
    from .moana_kernel_artifact import (
        ArtifactError, DEFAULT_ARTIFACT_BYTES, MAX_ARTIFACT_BYTES,
        NativeArtifactIdentity, snapshot_native_artifact,
    )
except ImportError:
    from moana_kernel_artifact import (
        ArtifactError, DEFAULT_ARTIFACT_BYTES, MAX_ARTIFACT_BYTES,
        NativeArtifactIdentity, snapshot_native_artifact,
    )


ABI_VERSION = 1
DEFAULT_BUFFER_BYTES = 64 * 1024 * 1024
MAX_BUFFER_BYTES = 256 * 1024 * 1024
_NATIVE_LIBRARY_LOADER = ctypes.CDLL


class KernelError(RuntimeError):
    pass


class KernelBusyError(KernelError):
    """A native operation already owns this manager's single execution slot."""


class _NativeCallGate:
    """One nonblocking slot shared by every generation of one manager."""

    def __init__(self):
        self._lock = threading.Lock()

    @contextlib.contextmanager
    def enter(self):
        if not self._lock.acquire(blocking=False):
            raise KernelBusyError("kernel native operation already in progress")
        try:
            yield
        finally:
            self._lock.release()


class KernelContextV1(ctypes.Structure):
    _fields_ = [
        ("abi_version", ctypes.c_uint32),
        ("flags", ctypes.c_uint32),
        ("input_ptr", ctypes.POINTER(ctypes.c_uint8)),
        ("input_len", ctypes.c_uint64),
        ("output_ptr", ctypes.POINTER(ctypes.c_uint8)),
        ("output_capacity", ctypes.c_uint64),
        ("output_len", ctypes.POINTER(ctypes.c_uint64)),
    ]


SelfTestFn = ctypes.CFUNCTYPE(ctypes.c_int32)
RunFn = ctypes.CFUNCTYPE(ctypes.c_int32, ctypes.POINTER(KernelContextV1))


class KernelV1(ctypes.Structure):
    _fields_ = [
        ("abi_version", ctypes.c_uint32),
        ("struct_size", ctypes.c_uint32),
        ("name", ctypes.c_char_p),
        ("self_test", SelfTestFn),
        ("run", RunFn),
    ]


@dataclass
class KernelHandle:
    library: object
    api: KernelV1
    name: str
    inflight: int = 0
    retired: bool = False
    max_buffer_bytes: int = DEFAULT_BUFFER_BYTES
    artifact_identity: NativeArtifactIdentity | None = None
    _call_gate: _NativeCallGate = field(
        default_factory=_NativeCallGate, repr=False, compare=False,
    )

    def run(
        self, payload: bytes | bytearray | memoryview,
        output_capacity: int | None = None,
    ) -> bytes:
        # ctypes releases the GIL around native calls. A lease pins a module's
        # lifetime but does not prevent other threads from executing it.
        with self._call_gate.enter():
            return self._run(payload, output_capacity)

    def _run(
        self, payload: bytes | bytearray | memoryview,
        output_capacity: int | None,
    ) -> bytes:
        # Validate before copying. bytes(an_integer) allocates that many bytes;
        # custom __bytes__ / __int__ protocols can execute arbitrary code.
        if type(payload) not in (bytes, bytearray, memoryview):
            raise KernelError("payload must be bytes, bytearray, or memoryview")
        if output_capacity is not None and type(output_capacity) is not int:
            raise KernelError("output capacity must be an integer")
        try:
            # An exported view also pins mutable bytearray size through the copy.
            # nbytes, rather than len, handles multidimensional/multi-byte views.
            with memoryview(payload) as view:
                input_size = view.nbytes
                if input_size > self.max_buffer_bytes:
                    raise KernelError("input exceeds configured buffer limit")
                capacity = input_size if output_capacity is None else output_capacity
                if capacity < 0:
                    raise KernelError("output capacity cannot be negative")
                if capacity > self.max_buffer_bytes:
                    raise KernelError("output capacity exceeds configured buffer limit")
                data = payload if type(payload) is bytes else view.tobytes()
        except ValueError as exc:
            raise KernelError("payload memoryview has been released") from exc

        input_storage = (ctypes.c_uint8 * max(1, len(data)))()
        if data:
            ctypes.memmove(input_storage, data, len(data))
        output_storage = (ctypes.c_uint8 * max(1, capacity))()
        output_len = ctypes.c_uint64(0)

        context = KernelContextV1(
            ABI_VERSION,
            0,
            ctypes.cast(input_storage, ctypes.POINTER(ctypes.c_uint8)),
            len(data),
            ctypes.cast(output_storage, ctypes.POINTER(ctypes.c_uint8)),
            capacity,
            ctypes.pointer(output_len),
        )
        status = int(self.api.run(ctypes.byref(context)))
        if status != 0:
            raise KernelError(f"kernel {self.name!r} returned status {status}")
        if output_len.value > capacity:
            raise KernelError("kernel reported output beyond supplied capacity")
        return ctypes.string_at(output_storage, output_len.value)


class KernelManager:
    """Atomically swaps verified modules and leases old handles until drained.

    max_buffer_bytes caps host-side input/output buffers only. It is not an
    execution sandbox and does not constrain allocations made inside native code.

    One run or candidate initialization may execute at a time, including runs
    through retained old handles. Contention raises KernelBusyError immediately;
    the caller must schedule a later retry. This per-manager gate does not cap
    threads spawned inside a plugin or operations in other managers/processes.

    A successful swap retains exactly one previous verified generation for
    rollback. Rollback is single-use and fenced by a monotonic activation epoch;
    it restores the retained module, not a file subsequently found at its path.
    It does not restore plugin data or recheck publisher trust/revocation.

    The validated V1 descriptor and name are copied into host-owned storage.
    A candidate must leave its descriptor and name unchanged across self-test;
    later exported-table edits cannot redirect a retained handle's calls.
    Native code still shares the process and is not sandboxed by this copy.

    Default ctypes loading requires native_artifact_verifier(identity). The
    verifier must approve the identity's sealed snapshot bytes/digest, not only
    its original pathname. A legacy manifest_verifier(path) is accepted only
    with an explicitly injected trusted loader; arbitrary adapters are outside
    the immutable native-loading guarantee. No unsafe native fallback exists.
    """

    def __init__(
        self,
        *,
        library_loader=_NATIVE_LIBRARY_LOADER,
        manifest_verifier=None,
        native_artifact_verifier=None,
        max_buffer_bytes: int = DEFAULT_BUFFER_BYTES,
        max_artifact_bytes: int = DEFAULT_ARTIFACT_BYTES,
    ):
        if (
            type(max_buffer_bytes) is not int
            or max_buffer_bytes < 1
            or max_buffer_bytes > MAX_BUFFER_BYTES
        ):
            raise ValueError(
                f"max_buffer_bytes must be an integer in [1, {MAX_BUFFER_BYTES}]"
            )
        self._library_loader = library_loader
        self._native_loading = library_loader is _NATIVE_LIBRARY_LOADER
        if type(max_artifact_bytes) is not int or not 1 <= max_artifact_bytes <= MAX_ARTIFACT_BYTES:
            raise ValueError(f"max_artifact_bytes must be an integer in [1, {MAX_ARTIFACT_BYTES}]")
        if native_artifact_verifier is not None and not callable(native_artifact_verifier):
            raise ValueError("native_artifact_verifier must be callable or None")
        self._native_artifact_verifier = native_artifact_verifier
        self._native_artifact_byte_limit = max_artifact_bytes
        # Native code is never loaded unless the caller supplies a verifier.
        if manifest_verifier is not None and not callable(manifest_verifier):
            raise ValueError("manifest_verifier must be callable or None")
        self._manifest_verifier = (
            (lambda _path: False) if manifest_verifier is None else manifest_verifier
        )
        self._max_buffer_bytes = max_buffer_bytes
        self._call_gate = _NativeCallGate()
        self._lock = threading.RLock()
        self._current: KernelHandle | None = None
        self._rollback: KernelHandle | None = None
        self._activation_epoch = 0
        self._retired: list[KernelHandle] = []

    def _load_candidate(self, path: str) -> KernelHandle:
        if self._native_loading:
            return self._load_native_candidate(path)
        try:
            verified = self._manifest_verifier(path)
        except Exception as exc:
            raise KernelError("signed manifest verifier failed") from exc
        if type(verified) is not bool or verified is not True:
            raise KernelError("signed manifest verification failed")
        return self._load_approved_library(path)

    def _load_native_candidate(self, path: str) -> KernelHandle:
        if self._native_artifact_verifier is None:
            raise KernelError("native manifest approval requires native_artifact_verifier; "
                              "a path-only callback cannot bind loaded bytes")
        snapshot = None
        try:
            snapshot = snapshot_native_artifact(path, self._native_artifact_byte_limit)
            try:
                verified = self._native_artifact_verifier(snapshot.identity)
            except Exception as exc:
                raise KernelError("native artifact manifest verifier failed") from exc
            if type(verified) is not bool or verified is not True:
                raise KernelError("native artifact manifest verification failed")
            # Keep the exact sealed alias distinct for the lifetime of any
            # loader mapping, even when symbol/ABI/self-test checks later fail.
            snapshot.retain_for_loader()
            return self._load_approved_library(snapshot.identity.snapshot_path,
                                               snapshot.identity)
        except ArtifactError as exc:
            raise KernelError(str(exc)) from exc
        finally:
            if snapshot is not None:
                snapshot.close_if_unloaded()

    def _load_approved_library(self, path: str,
                               identity: NativeArtifactIdentity | None = None) -> KernelHandle:
        try:
            library = self._library_loader(path)
            entry = library.moana_kernel_v1
        except KernelError:
            raise
        except Exception as exc:
            raise KernelError("unable to load kernel library or ABI symbol") from exc

        entry.restype = ctypes.POINTER(KernelV1)
        entry.argtypes = []
        pointer = entry()
        if not pointer:
            raise KernelError("kernel ABI entrypoint returned a null pointer")
        exported_api = pointer.contents
        if exported_api.abi_version != ABI_VERSION:
            raise KernelError("unsupported kernel ABI version")
        if exported_api.struct_size < ctypes.sizeof(KernelV1):
            raise KernelError("kernel ABI structure is too small")
        # pointer.contents aliases plugin-owned memory. Retained generations
        # must not follow later edits to that table, even across rollback.
        descriptor = ctypes.string_at(pointer, ctypes.sizeof(KernelV1))
        api = KernelV1.from_buffer_copy(descriptor)
        name_bytes = api.name
        if not name_bytes:
            raise KernelError("kernel name is missing")
        if not bool(api.self_test) or not bool(api.run):
            raise KernelError("kernel function pointer is missing")
        try:
            name = name_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise KernelError("kernel name is not valid UTF-8") from exc
        if not name:
            raise KernelError("kernel name is empty")
        # Assigning Python-owned bytes retains their storage in the copied
        # ctypes structure; no later name read uses a plugin-owned buffer.
        api.name = name_bytes
        if int(api.self_test()) != 0:
            raise KernelError("kernel self-test failed")
        # The self-test must exercise the descriptor that was validated. Check
        # raw fields first, before dereferencing a potentially replaced name.
        if ctypes.string_at(pointer, ctypes.sizeof(KernelV1)) != descriptor:
            raise KernelError("kernel ABI descriptor changed during self-test")
        if exported_api.name != name_bytes:
            raise KernelError("kernel name changed during self-test")
        return KernelHandle(
            library=library,
            api=api,
            name=name,
            max_buffer_bytes=self._max_buffer_bytes,
            artifact_identity=identity,
            _call_gate=self._call_gate,
        )

    def swap(self, path: str) -> str:
        # Loading can execute library constructors; entry and self-test are also
        # native calls. Reserve the slot before any candidate work, and retain
        # it through publication so two swaps cannot initialize concurrently.
        with self._call_gate.enter():
            candidate = self._load_candidate(path)
            with self._lock:
                old = self._current
                self._activate(candidate)
                self._rollback = old
            return candidate.name

    def _activate(self, candidate: KernelHandle) -> None:
        """Publish under both manager locks; preserve every leased generation."""
        old = self._current
        candidate.retired = False
        self._retired = [item for item in self._retired if item is not candidate]
        self._current = candidate
        self._activation_epoch += 1
        if old is not None and old is not candidate:
            old.retired = True
            if old.inflight and not any(item is old for item in self._retired):
                self._retired.append(old)

    def _require_epoch(self, expected_epoch: int) -> None:
        if type(expected_epoch) is not int or expected_epoch < 1:
            raise KernelError("expected activation epoch must be a positive integer")
        if expected_epoch != self._activation_epoch:
            raise KernelError("stale kernel activation epoch")

    def rollback(self, *, expected_epoch: int) -> str:
        """Restore the previous verified module once, without loading code.

        Capture activation_epoch before the task that may require rollback.
        Any intervening successful activation makes that token stale. A module
        name is not a fence: different artifacts may declare the same name.
        Leases retain their original handles and are not redirected.
        """
        with self._call_gate.enter():
            with self._lock:
                self._require_epoch(expected_epoch)
                candidate = self._rollback
                if candidate is None:
                    raise KernelError("no previous kernel is available for rollback")
                self._activate(candidate)
                # Do not retain the failed generation as the next rollback.
                self._rollback = None
                return candidate.name

    def close_rollback_window(self, *, expected_epoch: int) -> None:
        """Release the fallback reference after the caller's health checks.

        This does not forcibly unload a library or invalidate outstanding leases.
        """
        with self._call_gate.enter():
            with self._lock:
                self._require_epoch(expected_epoch)
                self._rollback = None

    @contextlib.contextmanager
    def lease(self):
        with self._lock:
            handle = self._current
            if handle is None:
                raise KernelError("no kernel is active")
            handle.inflight += 1
        try:
            yield handle
        finally:
            with self._lock:
                handle.inflight -= 1
                if handle.inflight < 0:
                    raise KernelError("kernel lease reference count underflow")
                if handle.retired and handle.inflight == 0:
                    self._retired = [item for item in self._retired if item is not handle]

    def run(
        self, payload: bytes | bytearray | memoryview,
        output_capacity: int | None = None,
    ) -> bytes:
        with self.lease() as handle:
            return handle.run(payload, output_capacity)

    @property
    def current_name(self) -> str | None:
        with self._lock:
            return None if self._current is None else self._current.name

    @property
    def current_artifact_identity(self) -> NativeArtifactIdentity | None:
        """Immutable selected-object provenance; None for trusted adapter loads."""
        with self._lock:
            return None if self._current is None else self._current.artifact_identity

    @property
    def activation_epoch(self) -> int:
        """Monotonic activation fence; zero means no module has been activated."""
        with self._lock:
            return self._activation_epoch

    @property
    def rollback_available(self) -> bool:
        with self._lock:
            return self._rollback is not None

    @property
    def retired_count(self) -> int:
        with self._lock:
            return len(self._retired)
