"""Bounded, read-only discovery of local Moana/Kukulu client wrappers.

No PATH execution, configuration-content reads, service changes, network
requests, enrollment inference or fleet dispatch occurs in this module.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import stat
from typing import Any

WRAPPER_NAMES = ("moana-fleet", "kukulu-moana-fleet", "kukulu-fleet")
MAX_ROOTS = 8
MAX_LINKS = 8
MAX_COMPONENTS = 128
MAX_WRAPPER_BYTES = 16_384


def _path(value: str | Path) -> Path:
    if not isinstance(value, (str, Path)):
        raise ValueError("paths must be explicit absolute paths")
    text = str(value)
    if not text.startswith("/") or len(text) > 4096 or "\x00" in text:
        raise ValueError("paths must be bounded absolute paths")
    return Path(os.path.normpath(text))


def _roots(values: list[str | Path] | tuple[Path, ...]) -> tuple[Path, ...]:
    if not isinstance(values, (list, tuple)) or not 1 <= len(values) <= MAX_ROOTS:
        raise ValueError("supply one to eight explicit search roots")
    return tuple(dict.fromkeys(_path(value) for value in values))


def _inside(path: Path, roots: tuple[Path, ...]) -> bool:
    return any(path == root or root in path.parents for root in roots)


def _parent_fd(path: Path) -> int:
    """Open the parent without following any parent-directory symlink."""
    if len(path.parts) > MAX_COMPONENTS:
        raise ValueError("path component limit exceeded")
    # Known-name lookup needs directory search permission, not listing/read
    # permission. Linux O_PATH supports openat/stat traversal of execute-only
    # ancestors; O_DIRECTORY|O_NOFOLLOW still refuses directory symlinks.
    # Platforms without O_PATH retain the conservative read-open behavior.
    flags = getattr(os, "O_PATH", os.O_RDONLY) | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open("/", flags)
    try:
        for part in path.parts[1:-1]:
            next_fd = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        return fd
    except BaseException:
        os.close(fd)
        raise


def _file(path: Path, roots: tuple[Path, ...], *, read_wrapper: bool = False):
    """Inspect a bounded leaf-symlink chain; only wrapper bytes may be read."""
    current = path
    seen: set[Path] = set()
    metadata: dict[str, Any] = {"path": str(path)}
    try:
        for hop in range(MAX_LINKS + 1):
            if not _inside(current, roots):
                return {**metadata, "status": "outside_explicit_roots"}, None
            if current in seen:
                return {**metadata, "status": "symlink_loop"}, None
            seen.add(current)
            parent = _parent_fd(current)
            try:
                info = os.stat(current.name, dir_fd=parent, follow_symlinks=False)
                if stat.S_ISLNK(info.st_mode):
                    if hop == MAX_LINKS:
                        return {**metadata, "status": "symlink_limit"}, None
                    target = os.readlink(current.name, dir_fd=parent)
                    if len(target) > 4096:
                        return {**metadata, "status": "symlink_target_too_long"}, None
                    current = _path(target if target.startswith("/") else current.parent / target)
                    continue
                if not stat.S_ISREG(info.st_mode):
                    return {**metadata, "status": "not_regular_file"}, None
                metadata.update(status="present", resolved_path=str(current),
                                symlink_hops=hop, size_bytes=info.st_size,
                                executable_mode=bool(info.st_mode & 0o111))
                if not read_wrapper:
                    return metadata, None  # Never open a configuration file.
                if current.name not in WRAPPER_NAMES:
                    return {**metadata, "status": "wrapper_target_name_not_allowed"}, None
                if info.st_size > MAX_WRAPPER_BYTES:
                    return {**metadata, "status": "wrapper_too_large"}, None
                fd = os.open(current.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                             dir_fd=parent)
                try:
                    actual = os.fstat(fd)
                    if (not stat.S_ISREG(actual.st_mode)
                            or (actual.st_dev, actual.st_ino) != (info.st_dev, info.st_ino)):
                        return {**metadata, "status": "wrapper_changed"}, None
                    chunks = bytearray()
                    while len(chunks) <= MAX_WRAPPER_BYTES:
                        chunk = os.read(fd, MAX_WRAPPER_BYTES + 1 - len(chunks))
                        if not chunk:
                            break
                        chunks.extend(chunk)
                    data = bytes(chunks)
                    after = os.fstat(fd)
                    if len(data) > MAX_WRAPPER_BYTES:
                        return {**metadata, "status": "wrapper_too_large"}, None
                    if ((actual.st_size, actual.st_mtime_ns, actual.st_ctime_ns)
                            != (after.st_size, after.st_mtime_ns, after.st_ctime_ns)):
                        return {**metadata, "status": "wrapper_changed"}, None
                finally:
                    os.close(fd)
                metadata["wrapper_sha256"] = hashlib.sha256(data).hexdigest()
                return metadata, data
            finally:
                os.close(parent)
    except FileNotFoundError:
        return {**metadata, "status": "dangling_symlink" if len(seen) > 1 else "missing"}, None
    except (OSError, ValueError):
        return {**metadata, "status": "unreadable_or_unsupported_parent"}, None
    return {**metadata, "status": "symlink_limit"}, None


def _wrapper(data: bytes, release_roots: tuple[Path, ...], config_roots: tuple[Path, ...]):
    """Recognize only the simple pinned exec-wrapper form; never run it."""
    try:
        lines = [line.strip() for line in data.decode("utf-8").splitlines() if line.strip()]
        if not lines or lines[0] not in ("#!/bin/sh", "#!/bin/bash"):
            return None
        body = [line for line in lines[1:] if not line.startswith("#")]
        if len(body) != 1 or not re.search(r'(^|[ \t])"\$@"$', body[0]):
            return None
        # shlex alone discards quote semantics: '$@' is not argument forwarding.
        # Also reject shell expansions/operators in the fixed command prefix.
        if re.search(r"[$`;&|<>()*?\[\]{}!#]", body[0][:-4]):
            return None
        words = shlex.split(body[0], comments=False)
        if len(words) < 6 or words.pop(0) != "exec" or words.pop(0) != "/usr/bin/python3":
            return None
        while words and words[0] in ("-E", "-S", "-B", "-I"):
            words.pop(0)
        if len(words) != 4 or words[-1] != "$@":
            return None
        entry = _path(words[0])
        pin = None
        for root in release_roots:
            if _inside(entry, (root,)):
                parts = entry.relative_to(root).parts
                if len(parts) == 2 and re.fullmatch(r"[0-9a-f]{64}", parts[0]):
                    pin = parts[0]
        if pin is None:
            return None
        if entry.name == "fleet_client.py" and words[1] == "--config":
            config = _path(words[2])
            if config.name != "worker.json" or config.parent not in config_roots:
                return None
            return {"kind": "client", "entrypoint": entry,
                    "declared_release_pin": pin, "config": config}
        if entry.name == "fleet.py" and words[1] == "--moana-client":
            client = _path(words[2])
            if client.name in WRAPPER_NAMES[:2]:
                return {"kind": "launcher", "entrypoint": entry,
                        "declared_release_pin": pin, "delegated_client": client}
    except (UnicodeError, ValueError, IndexError):
        pass
    return None


def discover_runtime(*, home: str | Path, bin_roots: list[str | Path],
                     release_roots: list[str | Path] | None = None,
                     config_roots: list[str | Path] | None = None,
                     documented_paths: list[str | Path] | None = None) -> dict[str, Any]:
    """Return local evidence, never an authenticated roster or dispatch grant."""
    home = _path(home)
    bins = _roots(bin_roots)
    releases = _roots(release_roots if release_roots is not None else [
        home / ".local/lib/kukulu-fleet/releases", home / ".local/lib/moana-fleet/releases"])
    configs = _roots(config_roots if config_roots is not None else [
        home / ".config/kukulu-fleet", home / ".config/moana-fleet"])
    if documented_paths is None:
        documented_paths = []
    if not isinstance(documented_paths, (list, tuple)) or len(documented_paths) > 16:
        raise ValueError("at most sixteen explicit historical paths may be inspected")
    candidates = []
    for root in bins:
        for name in WRAPPER_NAMES:
            record, data = _file(root / name, bins, read_wrapper=True)
            record.update(wrapper_name=name, client_installed=False, config_present=False)
            parsed = None if data is None else _wrapper(data, releases, configs)
            record["wrapper_syntax"] = "recognized" if parsed else "unrecognized_or_unavailable"
            if parsed:
                record.update(kind=parsed["kind"], declared_release_pin=parsed["declared_release_pin"],
                              release_pin_verified=False)
                record["entrypoint"], _ = _file(parsed["entrypoint"], releases)
                if parsed["kind"] == "client":
                    record["config"], _ = _file(parsed["config"], configs)
                    record["config_present"] = record["config"]["status"] == "present"
                    record["client_installed"] = (
                        record.get("executable_mode") is True
                        and record["entrypoint"]["status"] == "present"
                        and record["entrypoint"]["size_bytes"] > 0
                        and record["entrypoint"]["resolved_path"] == str(parsed["entrypoint"]))
                    if (record["entrypoint"]["status"] == "present"
                            and record["entrypoint"]["resolved_path"] != str(parsed["entrypoint"])):
                        record["entrypoint_pin_path_redirected"] = True
                else:
                    record["delegated_client_within_search_roots"] = _inside(parsed["delegated_client"], bins)
                    record["delegated_client_path"] = str(parsed["delegated_client"])
            candidates.append(record)
    installed = [record for record in candidates if record["client_installed"]]
    ready_to_check = any(record["config_present"] for record in installed)
    historical = []
    for value in documented_paths:
        path = _path(value)
        metadata, _ = _file(path, (path.parent,))
        historical.append(metadata)
    return {
        "schema_version": 1, "operation": "read_only_local_runtime_discovery",
        "search_roots": [str(root) for root in bins],
        "release_roots": [str(root) for root in releases],
        "config_roots": [str(root) for root in configs], "candidates": candidates,
        "historical_path_observations": historical,
        "client_installed": bool(installed),
        "configured_client_file_present": ready_to_check,
        "health": {"status": "not_checked" if ready_to_check else "blocked",
                   "blocking_reasons": ([] if ready_to_check else [
                       "installed_clients_missing_config" if installed
                       else "no_recognized_client_in_searched_roots"])},
        "authenticated_enrollment_verified": False,
        "authenticated_roster": None, "dispatch_authorized": False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", required=True)
    parser.add_argument("--bin-root", required=True, action="append")
    parser.add_argument("--release-root", action="append")
    parser.add_argument("--config-root", action="append")
    parser.add_argument("--documented-path", action="append")
    args = parser.parse_args(argv)
    report = discover_runtime(home=args.home, bin_roots=args.bin_root,
                              release_roots=args.release_root, config_roots=args.config_root,
                              documented_paths=args.documented_path)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0  # A completed diagnostic is not a successful admission check.


if __name__ == "__main__":
    raise SystemExit(main())
