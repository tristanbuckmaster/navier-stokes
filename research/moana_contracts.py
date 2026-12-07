"""Validation for immutable Moana research task and result manifests.

Pure validation only: this module performs no network, filesystem, process,
artifact-transfer, or Git operations.
"""
from __future__ import annotations

import math
import re
from typing import Any, Mapping

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_GIT_COMMIT = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
_PROOF_STATUSES = {
    "exploratory",
    "numerical",
    "interval-validated",
    "lean-kernel-checked",
    "independently-proved",
}
_PROOF_GRADE_STATUSES = {
    "interval-validated",
    "lean-kernel-checked",
    "independently-proved",
}
_TEST_STATUSES = {"pass", "fail", "skip"}
_SECRET_FRAGMENTS = ("token", "password", "secret", "credential", "private_key", "access_key")


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_sha256(value: Any) -> bool:
    return isinstance(value, str) and bool(_SHA256.fullmatch(value))


def _secret_key_paths(value: Any, path: str = "$") -> list[str]:
    found: list[str] = []
    if isinstance(value, Mapping):
        for key, child in value.items():
            key_text = str(key).lower()
            if any(fragment in key_text for fragment in _SECRET_FRAGMENTS):
                found.append(f"{path}.{key}")
            found.extend(_secret_key_paths(child, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_secret_key_paths(child, f"{path}[{index}]"))
    return found


def validate_task_manifest(
    task: Mapping[str, Any],
    policy: Mapping[str, Any] | None = None,
) -> list[str]:
    """Validate a task manifest and optional worker resource policy."""
    if not isinstance(task, Mapping):
        return ["invalid:task"]
    if policy is not None and not isinstance(policy, Mapping):
        return ["invalid:policy"]
    errors: list[str] = []
    required = (
        "schema_version", "task_id", "domain", "question", "git_commit",
        "kernel", "inputs", "budgets", "deterministic_seed",
        "proof_obligations", "result_schema_version", "transport",
    )
    for key in required:
        if key not in task:
            errors.append(f"missing:{key}")

    if task.get("schema_version") != "moana-task-v1":
        errors.append("unsupported_task_schema")
    for key in ("task_id", "domain", "question", "result_schema_version"):
        if key in task and not _nonempty_string(task[key]):
            errors.append(f"invalid:{key}")
    if "git_commit" in task and not (
        isinstance(task["git_commit"], str) and _GIT_COMMIT.fullmatch(task["git_commit"])
    ):
        errors.append("invalid:git_commit")

    kernel = task.get("kernel")
    if not isinstance(kernel, Mapping):
        errors.append("invalid:kernel")
    else:
        for key in ("name", "version", "abi_version", "target_arch"):
            if not _nonempty_string(kernel.get(key)):
                errors.append(f"invalid:kernel.{key}")
        if not _is_sha256(kernel.get("sha256")):
            errors.append("invalid:kernel.sha256")

    inputs = task.get("inputs")
    if not isinstance(inputs, list):
        errors.append("invalid:inputs")
    else:
        for index, item in enumerate(inputs):
            prefix = f"inputs[{index}]"
            if not isinstance(item, Mapping):
                errors.append(f"invalid:{prefix}")
                continue
            if not _nonempty_string(item.get("name")):
                errors.append(f"invalid:{prefix}.name")
            if not _nonempty_string(item.get("location")):
                errors.append(f"invalid:{prefix}.location")
            elif str(item["location"]).lower().startswith(("http://", "https://")):
                errors.append(f"public_url_forbidden:{prefix}.location")
            if not _is_sha256(item.get("sha256")):
                errors.append(f"invalid:{prefix}.sha256")
            size = item.get("size_bytes")
            if type(size) is not int or size < 0:
                errors.append(f"invalid:{prefix}.size_bytes")

    budgets = task.get("budgets")
    if not isinstance(budgets, Mapping):
        errors.append("invalid:budgets")
    else:
        for key in ("cpu_slots", "memory_gib", "wall_seconds", "output_bytes"):
            value = budgets.get(key)
            if type(value) is not int or value <= 0:
                errors.append(f"invalid:budgets.{key}")
        if policy is not None:
            pool = policy.get("worker_pool", {})
            runtime = policy.get("runtime", {})
            if not isinstance(pool, Mapping):
                errors.append("invalid:policy.worker_pool")
                pool = {}
            if not isinstance(runtime, Mapping):
                errors.append("invalid:policy.runtime")
                runtime = {}
            max_cpu = pool.get("max_cpu_slots_per_worker")
            max_wall = runtime.get("max_wall_seconds")
            if type(budgets.get("cpu_slots")) is int and type(max_cpu) is int:
                if budgets["cpu_slots"] > max_cpu:
                    errors.append("budget_exceeds_policy:cpu_slots")
            if type(budgets.get("wall_seconds")) is int and type(max_wall) is int:
                if budgets["wall_seconds"] > max_wall:
                    errors.append("budget_exceeds_policy:wall_seconds")

    seed = task.get("deterministic_seed")
    if not (type(seed) is int or _nonempty_string(seed)):
        errors.append("invalid:deterministic_seed")
    obligations = task.get("proof_obligations")
    if not isinstance(obligations, list) or any(not _nonempty_string(x) for x in obligations):
        errors.append("invalid:proof_obligations")

    transport = task.get("transport")
    if not isinstance(transport, Mapping):
        errors.append("invalid:transport")
    else:
        if transport.get("public_egress") is not False:
            errors.append("public_egress_forbidden")
        if transport.get("path_kind") != "same_vpc":
            errors.append("transport_path_not_verified_same_vpc")
        if transport.get("transfer_cost_path_verified") is not True:
            errors.append("transport_cost_path_not_verified")
        if not _is_sha256(transport.get("route_evidence_sha256")):
            errors.append("transport_route_evidence_missing_or_invalid")

    for path in _secret_key_paths(task):
        errors.append(f"secret_field_forbidden:{path}")
    return errors


def validate_result_manifest(
    result: Mapping[str, Any],
    task: Mapping[str, Any],
) -> list[str]:
    """Validate a worker result against its immutable task manifest."""
    if not isinstance(result, Mapping):
        return ["invalid:result"]
    if not isinstance(task, Mapping):
        return ["invalid:task"]
    task_errors = validate_task_manifest(task)
    if task_errors:
        return [f"invalid_task:{error}" for error in task_errors]
    errors: list[str] = []
    required = (
        "schema_version", "task_id", "worker_id", "kernel_sha256",
        "input_sha256", "outputs", "exit_code", "elapsed_seconds",
        "cpu_seconds", "peak_rss_bytes", "tests", "proof_status",
    )
    for key in required:
        if key not in result:
            errors.append(f"missing:{key}")
    if result.get("schema_version") != "moana-result-v1":
        errors.append("unsupported_result_schema")
    if result.get("task_id") != task.get("task_id"):
        errors.append("task_id_mismatch")
    if not _nonempty_string(result.get("worker_id")):
        errors.append("invalid:worker_id")

    expected_kernel = task.get("kernel", {}).get("sha256") if isinstance(task.get("kernel"), Mapping) else None
    if not _is_sha256(result.get("kernel_sha256")):
        errors.append("invalid:kernel_sha256")
    elif result.get("kernel_sha256") != expected_kernel:
        errors.append("kernel_digest_mismatch")

    expected_inputs = sorted(
        item.get("sha256") for item in task.get("inputs", [])
        if isinstance(item, Mapping) and _is_sha256(item.get("sha256"))
    )
    supplied_inputs = result.get("input_sha256")
    if not isinstance(supplied_inputs, list) or any(not _is_sha256(x) for x in supplied_inputs):
        errors.append("invalid:input_sha256")
    elif sorted(supplied_inputs) != expected_inputs:
        errors.append("input_digest_mismatch")

    outputs = result.get("outputs")
    if not isinstance(outputs, list):
        errors.append("invalid:outputs")
    else:
        for index, item in enumerate(outputs):
            prefix = f"outputs[{index}]"
            if not isinstance(item, Mapping):
                errors.append(f"invalid:{prefix}")
                continue
            if not _nonempty_string(item.get("name")):
                errors.append(f"invalid:{prefix}.name")
            if not _is_sha256(item.get("sha256")):
                errors.append(f"invalid:{prefix}.sha256")
            size = item.get("size_bytes")
            if type(size) is not int or size < 0:
                errors.append(f"invalid:{prefix}.size_bytes")
            location = item.get("location")
            if not _nonempty_string(location):
                errors.append(f"invalid:{prefix}.location")
            elif str(location).lower().startswith(("http://", "https://")):
                errors.append(f"public_url_forbidden:{prefix}.location")

    if type(result.get("exit_code")) is not int:
        errors.append("invalid:exit_code")
    elif result["exit_code"] != 0:
        errors.append("execution_failed:exit_code")
    for key in ("elapsed_seconds", "cpu_seconds"):
        value = result.get(key)
        valid_number = (
            type(value) is int and value >= 0
        ) or (
            type(value) is float and math.isfinite(value) and value >= 0
        )
        if not valid_number:
            errors.append(f"invalid:{key}")
    rss = result.get("peak_rss_bytes")
    if type(rss) is not int or rss < 0:
        errors.append("invalid:peak_rss_bytes")

    proof_status = result.get("proof_status")
    proof_grade = (
        isinstance(proof_status, str) and proof_status in _PROOF_GRADE_STATUSES
    )
    tests = result.get("tests")
    if not isinstance(tests, list):
        errors.append("invalid:tests")
    else:
        if proof_grade and not tests:
            errors.append("proof_tests_missing")
        for index, item in enumerate(tests):
            if not isinstance(item, Mapping):
                errors.append(f"invalid:tests[{index}]")
                continue
            if not _nonempty_string(item.get("name")):
                errors.append(f"invalid:tests[{index}].name")
            status = item.get("status")
            if not isinstance(status, str) or status not in _TEST_STATUSES:
                errors.append(f"invalid:tests[{index}].status")
            elif proof_grade and status != "pass":
                errors.append(f"proof_test_not_passed:tests[{index}]")
    if not isinstance(proof_status, str) or proof_status not in _PROOF_STATUSES:
        errors.append("invalid:proof_status")
    artifacts = result.get("proof_artifacts", {})
    if not isinstance(artifacts, Mapping):
        errors.append("invalid:proof_artifacts")
        artifacts = {}

    if proof_status == "interval-validated":
        if not _is_sha256(artifacts.get("interval_certificate_sha256")):
            errors.append("interval_certificate_missing_or_invalid")
        # An absent discriminator preserves the original finite-precision
        # contract. Exact rational arithmetic has no floating precision to
        # declare; even a null/zero sentinel would conflate the two modes.
        # This declaration does not check the certificate's mathematical
        # predicates or establish the provenance of its rational inputs.
        arithmetic = artifacts.get("interval_arithmetic_kind", "finite-precision")
        if type(arithmetic) is not str or arithmetic not in {
            "finite-precision", "exact-rational",
        }:
            errors.append("interval_arithmetic_kind_invalid")
        elif arithmetic == "exact-rational":
            if "interval_precision_bits" in artifacts:
                errors.append("interval_precision_forbidden_for_exact_rational")
        else:
            bits = artifacts.get("interval_precision_bits")
            if type(bits) is not int or bits <= 0:
                errors.append("interval_precision_missing_or_invalid")
    elif proof_status == "lean-kernel-checked":
        if not _nonempty_string(artifacts.get("lean_version")):
            errors.append("lean_version_missing")
        if not _is_sha256(artifacts.get("theorem_statement_sha256")):
            errors.append("theorem_statement_digest_missing_or_invalid")
        if not _is_sha256(artifacts.get("proof_artifact_sha256")):
            errors.append("lean_proof_artifact_missing_or_invalid")
    elif proof_status == "independently-proved":
        if not _is_sha256(artifacts.get("proof_artifact_sha256")):
            errors.append("independent_proof_artifact_missing_or_invalid")
        if artifacts.get("independent_review") is not True:
            errors.append("independent_review_not_recorded")

    for path in _secret_key_paths(result):
        errors.append(f"secret_field_forbidden:{path}")
    return errors


def classify_claim(result: Mapping[str, Any], validation_errors: list[str]) -> str:
    """Classify only a result that the caller has explicitly validated."""
    if not isinstance(result, Mapping) or not isinstance(validation_errors, list):
        return "rejected"
    if validation_errors:
        return "rejected"
    status = result.get("proof_status")
    if status == "independently-proved":
        return "independent-proof-candidate"
    if status == "lean-kernel-checked":
        return "lean-kernel-checked"
    if status == "interval-validated":
        return "interval-validated"
    if status == "numerical":
        return "numerical-only"
    return "exploratory"
