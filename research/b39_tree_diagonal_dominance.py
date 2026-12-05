#!/usr/bin/env python3
"""Sufficient exact-rational checker for real Appendix B.39 tree inequalities.

The proof witness is weighted diagonal dominance of A + |x|-error matrix E.
A failed sufficient test is inconclusive; it does not refute B.39.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from b40_tree_matrix_reference import (
    CheckFailure, Interval, ZERO, _entrywise_nonnegative,
    _matrix, _symmetric, _vector,
)

SCHEMA = "appendix-b-b39-dd-real-v1"


def _zero_matrix(n: int) -> list[list[Interval]]:
    return [[ZERO for _ in range(n)] for _ in range(n)]


def _add(A: list[list[Interval]], B: list[list[Interval]]) -> list[list[Interval]]:
    return [[A[i][j] + B[i][j] for j in range(len(A))]
            for i in range(len(A))]


def _sub(A: list[list[Interval]], B: list[list[Interval]]) -> list[list[Interval]]:
    return [[A[i][j] - B[i][j] for j in range(len(A))]
            for i in range(len(A))]


def _subtract_diagonal(A: list[list[Interval]], values: list[Interval],
                       indices: set[int]) -> list[list[Interval]]:
    result = [row[:] for row in A]
    for i in indices:
        result[i][i] = result[i][i] - values[i]
    return result


def _weighted_diagonal_dominance(
    A: list[list[Interval]], E: list[list[Interval]],
    w: list[Interval], label: str,
) -> list[dict[str, str]]:
    """Certify x^T A x + |x|^T E |x| >= 0 for all real x."""
    n = len(A)
    _symmetric(A, f"{label}.A")
    _symmetric(E, f"{label}.E")
    _entrywise_nonnegative(E, f"{label}.E")
    rows: list[dict[str, str]] = []
    for i in range(n):
        diagonal_lower = A[i][i].lo + E[i][i].lo
        off_diagonal_upper = Fraction(0)
        for j in range(n):
            if i == j:
                continue
            residual = max(
                Fraction(0), A[i][j].abs_upper - E[i][j].lo
            )
            off_diagonal_upper += residual * w[j].hi / w[i].lo
        margin = diagonal_lower - off_diagonal_upper
        if margin < 0:
            raise CheckFailure(
                f"{label}: weighted diagonal-dominance row {i} fails: "
                f"diagonal lower {diagonal_lower} < off-diagonal upper "
                f"{off_diagonal_upper}"
            )
        rows.append({
            "index": str(i),
            "diagonal_lower": str(diagonal_lower),
            "off_diagonal_upper": str(off_diagonal_upper),
            "margin": str(margin),
        })
    return rows


def _indices(raw: Any, n: int, label: str) -> set[int]:
    if not isinstance(raw, list):
        raise CheckFailure(f"{label}: expected an index list")
    result: set[int] = set()
    for value in raw:
        if isinstance(value, bool) or not isinstance(value, int):
            raise CheckFailure(f"{label}: indices must be integers")
        if value < 0 or value >= n or value in result:
            raise CheckFailure(f"{label}: invalid or duplicate index {value}")
        result.add(value)
    return result

def verify_payload(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
        raise CheckFailure(f"expected schema {SCHEMA!r}")
    global_data = payload.get("global")
    if not isinstance(global_data, dict):
        raise CheckFailure("global: expected an object")
    m_raw = global_data.get("m")
    if not isinstance(m_raw, list) or not m_raw:
        raise CheckFailure("global.m: expected a nonempty vector")
    n = len(m_raw)
    m = _vector(m_raw, n, "global.m")
    w = _vector(global_data.get("w"), n, "global.w")
    for j, weight in enumerate(w):
        if weight.lo <= 0:
            raise CheckFailure(f"global.w[{j}] is not certified positive")

    root_id = payload.get("root")
    nodes_raw = payload.get("nodes")
    if not isinstance(root_id, str) or not root_id:
        raise CheckFailure("root: expected a nonempty node id")
    if not isinstance(nodes_raw, list) or not nodes_raw:
        raise CheckFailure("nodes: expected a nonempty list")

    nodes: dict[str, dict[str, Any]] = {}
    for raw in nodes_raw:
        if not isinstance(raw, dict):
            raise CheckFailure("node: expected an object")
        node_id = raw.get("id")
        if not isinstance(node_id, str) or not node_id:
            raise CheckFailure("node.id: expected a nonempty string")
        if node_id in nodes:
            raise CheckFailure(f"duplicate node id {node_id!r}")
        children = raw.get("children")
        if not isinstance(children, list) or any(
            not isinstance(child, str) or not child for child in children
        ):
            raise CheckFailure(f"{node_id}.children: expected node-id strings")
        if len(set(children)) != len(children):
            raise CheckFailure(f"{node_id}.children: duplicate child id")
        U = _indices(raw.get("U"), n, f"{node_id}.U")
        matrices = {}
        for name in ("N", "V", "H", "K", "H_prime", "K_prime"):
            matrices[name] = _matrix(raw.get(name), n, f"{node_id}.{name}", square=True)
        for name in ("N", "V", "H", "K", "H_prime", "K_prime"):
            _symmetric(matrices[name], f"{node_id}.{name}")
        _entrywise_nonnegative(matrices["H_prime"], f"{node_id}.H_prime")
        _entrywise_nonnegative(matrices["K_prime"], f"{node_id}.K_prime")
        nodes[node_id] = {
            "id": node_id, "children": children, "U": U, **matrices
        }

    if root_id not in nodes:
        raise CheckFailure(f"root {root_id!r} is not in nodes")
    parent_count = {node_id: 0 for node_id in nodes}
    for node in nodes.values():
        for child in node["children"]:
            if child not in nodes:
                raise CheckFailure(f"{node['id']}: unknown child {child!r}")
            parent_count[child] += 1
    if parent_count[root_id] != 0:
        raise CheckFailure("root node must not have a parent")
    for node_id, count in parent_count.items():
        if node_id != root_id and count != 1:
            raise CheckFailure(
                f"node {node_id!r} must have exactly one parent; found {count}"
            )

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node_id: str) -> None:
        if node_id in visiting:
            raise CheckFailure(f"tree contains a cycle at {node_id!r}")
        if node_id in visited:
            return
        visiting.add(node_id)
        for child in nodes[node_id]["children"]:
            visit(child)
        visiting.remove(node_id)
        visited.add(node_id)

    visit(root_id)
    if visited != set(nodes):
        missing = sorted(set(nodes) - visited)
        raise CheckFailure(f"nodes are not connected to root: {missing}")

    root_v_rows = _weighted_diagonal_dominance(
        nodes[root_id]["V"], _zero_matrix(n), w, f"{root_id}.V_root"
    )
    node_reports = []
    for node_id, node in nodes.items():
        child_V_sum = _zero_matrix(n)
        for child_id in node["children"]:
            child_V_sum = _add(child_V_sum, nodes[child_id]["V"])

        # B.39 first inequality:
        # H_xi <= N_xi + sum_child V_child + H'_xi on |x|.
        A_first = _sub(_add(node["N"], child_V_sum), node["H"])
        first_rows = _weighted_diagonal_dominance(
            A_first, node["H_prime"], w, f"{node_id}.B39_first"
        )

        # B.39 second inequality:
        # V_xi <= K_xi - diag_{j notin U_xi}(m) + K'_xi on |x|.
        complement = set(range(n)) - node["U"]
        A_second = _subtract_diagonal(
            _sub(node["K"], node["V"]), m, complement
        )
        second_rows = _weighted_diagonal_dominance(
            A_second, node["K_prime"], w, f"{node_id}.B39_second"
        )
        node_reports.append({
            "id": node_id,
            "first_inequality": first_rows,
            "second_inequality": second_rows,
        })

    return {
        "schema": SCHEMA,
        "passed": True,
        "root": root_id,
        "root_V_psd_sufficient_witness": root_v_rows,
        "nodes": node_reports,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Sufficient real-coordinate Appendix B.39 tree checker."
    )
    parser.add_argument("payload", type=Path,
                        help="JSON payload using appendix-b-b39-dd-real-v1")
    args = parser.parse_args(argv)
    try:
        payload = json.loads(args.payload.read_text())
        report = verify_payload(payload)
    except (OSError, json.JSONDecodeError, CheckFailure) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    for node in report["nodes"]:
        print(f"PASS: node {node['id']} B.39 first and second inequalities")
    print(f"PASS: root {report['root']} V has a diagonal-dominance PSD witness")
    print("PASS: rooted-tree structure; B.39 sufficient checks only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
