"""Bounded local Git object metadata probes with every Git transport denied.

This is for already-authorized repository observation, not worker admission.
It never fetches, changes refs, checks out files, or signals existing jobs.
The Git executable, repository location and caller remain trusted inputs.
"""
from __future__ import annotations

import argparse
import json
import math
import os
from pathlib import Path
import re
import selectors
import signal
import subprocess
import time
from typing import Any

_OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})\Z")
_OUTPUT_BYTES_MAX = 512
_TIMEOUT_SECONDS_MAX = 10.0


def offline_git_environment() -> dict[str, str]:
    """Remove inherited Git routing/config and deny all transport protocols."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update({
        "GIT_ALLOW_PROTOCOL": "",
        "GIT_NO_LAZY_FETCH": "1",
        "GIT_NO_REPLACE_OBJECTS": "1",
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_SYSTEM": os.devnull,
        "GIT_CONFIG_COUNT": "0",
        "LC_ALL": "C",
    })
    return env


def _terminate_owned_group(process: subprocess.Popen) -> bool:
    """Only for a process created here with start_new_session=True.

    Kill the group even if the immediate child exits after SIGTERM: a helper
    can keep its stdout open or ignore SIGTERM after its parent has exited.
    No caller-provided or pre-existing PID is accepted by the public API.
    """
    # Once the leader is reaped its numeric PID/PGID can be reused. Do not
    # signal that number again. This also handles a cancellation after wait.
    if process.returncode is not None:
        return False
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    except OSError:
        return False
    # Keep the leader unreaped through the last group signal. Even when it
    # exits on TERM, its zombie reserves the PID during this bounded grace.
    time.sleep(0.2)
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    except OSError:
        return False
    try:
        process.wait(timeout=1.0)
    except subprocess.TimeoutExpired:
        return False
    return True


def _bounded_probe(argv: list[str], oid: str, timeout_seconds: float) -> tuple[int | None, bytes, str | None]:
    started = time.monotonic()
    process = subprocess.Popen(
        argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, env=offline_git_environment(),
        start_new_session=True,
    )
    output = bytearray()
    error: str | None = None
    try:
        try:
            process.stdin.write(oid.encode("ascii") + b"\n")
            process.stdin.close()
        except BrokenPipeError:
            pass
        os.set_blocking(process.stdout.fileno(), False)
        with selectors.DefaultSelector() as selector:
            selector.register(process.stdout, selectors.EVENT_READ)
            while True:
                remaining = timeout_seconds - (time.monotonic() - started)
                if remaining <= 0:
                    error = "git_probe_timeout"
                    break
                if not selector.select(remaining):
                    error = "git_probe_timeout"
                    break
                chunk = os.read(process.stdout.fileno(), _OUTPUT_BYTES_MAX + 1 - len(output))
                if not chunk:
                    try:
                        process.wait(timeout=max(0.001, timeout_seconds - (time.monotonic() - started)))
                    except subprocess.TimeoutExpired:
                        error = "git_probe_timeout"
                    break
                output.extend(chunk)
                if len(output) > _OUTPUT_BYTES_MAX:
                    error = "git_probe_output_limit"
                    break
        if error is not None and not _terminate_owned_group(process):
            error += "_cleanup_incomplete"
        return process.returncode, bytes(output), error
    except BaseException:
        _terminate_owned_group(process)
        raise
    finally:
        process.stdin.close()
        process.stdout.close()


def probe_local_object(
    repository: str | Path,
    object_id: str,
    *,
    timeout_seconds: float = 5.0,
    git_executable: str = "git",
) -> dict[str, Any]:
    """Return available/missing/unknown for one full object ID, without fetch.

    The timeout bounds the spawned Git command, with at most 1.2 seconds of
    additional cleanup. This is not a CPU/memory sandbox or a fleet lease.
    """
    if os.name != "posix":
        raise ValueError("offline Git probes require POSIX process-group isolation")
    if type(object_id) is not str or _OID.fullmatch(object_id) is None or set(object_id) == {"0"}:
        raise ValueError("object_id must be a nonzero full lowercase SHA-1 or SHA-256")
    try:
        valid_timeout = (type(timeout_seconds) in (int, float)
                         and math.isfinite(timeout_seconds)
                         and 0 < timeout_seconds <= _TIMEOUT_SECONDS_MAX)
    except (ValueError, OverflowError):
        valid_timeout = False
    if not valid_timeout:
        raise ValueError("timeout_seconds must be finite and in (0, 10]")
    if type(git_executable) is not str or not git_executable or "\0" in git_executable:
        raise ValueError("git_executable must be a trusted executable name or path")
    repo = Path(repository).resolve(strict=True)
    if not repo.is_dir():
        raise ValueError("repository must be a directory")
    argv = [
        git_executable, "--no-optional-locks", "-c", "core.hooksPath=" + os.devnull,
        "-c", "core.fsmonitor=false", "-c", "maintenance.auto=false",
        "-c", "gc.auto=0", "-c", "fetch.parallel=1",
        "-c", "submodule.fetchJobs=1", "-c", "fetch.recurseSubmodules=false",
        "-c", "pack.threads=1", "-C", str(repo), "cat-file",
        "--batch-check=%(objectname) %(objecttype) %(objectsize)",
    ]
    result = {
        "schema_version": 1, "object_id": object_id, "status": "unknown",
        "object_type": None, "size_bytes": None, "reason": "git_probe_failed",
        "git_protocols_allowed": [], "dispatch_permitted": False,
    }
    try:
        code, output, error = _bounded_probe(argv, object_id, float(timeout_seconds))
    except OSError:
        result["reason"] = "git_probe_unavailable"
        return result
    if error is not None:
        result["reason"] = error
        return result
    if code != 0:
        return result
    if output == f"{object_id} missing\n".encode("ascii"):
        result.update(status="missing", reason="object_not_available_locally")
        return result
    match = re.fullmatch(
        rb"([0-9a-f]{40}|[0-9a-f]{64}) (blob|tree|commit|tag) ([0-9]{1,20})\n", output,
    )
    if match is None or match[1].decode("ascii") != object_id:
        result["reason"] = "git_probe_invalid_output"
        return result
    size = int(match[3])
    if size > (1 << 64) - 1:
        result["reason"] = "git_probe_invalid_output"
        return result
    result.update(status="available", object_type=match[2].decode("ascii"),
                  size_bytes=size, reason="object_available_locally")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--object-id", required=True)
    parser.add_argument("--timeout-seconds", type=float, default=5.0)
    args = parser.parse_args()
    try:
        report = probe_local_object(args.repository, args.object_id, timeout_seconds=args.timeout_seconds)
    except (ValueError, OSError):
        print(json.dumps({"status": "unknown", "reason": "invalid_probe_request", "dispatch_permitted": False}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return {"available": 0, "missing": 1, "unknown": 2}[report["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
