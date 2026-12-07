#!/usr/bin/env python3
"""Fail-closed, task-boundary lifecycle manager for Moana Kernel M1.

This module manages trusted pack generations and local accounting leases. It
does not import pack entrypoints, execute untrusted code, load native libraries,
perform network access, or dispatch remote work.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import threading
import time
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Callable
from uuid import uuid4

from registry import open_regular_file_beneath, validate_pack_bytes

_SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")


class RuntimeErrorBase(RuntimeError):
    """Base exception for rejected Moana Kernel lifecycle operations."""


class AdmissionError(RuntimeErrorBase):
    """A pack or task failed a fail-closed admission check."""


class StateError(RuntimeErrorBase):
    """A lifecycle transition is invalid in the current state."""


class GenerationState(str, Enum):
    STAGED = "staged"
    INITIALIZING = "initializing"
    READY = "ready"
    ACTIVE = "active"
    DRAINING = "draining"
    FAILED = "failed"
    FINALIZED = "finalized"


class LeaseState(str, Enum):
    ACTIVE = "active"
    RELEASED = "released"
    EXPIRED = "expired"


@dataclass
class TaskLease:
    lease_id: str
    generation_id: str
    task_id: str
    issued_at: float
    expires_at: float
    cpu_threads: int
    memory_mib: int
    runtime_seconds: int
    requires_checkpoint: bool = False
    state: LeaseState = LeaseState.ACTIVE
    checkpoint_id: str | None = None
    result_sha256: str | None = None

    def snapshot(self) -> dict[str, Any]:
        return {
            "lease_id": self.lease_id,
            "generation_id": self.generation_id,
            "task_id": self.task_id,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "cpu_threads": self.cpu_threads,
            "memory_mib": self.memory_mib,
            "runtime_seconds": self.runtime_seconds,
            "requires_checkpoint": self.requires_checkpoint,
            "state": self.state.value,
            "checkpoint_id": self.checkpoint_id,
            "result_sha256": self.result_sha256,
        }


@dataclass
class Generation:
    generation_id: str
    pack_id: str
    domain_id: str
    pack_root: Path
    manifest_sha256: str
    resource_profile: dict[str, Any]
    state: GenerationState = GenerationState.STAGED
    leases: dict[str, TaskLease] = field(default_factory=dict)
    error: str | None = None

    def snapshot(self, now: float) -> dict[str, Any]:
        active = tuple(
            lease for lease in self.leases.values()
            if lease.state is LeaseState.ACTIVE and lease.expires_at > now
        )
        return {
            "generation_id": self.generation_id,
            "pack_id": self.pack_id,
            "domain_id": self.domain_id,
            "manifest_sha256": self.manifest_sha256,
            "state": self.state.value,
            "active_leases": len(active),
            "active_cpu_threads": sum(lease.cpu_threads for lease in active),
            "active_memory_mib": sum(lease.memory_mib for lease in active),
            "resource_profile": dict(self.resource_profile),
            "error": self.error,
        }


TrustVerifier = Callable[[dict[str, Any], bytes, Path], bool]
Initializer = Callable[[dict[str, Any]], bool]
Clock = Callable[[], float]


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise AdmissionError(f"duplicate JSON key in manifest: {key}")
        result[key] = value
    return result


def _read_manifest(root: Path) -> tuple[dict[str, Any], bytes]:
    try:
        with open_regular_file_beneath(root, "manifest.json") as stream:
            raw = stream.read()
        manifest = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_strict_object,
        )
    except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AdmissionError(f"cannot read manifest safely: {exc}") from exc
    if not isinstance(manifest, dict):
        raise AdmissionError("manifest root must be an object")
    return manifest, raw


class MoanaKernelRuntime:
    """In-memory generation/lease state machine; no plugin execution occurs."""

    def __init__(
        self,
        *,
        trust_verifier: TrustVerifier | None,
        clock: Clock = time.monotonic,
        max_inflight_leases: int = 1,
    ) -> None:
        if type(max_inflight_leases) is not int or max_inflight_leases < 1:
            raise ValueError("max_inflight_leases must be a positive integer")
        self._trust_verifier = trust_verifier
        self._clock = clock
        self._max_inflight = max_inflight_leases
        self._lock = threading.RLock()
        self._generations: dict[str, Generation] = {}
        self._active_generation_id: str | None = None
        self._rollback_generation_id: str | None = None

    @property
    def active_generation_id(self) -> str | None:
        with self._lock:
            return self._active_generation_id

    def stage_pack(self, generation_id: str, pack_root: str | Path) -> dict[str, Any]:
        """Validate and stage a signed pack using a host-provided trust verifier."""
        if not isinstance(generation_id, str) or not _ID_RE.fullmatch(generation_id):
            raise AdmissionError("generation_id must be a nonempty safe identifier")
        root = Path(pack_root).resolve(strict=True)
        # Bind schema validation, artifact hashes, signature verification and
        # staged metadata to one immutable manifest snapshot. Reopening the
        # path between those steps can validate pack A but stage pack B.
        manifest, raw = _read_manifest(root)
        report = validate_pack_bytes(root, raw)
        if report.get("manifest_valid") is not True:
            raise AdmissionError(f"pack manifest rejected: {report.get('errors', [])}")
        if report.get("artifact_hashes_valid") is not True:
            raise AdmissionError(f"pack artifact hashes rejected: {report.get('errors', [])}")
        if manifest.get("trust_state") != "signed" or not isinstance(manifest.get("signature"), dict):
            raise AdmissionError("only signed packs may enter the trusted generation lifecycle")
        if self._trust_verifier is None:
            raise AdmissionError("host-supplied signature verifier is required")
        try:
            # Even a host callback that normalizes its input must not rewrite
            # the metadata whose bytes were validated and authenticated.
            trusted = self._trust_verifier(copy.deepcopy(manifest), raw, root)
        except Exception as exc:
            raise AdmissionError(f"host signature verifier failed: {exc}") from exc
        if type(trusted) is not bool or trusted is not True:
            raise AdmissionError("host signature verifier did not positively authenticate the pack")

        # M1 is deliberately a metadata/lifecycle runtime. It does not execute
        # pack code or permit network, remote dispatch, or native compilation.
        if manifest.get("runtime_execution") is not False:
            raise AdmissionError("M1 runtime refuses pack entrypoint execution")
        resources = manifest.get("resource_profile")
        if not isinstance(resources, dict):
            raise AdmissionError("pack resource_profile is missing")
        for field_name in ("network", "remote_dispatch", "native_build"):
            if resources.get(field_name) is not False:
                raise AdmissionError(f"M1 runtime refuses resource_profile.{field_name}=true")

        manifest_hash = hashlib.sha256(raw).hexdigest()
        generation = Generation(
            generation_id=generation_id,
            pack_id=str(manifest["pack_id"]),
            domain_id=str(manifest["domain_id"]),
            pack_root=root,
            manifest_sha256=manifest_hash,
            resource_profile=dict(resources),
        )
        with self._lock:
            if generation_id in self._generations:
                raise StateError(f"generation already exists: {generation_id}")
            self._generations[generation_id] = generation
            return generation.snapshot(self._clock())

    def initialize_generation(
        self,
        generation_id: str,
        initializer: Initializer,
    ) -> dict[str, Any]:
        """Run a host-owned compatibility/preparation callback, never a pack entrypoint."""
        if not callable(initializer):
            raise AdmissionError("host initializer callback is required")
        with self._lock:
            generation = self._require_generation(generation_id)
            if generation.state is not GenerationState.STAGED:
                raise StateError("only a staged generation can be initialized")
            generation.state = GenerationState.INITIALIZING
            metadata = generation.snapshot(self._clock())

        try:
            initialized = initializer(metadata)
            if type(initialized) is not bool or initialized is not True:
                raise AdmissionError("host initializer did not positively approve the generation")
        except Exception as exc:
            with self._lock:
                generation.state = GenerationState.FAILED
                generation.error = str(exc)
                return generation.snapshot(self._clock())

        with self._lock:
            if generation.state is not GenerationState.INITIALIZING:
                raise StateError("generation state changed during initialization")
            generation.state = GenerationState.READY
            generation.error = None
            return generation.snapshot(self._clock())

    def activate_generation(self, generation_id: str) -> dict[str, Any]:
        """Atomically select a READY generation after the previous one drains."""
        with self._lock:
            candidate = self._require_generation(generation_id)
            if candidate.state is not GenerationState.READY:
                raise StateError("only a ready generation can be activated")
            if self._active_generation_id == generation_id:
                raise StateError("generation is already active")

            previous_id = self._active_generation_id
            if previous_id is not None:
                previous = self._require_generation(previous_id)
                self._expire_leases(previous)
                if previous.state is not GenerationState.DRAINING:
                    raise StateError("active generation must enter draining before replacement")
                if self._active_lease_count(previous):
                    raise StateError("active generation still has in-flight leases")
                previous.state = GenerationState.READY
                self._rollback_generation_id = previous_id

            candidate.state = GenerationState.ACTIVE
            self._active_generation_id = generation_id
            return candidate.snapshot(self._clock())

    def begin_drain(self, generation_id: str) -> dict[str, Any]:
        """Stop new leases while allowing existing task leases to finish."""
        with self._lock:
            generation = self._require_generation(generation_id)
            if generation_id != self._active_generation_id:
                raise StateError("only the active generation can be drained")
            if generation.state is not GenerationState.ACTIVE:
                raise StateError("active generation is not in the ACTIVE state")
            generation.state = GenerationState.DRAINING
            return generation.snapshot(self._clock())

    def issue_lease(
        self,
        task_id: str,
        *,
        cpu_threads: int,
        memory_mib: int,
        runtime_seconds: int,
        requires_checkpoint: bool = False,
        network: bool = False,
        remote_dispatch: bool = False,
        native_build: bool = False,
    ) -> dict[str, Any]:
        """Issue a bounded local accounting lease; this does not launch a task."""
        if not isinstance(task_id, str) or not _ID_RE.fullmatch(task_id):
            raise AdmissionError("task_id must be a nonempty safe identifier")
        for name, value in (
            ("cpu_threads", cpu_threads),
            ("memory_mib", memory_mib),
            ("runtime_seconds", runtime_seconds),
        ):
            if type(value) is not int or value < 1:
                raise AdmissionError(f"{name} must be a positive integer")
        if type(requires_checkpoint) is not bool:
            raise AdmissionError("requires_checkpoint must be boolean")
        for name, value in (
            ("network", network),
            ("remote_dispatch", remote_dispatch),
            ("native_build", native_build),
        ):
            if type(value) is not bool or value:
                raise AdmissionError(f"M1 local leases refuse {name}")

        with self._lock:
            if self._active_generation_id is None:
                raise StateError("there is no active generation")
            generation = self._require_generation(self._active_generation_id)
            self._expire_leases(generation)
            if generation.state is not GenerationState.ACTIVE:
                raise StateError("active generation is draining or unavailable")
            limits = generation.resource_profile
            for name, value in (
                ("max_cpu_threads", cpu_threads),
                ("max_memory_mib", memory_mib),
                ("max_runtime_seconds", runtime_seconds),
            ):
                maximum = limits.get(name)
                if type(maximum) is not int or value > maximum:
                    raise AdmissionError(f"task exceeds pack resource limit {name}")
            active_leases = tuple(
                lease for lease in generation.leases.values()
                if lease.state is LeaseState.ACTIVE
            )
            if len(active_leases) >= self._max_inflight:
                raise AdmissionError("generation reached its in-flight lease limit")

            # The signed profile bounds the generation's total live reservation,
            # not just each request separately. Keep check and insertion under
            # the same lock so concurrent callers cannot overbook either budget.
            totals = {
                "max_cpu_threads": cpu_threads + sum(
                    lease.cpu_threads for lease in active_leases
                ),
                "max_memory_mib": memory_mib + sum(
                    lease.memory_mib for lease in active_leases
                ),
            }
            exceeded = [
                name for name, total in totals.items()
                if total > limits[name]
            ]
            if exceeded:
                raise AdmissionError(
                    "aggregate live leases exceed pack resource limits: "
                    + ", ".join(exceeded)
                )

            now = self._clock()
            lease = TaskLease(
                lease_id=uuid4().hex,
                generation_id=generation.generation_id,
                task_id=task_id,
                issued_at=now,
                expires_at=now + runtime_seconds,
                cpu_threads=cpu_threads,
                memory_mib=memory_mib,
                runtime_seconds=runtime_seconds,
                requires_checkpoint=requires_checkpoint,
            )
            generation.leases[lease.lease_id] = lease
            return lease.snapshot()

    def release_lease(
        self,
        lease_id: str,
        *,
        checkpoint_id: str | None = None,
        result_sha256: str | None = None,
    ) -> dict[str, Any]:
        with self._lock:
            lease = self._find_lease(lease_id)
            self._expire_lease(lease)
            if lease.state is LeaseState.EXPIRED:
                raise StateError("expired lease cannot be released as completed")
            if lease.state is not LeaseState.ACTIVE:
                raise StateError("lease is not active")
            if lease.requires_checkpoint and (
                not isinstance(checkpoint_id, str) or not checkpoint_id
            ):
                raise AdmissionError("this task requires a checkpoint identifier")
            if checkpoint_id is not None and (
                not isinstance(checkpoint_id, str) or not checkpoint_id
            ):
                raise AdmissionError("checkpoint_id must be a nonempty string")
            if result_sha256 is not None and (
                not isinstance(result_sha256, str) or not _SHA256_RE.fullmatch(result_sha256)
            ):
                raise AdmissionError("result_sha256 must be 64 lowercase hexadecimal characters")
            lease.state = LeaseState.RELEASED
            lease.checkpoint_id = checkpoint_id
            lease.result_sha256 = result_sha256
            return lease.snapshot()

    def rollback(self) -> dict[str, Any]:
        """Restore the prior generation only at a task boundary."""
        with self._lock:
            if self._active_generation_id is None or self._rollback_generation_id is None:
                raise StateError("no retained rollback generation is available")
            current = self._require_generation(self._active_generation_id)
            previous = self._require_generation(self._rollback_generation_id)
            self._expire_leases(current)
            if self._active_lease_count(current):
                raise StateError("active generation must drain before rollback")
            if previous.state is not GenerationState.READY:
                raise StateError("rollback generation is not ready")
            current.state = GenerationState.READY
            previous.state = GenerationState.ACTIVE
            self._active_generation_id = previous.generation_id
            self._rollback_generation_id = None
            return previous.snapshot(self._clock())

    def finalize_generation(self, generation_id: str) -> dict[str, Any]:
        with self._lock:
            generation = self._require_generation(generation_id)
            self._expire_leases(generation)
            if generation_id == self._active_generation_id:
                raise StateError("active generation cannot be finalized")
            if self._active_lease_count(generation):
                raise StateError("generation with in-flight leases cannot be finalized")
            if generation.state not in {GenerationState.READY, GenerationState.FAILED}:
                raise StateError("only inactive READY or FAILED generations can be finalized")
            generation.state = GenerationState.FINALIZED
            if self._rollback_generation_id == generation_id:
                self._rollback_generation_id = None
            return generation.snapshot(self._clock())

    def generation_snapshot(self, generation_id: str) -> dict[str, Any]:
        with self._lock:
            generation = self._require_generation(generation_id)
            self._expire_leases(generation)
            return generation.snapshot(self._clock())

    def lease_snapshot(self, lease_id: str) -> dict[str, Any]:
        with self._lock:
            lease = self._find_lease(lease_id)
            self._expire_lease(lease)
            return lease.snapshot()

    def _require_generation(self, generation_id: str) -> Generation:
        try:
            return self._generations[generation_id]
        except KeyError as exc:
            raise StateError(f"unknown generation: {generation_id}") from exc

    def _find_lease(self, lease_id: str) -> TaskLease:
        for generation in self._generations.values():
            if lease_id in generation.leases:
                return generation.leases[lease_id]
        raise StateError(f"unknown lease: {lease_id}")

    def _expire_lease(self, lease: TaskLease) -> None:
        if lease.state is LeaseState.ACTIVE and self._clock() >= lease.expires_at:
            lease.state = LeaseState.EXPIRED

    def _expire_leases(self, generation: Generation) -> None:
        for lease in generation.leases.values():
            self._expire_lease(lease)

    @staticmethod
    def _active_lease_count(generation: Generation) -> int:
        return sum(lease.state is LeaseState.ACTIVE for lease in generation.leases.values())
