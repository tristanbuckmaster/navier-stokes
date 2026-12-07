"""Fail-closed metadata registry for versioned Moana research plugins.

This validates plugin manifests only. It never loads native code, dispatches
work, or treats a SHA-256 digest as a signature. Native execution remains
subject to a trusted signature verifier and an OS/container sandbox.
"""
from __future__ import annotations

from pathlib import PurePosixPath
import re
from typing import Any


ABI_VERSION = 1
SUPPORTED_DOMAINS = frozenset({"navier-stokes", "mathematics", "physics"})
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_PLUGIN_ID = re.compile(r"^[a-z][a-z0-9-]*\.[a-z][a-z0-9.-]*$")
_VERSION = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


class RegistryError(ValueError):
    """Registry data fail a strict validation rule."""


def _safe_relative_artifact(value: Any) -> bool:
    if not isinstance(value, str) or not value or "\\" in value:
        return False
    path = PurePosixPath(value)
    return (
        not path.is_absolute()
        and bool(path.parts)
        and all(part not in ("", ".", "..") for part in path.parts)
    )


def validate_registry(
    registry: Any,
    *,
    host_architecture: str,
    primary_objective_complete: bool = False,
) -> dict[str, Any]:
    """Validate registry metadata; return a summary or raise RegistryError."""
    if not isinstance(registry, dict):
        raise RegistryError("registry must be an object")
    if type(registry.get("schema_version")) is not int or registry["schema_version"] != 1:
        raise RegistryError("schema_version must be integer 1")
    if host_architecture not in {"aarch64", "x86_64"}:
        raise RegistryError("unsupported host architecture")
    if type(primary_objective_complete) is not bool:
        raise RegistryError("primary_objective_complete must be boolean")

    policy = registry.get("runtime_policy")
    if not isinstance(policy, dict):
        raise RegistryError("runtime_policy is required")
    if policy.get("primary_objective") != "unforced-3d-navier-stokes-blowup":
        raise RegistryError("primary objective cannot be changed")
    if policy.get("swap_policy") != "task-boundary-only":
        raise RegistryError("plugins may only swap at task boundaries")
    if policy.get("native_execution_requires_signature") is not True:
        raise RegistryError("native execution must require a signature")
    if policy.get("native_execution_requires_sandbox") is not True:
        raise RegistryError("native execution must require an OS/container sandbox")
    if policy.get("target_architecture") != host_architecture:
        raise RegistryError("registry target architecture does not match host")
    enabled_domains = policy.get("enabled_domains")
    if (
        not isinstance(enabled_domains, list)
        or any(not isinstance(x, str) for x in enabled_domains)
        or len(enabled_domains) != len(set(enabled_domains))
        or not set(enabled_domains) <= SUPPORTED_DOMAINS
        or "navier-stokes" not in enabled_domains
    ):
        raise RegistryError("enabled_domains must include only supported domains and retain Navier-Stokes")
    if not primary_objective_complete and set(enabled_domains) != {"navier-stokes"}:
        raise RegistryError("mathematics/physics domains remain gated until the primary objective is complete")

    domains = registry.get("domains")
    if not isinstance(domains, list):
        raise RegistryError("domains must be a list")
    domain_map: dict[str, dict[str, Any]] = {}
    for entry in domains:
        if not isinstance(entry, dict):
            raise RegistryError("domain entry must be an object")
        domain_id = entry.get("domain_id")
        if domain_id not in SUPPORTED_DOMAINS or domain_id in domain_map:
            raise RegistryError("unsupported or duplicate domain_id")
        expected_state = "enabled" if domain_id in enabled_domains else "gated"
        if entry.get("state") != expected_state:
            raise RegistryError("domain state disagrees with runtime policy")
        domain_map[domain_id] = entry
    if set(domain_map) != SUPPORTED_DOMAINS:
        raise RegistryError("registry must declare all supported research domains")

    plugins = registry.get("plugins")
    if not isinstance(plugins, list):
        raise RegistryError("plugins must be a list")
    ids: set[str] = set()
    enabled_count = 0
    for plugin in plugins:
        if not isinstance(plugin, dict):
            raise RegistryError("plugin entry must be an object")
        plugin_id = plugin.get("plugin_id")
        if not isinstance(plugin_id, str) or not _PLUGIN_ID.fullmatch(plugin_id) or plugin_id in ids:
            raise RegistryError("plugin_id is invalid or duplicated")
        ids.add(plugin_id)
        domain = plugin.get("domain")
        if domain not in SUPPORTED_DOMAINS or domain not in domain_map:
            raise RegistryError("plugin domain is not registered")
        if plugin_id.split(".", 1)[0] != {"navier-stokes": "ns", "mathematics": "math", "physics": "phys"}[domain]:
            raise RegistryError("plugin_id namespace does not match domain")
        if type(plugin.get("enabled")) is not bool:
            raise RegistryError("plugin enabled flag must be boolean")
        status = plugin.get("status")
        if status == "planned":
            if plugin["enabled"]:
                raise RegistryError("planned plugins cannot be enabled")
            if any(k in plugin for k in ("artifact", "sha256", "signature_ref", "sandbox_profile")):
                raise RegistryError("planned plugins cannot claim an artifact or execution attestation")
            continue
        if status != "verified":
            raise RegistryError("plugin status must be planned or verified")
        if type(plugin.get("abi_version")) is not int or plugin["abi_version"] != ABI_VERSION:
            raise RegistryError("unsupported plugin ABI version")
        targets = plugin.get("target_architectures")
        if (
            not isinstance(targets, list)
            or not targets
            or any(x not in {"aarch64", "x86_64"} for x in targets)
            or len(targets) != len(set(targets))
            or host_architecture not in targets
        ):
            raise RegistryError("plugin target architecture is incompatible")
        if not isinstance(plugin.get("version"), str) or not _VERSION.fullmatch(plugin["version"]):
            raise RegistryError("plugin version must be semantic major.minor.patch")
        if not _safe_relative_artifact(plugin.get("artifact")):
            raise RegistryError("plugin artifact must be a safe relative path")
        if not isinstance(plugin.get("sha256"), str) or not _SHA256.fullmatch(plugin["sha256"]):
            raise RegistryError("plugin SHA-256 is invalid")
        if not isinstance(plugin.get("signature_ref"), str) or not plugin["signature_ref"].startswith("secret://"):
            raise RegistryError("plugin signature_ref must be an opaque secret reference")
        if not isinstance(plugin.get("sandbox_profile"), str) or not plugin["sandbox_profile"]:
            raise RegistryError("verified native plugin requires a sandbox profile")
        if plugin.get("self_test_passed") is not True or plugin.get("differential_test_passed") is not True:
            raise RegistryError("verified plugin requires self-test and differential-test receipts")
        if plugin["enabled"]:
            if domain not in enabled_domains:
                raise RegistryError("plugin domain is gated")
            enabled_count += 1

    return {
        "valid": True,
        "host_architecture": host_architecture,
        "enabled_domains": tuple(enabled_domains),
        "plugin_count": len(plugins),
        "enabled_plugin_count": enabled_count,
        "native_code_loaded": False,
        "dispatch_enabled": False,
    }
