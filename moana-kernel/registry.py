#!/usr/bin/env python3
"""Fail-closed, preflight-only validator for Moana Kernel domain packs.

This module validates manifest metadata and SHA-256 digests. It never imports
a pack entrypoint, executes code, performs network access, or dispatches work.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
ID_RE = re.compile(r"^[a-z0-9]+(?:[.-][a-z0-9]+)*$")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9A-Za-z.-]+)?$")
ALLOWED_CAPABILITIES = {"read-artifact", "write-artifact"}
MANIFEST_REQUIRED = {
    "abi_version", "pack_id", "pack_version", "domain_id", "kind",
    "lifecycle", "trust_state", "entrypoint", "input_schema", "output_schema",
    "runtime_execution", "deterministic", "capabilities", "resource_profile",
    "backends", "artifacts",
}
RESOURCE_KEYS = {
    "max_cpu_threads", "max_memory_mib", "max_runtime_seconds", "priority",
    "network", "remote_dispatch", "native_build",
}


def safe_artifact_path(root: Path, value: Any) -> Path:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("artifact path must be a nonempty POSIX relative path")
    rel = PurePosixPath(value)
    raw_parts = value.split("/")
    if (rel.is_absolute() or not rel.parts
            or any(part in {"", ".", ".."} for part in raw_parts)):
        raise ValueError(f"unsafe artifact path: {value}")

    # Reject symlinks in every path component, not merely escapes after resolve().
    # This keeps a pack from aliasing files outside its declared artifact tree.
    root_resolved = root.resolve()
    candidate = root_resolved
    for index, part in enumerate(rel.parts):
        candidate = candidate / part
        try:
            mode = candidate.lstat().st_mode
        except OSError as exc:
            raise ValueError(f"artifact is missing or inaccessible: {value}") from exc
        if stat.S_ISLNK(mode):
            raise ValueError(f"symlink artifact paths are not allowed: {value}")
        if index < len(rel.parts) - 1:
            if not stat.S_ISDIR(mode):
                raise ValueError(f"artifact path component is not a directory: {value}")
        elif not stat.S_ISREG(mode):
            raise ValueError(f"artifact is not a regular file: {value}")

    target = candidate.resolve(strict=True)
    try:
        target.relative_to(root_resolved)
    except ValueError as exc:
        raise ValueError(f"artifact escapes pack root: {value}") from exc
    return target


def open_regular_file_beneath(root: Path, value: Any):
    """Open a regular pack file without following symlinks in any component."""
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("artifact path must be a nonempty POSIX relative path")
    raw_parts = value.split("/")
    rel = PurePosixPath(value)
    if (rel.is_absolute() or not rel.parts
            or any(part in {"", ".", ".."} for part in raw_parts)):
        raise ValueError(f"unsafe artifact path: {value}")

    nofollow = getattr(os, "O_NOFOLLOW", None)
    directory = getattr(os, "O_DIRECTORY", None)
    if nofollow is None or directory is None or os.open not in os.supports_dir_fd:
        raise ValueError("platform lacks safe dirfd/O_NOFOLLOW support; refusing artifact read")
    cloexec = getattr(os, "O_CLOEXEC", 0)
    dir_flags = os.O_RDONLY | directory | nofollow | cloexec
    file_flags = os.O_RDONLY | nofollow | cloexec
    root_path = root.resolve(strict=True)
    root_fd = os.open(root_path, dir_flags)
    current_fd = root_fd
    try:
        for part in rel.parts[:-1]:
            next_fd = os.open(part, dir_flags, dir_fd=current_fd)
            if current_fd != root_fd:
                os.close(current_fd)
            current_fd = next_fd
        file_fd = os.open(rel.parts[-1], file_flags, dir_fd=current_fd)
        try:
            if not stat.S_ISREG(os.fstat(file_fd).st_mode):
                raise ValueError(f"not a regular artifact file: {value}")
            return os.fdopen(file_fd, "rb")
        except Exception:
            os.close(file_fd)
            raise
    finally:
        if current_fd != root_fd:
            os.close(current_fd)
        os.close(root_fd)


def sha256_file(root: Path, value: Any) -> str:
    digest = hashlib.sha256()
    with open_regular_file_beneath(root, value) as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key in manifest: {key}")
        result[key] = value
    return result


def strict_json_loads(source: str) -> Any:
    # object_pairs_hook is applied recursively, so duplicate keys at every
    # nesting depth are rejected instead of silently taking the last value.
    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON object key: {key}")
            result[key] = value
        return result
    return json.loads(source, object_pairs_hook=unique_object)


def validate_pack(pack_root: str | Path) -> dict[str, Any]:
    """Read the manifest safely, then validate that exact byte snapshot."""
    root = Path(pack_root).resolve()
    try:
        with open_regular_file_beneath(root, "manifest.json") as stream:
            raw = stream.read()
    except FileNotFoundError:
        return {
            "manifest_valid": False, "artifact_hashes_valid": False,
            "trusted": False, "execution_allowed": False,
            "dispatch_authorized": False, "errors": ["manifest.json is missing"],
            "warnings": [],
        }
    except (OSError, ValueError) as exc:
        return {
            "manifest_valid": False, "artifact_hashes_valid": False,
            "trusted": False, "execution_allowed": False,
            "dispatch_authorized": False, "errors": [f"cannot read manifest safely: {exc}"],
            "warnings": [],
        }
    return validate_pack_bytes(root, raw)


def validate_pack_bytes(pack_root: str | Path, raw: bytes) -> dict[str, Any]:
    """Validate immutable manifest bytes and their declared artifact hashes.

    The caller supplies a safely acquired byte snapshot; this function does
    not reopen manifest.json. It does not authenticate the manifest or make
    artifact files immutable after their hashes have been checked.
    """
    root = Path(pack_root).resolve()
    errors: list[str] = []
    warnings: list[str] = []
    try:
        if type(raw) is not bytes:
            raise ValueError("manifest snapshot must be immutable bytes")
        manifest = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_json_object)
    except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return {
            "manifest_valid": False, "artifact_hashes_valid": False,
            "trusted": False, "execution_allowed": False,
            "dispatch_authorized": False, "errors": [f"cannot parse manifest snapshot: {exc}"],
            "warnings": [],
        }
    if not isinstance(manifest, dict):
        manifest = {}
        errors.append("manifest root must be an object")
    missing = MANIFEST_REQUIRED - set(manifest)
    unknown = set(manifest) - MANIFEST_REQUIRED - {"signature"}
    if missing:
        errors.append(f"missing manifest fields: {sorted(missing)}")
    if unknown:
        errors.append(f"unknown manifest fields: {sorted(unknown)}")

    if manifest.get("abi_version") != "moana.kernel.pack.v1":
        errors.append("unsupported pack ABI")
    for field in ("pack_id", "domain_id"):
        if not isinstance(manifest.get(field), str) or not ID_RE.fullmatch(manifest[field]):
            errors.append(f"invalid {field}")
    if not isinstance(manifest.get("pack_version"), str) or not VERSION_RE.fullmatch(manifest["pack_version"]):
        errors.append("invalid pack_version")
    kind = manifest.get("kind")
    if not isinstance(kind, str) or kind not in {"certificate-verifier", "solver", "analysis", "visualizer"}:
        errors.append("invalid kind")
    lifecycle = manifest.get("lifecycle")
    if not isinstance(lifecycle, str) or lifecycle not in {"experimental", "validated", "production"}:
        errors.append("invalid lifecycle")
    trust_state = manifest.get("trust_state")
    if not isinstance(trust_state, str) or trust_state not in {"unsigned-development", "signed"}:
        errors.append("invalid trust_state")
    if trust_state == "unsigned-development" and "signature" in manifest:
        errors.append("unsigned-development packs must not carry a signature field")
    if trust_state == "signed" and not isinstance(manifest.get("signature"), dict):
        errors.append("signed packs require a signature object")
    if manifest.get("runtime_execution") is not False:
        errors.append("this scaffold is preflight-only; runtime_execution must be false")
    if type(manifest.get("deterministic")) is not bool:
        errors.append("deterministic must be boolean")

    capabilities = manifest.get("capabilities")
    if (not isinstance(capabilities, list)
            or any(not isinstance(item, str) for item in capabilities)
            or len(capabilities) != len(set(capabilities))
            or any(item not in ALLOWED_CAPABILITIES for item in capabilities)):
        errors.append("requested capabilities exceed the unique preflight allowlist")

    resources = manifest.get("resource_profile")
    if not isinstance(resources, dict) or set(resources) != RESOURCE_KEYS:
        errors.append("resource_profile must contain exactly the declared resource keys")
    else:
        for field, maximum in (
            ("max_cpu_threads", 1),
            ("max_memory_mib", 256),
            ("max_runtime_seconds", 60),
        ):
            value = resources.get(field)
            if type(value) is not int or value < 1 or value > maximum:
                errors.append(f"resource_profile.{field} must be in [1, {maximum}]")
        if resources.get("priority") != "low":
            errors.append("development packs must use low priority")
        for field in ("network", "remote_dispatch", "native_build"):
            if resources.get(field) is not False:
                errors.append(f"resource_profile.{field} must be false")


    artifact_rows = manifest.get("artifacts")
    artifact_map: dict[str, dict[str, str]] = {}
    hashes_valid = True
    if not isinstance(artifact_rows, list) or not artifact_rows:
        errors.append("artifacts must be a nonempty array")
        artifact_rows = []
    for row in artifact_rows:
        if not isinstance(row, dict) or set(row) != {"path", "sha256", "role"}:
            errors.append("each artifact must contain exactly path, sha256, and role")
            hashes_valid = False
            continue
        path_value, expected_hash, role = row["path"], row["sha256"], row["role"]
        if not isinstance(path_value, str) or path_value in artifact_map:
            errors.append(f"invalid or duplicate artifact path: {path_value!r}")
            hashes_valid = False
            continue
        if not isinstance(expected_hash, str) or not SHA256_RE.fullmatch(expected_hash):
            errors.append(f"invalid SHA-256 for artifact: {path_value}")
            hashes_valid = False
            continue
        if not isinstance(role, str) or role not in {"entrypoint", "input-schema", "output-schema", "supporting-data"}:
            errors.append(f"invalid artifact role for {path_value}")
            hashes_valid = False
            continue
        try:
            artifact = safe_artifact_path(root, path_value)
            actual_hash = sha256_file(root, path_value)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            hashes_valid = False
            continue
        if actual_hash != expected_hash:
            errors.append(f"SHA-256 mismatch for artifact: {path_value}")
            hashes_valid = False
        if role in {"input-schema", "output-schema"}:
            try:
                with open_regular_file_beneath(root, path_value) as stream:
                    strict_json_loads(stream.read().decode("utf-8"))
            except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                errors.append(f"invalid JSON schema artifact {path_value}: {exc}")
                hashes_valid = False
        artifact_map[path_value] = {"sha256": expected_hash, "role": role}

    for field, role in (
        ("entrypoint", "entrypoint"),
        ("input_schema", "input-schema"),
        ("output_schema", "output-schema"),
    ):
        value = manifest.get(field)
        if not isinstance(value, str) or value not in artifact_map:
            errors.append(f"{field} must name a declared artifact")
        elif artifact_map[value]["role"] != role:
            errors.append(f"{field} artifact has the wrong role")

    backends = manifest.get("backends")
    if not isinstance(backends, list) or not backends:
        errors.append("backends must be a nonempty array")
        backends = []
    enabled_python = False
    backend_ids: set[str] = set()
    for backend in backends:
        if not isinstance(backend, dict):
            errors.append("backend entries must be objects")
            continue
        allowed_backend_keys = {
            "backend_id", "language", "status", "artifact_path",
            "artifact_sha256", "abi_version", "reason",
        }
        if set(backend) - allowed_backend_keys:
            errors.append("backend contains unknown fields")
        backend_id = backend.get("backend_id")
        if not isinstance(backend_id, str) or not backend_id or backend_id in backend_ids:
            errors.append("backend_id must be nonempty and unique")
        else:
            backend_ids.add(backend_id)
        language = backend.get("language")
        if not isinstance(language, str) or language not in {"python", "zig", "c", "arm64-asm"}:
            errors.append("backend language is unsupported")
        status = backend.get("status")
        if status == "enabled":
            if language != "python":
                errors.append("only the Python reference backend may be enabled in this scaffold")
            else:
                enabled_python = True
            path_value = backend.get("artifact_path")
            if not isinstance(path_value, str) or path_value not in artifact_map:
                errors.append("enabled backend must reference a declared artifact")
            elif backend.get("artifact_sha256") != artifact_map[path_value]["sha256"]:
                errors.append("backend artifact hash does not match artifact table")
            if backend.get("abi_version") != "moana.kernel.plugin.v1":
                errors.append("enabled backend has unsupported plugin ABI")
        elif status == "disabled":
            if not isinstance(backend.get("reason"), str) or not backend["reason"]:
                errors.append("disabled backends require a reason")
        else:
            errors.append("backend status must be enabled or disabled")
    if not enabled_python:
        errors.append("a Python reference backend must be enabled")

    if trust_state == "unsigned-development":
        warnings.append("unsigned development pack; it is not trusted for execution")
    else:
        warnings.append("signature verification is not implemented; signed state is not trusted here")
    warnings.append("preflight-only registry: no entrypoint execution or remote dispatch is available")

    manifest_valid = not errors
    return {
        "manifest_valid": manifest_valid,
        "artifact_hashes_valid": hashes_valid,
        "manifest_sha256": hashlib.sha256(raw).hexdigest(),
        "trusted": False,
        "execution_allowed": False,
        "dispatch_authorized": False,
        "trust_state": trust_state,
        "pack_id": manifest.get("pack_id"),
        "domain_id": manifest.get("domain_id"),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack_root", help="directory containing manifest.json")
    args = parser.parse_args(argv)
    report = validate_pack(args.pack_root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["manifest_valid"] and report["artifact_hashes_valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
