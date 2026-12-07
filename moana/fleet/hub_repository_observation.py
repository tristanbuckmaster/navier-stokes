"""One offline commit-presence observation for an already authorized hub task.

The controller pins the repository path and SHA. This module does not decide
whether observation may run or verify the checkout, remote, graph or publication.
"""
from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from moana.fleet.offline_git import probe_local_object

_PROBE_KEYS = {
    "schema_version", "object_id", "status", "object_type", "size_bytes",
    "reason", "git_protocols_allowed", "dispatch_permitted",
}


def observe_hub_commit(
    repository: str | Path,
    pinned_commit_sha: str,
    *,
    timeout_seconds: float = 5.0,
) -> dict[str, Any]:
    """Observe one controller-pinned SHA-1 commit without fetch or retry.

    Resource and identity authorization must precede this call. An available
    object only establishes local metadata presence at observation time. It
    does not establish HEAD, clean worktree, ancestry, full graph availability,
    object-content integrity, publication, or permission to run another task.
    """
    if (type(pinned_commit_sha) is not str
            or re.fullmatch(r"[0-9a-f]{40}", pinned_commit_sha) is None
            or pinned_commit_sha == "0" * 40):
        raise ValueError("pinned_commit_sha must be a nonzero full lowercase SHA-1")
    result = {
        "schema": "moana.hub.commit_observation.v1",
        "pinned_commit_sha": pinned_commit_sha,
        "local_commit_available": False,
        "object_status": "unknown",
        "object_type": None,
        "size_bytes": None,
        "reason": "invalid_offline_probe_result",
        "dispatch_authorized": False,
        "publication_verification": "not_assessed",
        "scientific_verification": "not_assessed",
    }
    try:
        probe = probe_local_object(repository, pinned_commit_sha,
                                   timeout_seconds=timeout_seconds)
    except (OSError, ValueError):
        result["reason"] = "offline_probe_request_failed"
        return result
    if (type(probe) is not dict or set(probe) != _PROBE_KEYS
            or type(probe["schema_version"]) is not int or probe["schema_version"] != 1
            or type(probe["object_id"]) is not str or probe["object_id"] != pinned_commit_sha
            or type(probe["status"]) is not str
            or probe["status"] not in {"available", "missing", "unknown"}
            or type(probe["git_protocols_allowed"]) is not list
            or probe["git_protocols_allowed"] != []
            or probe["dispatch_permitted"] is not False
            or type(probe["reason"]) is not str
            or re.fullmatch(r"[a-z_]{1,96}", probe["reason"]) is None):
        return result
    if probe["status"] != "available":
        if probe["object_type"] is not None or probe["size_bytes"] is not None:
            return result
        result.update(object_status=probe["status"], reason=probe["reason"])
        return result
    if (type(probe["object_type"]) is not str
            or probe["object_type"] not in {"commit", "blob", "tree", "tag"}
            or type(probe["size_bytes"]) is not int
            or not 0 <= probe["size_bytes"] <= (1 << 64) - 1):
        return result
    is_commit = probe["object_type"] == "commit"
    result.update(
        object_status="available", object_type=probe["object_type"],
        size_bytes=probe["size_bytes"], local_commit_available=is_commit,
        reason="commit_available_locally" if is_commit else "pinned_object_is_not_commit",
    )
    return result
