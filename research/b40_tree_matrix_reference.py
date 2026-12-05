#!/usr/bin/env python3
"""Exact-rational reference checker for Appendix B.40 (real coordinates).

This checks only the local weighted row-sum condition and pivot-gap
inequalities. It is deliberately independent of python-flint and rejects
binary floats; it is not the complete certificate verifier.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path
from typing import Any

SCHEMA = "appendix-b-b40-real-v1"


class CheckFailure(ValueError):
    """An input is malformed or a required inequality is not certified."""


def _rational(text: str) -> Fraction:
    text = text.strip()
    try:
        if "/" in text:
            return Fraction(text)
        return Fraction(Decimal(text))
    except (InvalidOperation, ValueError, ZeroDivisionError, OverflowError) as exc:
        raise CheckFailure(f"not an exact finite rational: {text!r}") from exc


@dataclass(frozen=True)
class Interval:
    """Closed rational interval; all arithmetic below is exact."""

    lo: Fraction
    hi: Fraction

    @classmethod
    def parse(cls, raw: Any, label: str = "interval") -> "Interval":
        if isinstance(raw, bool) or isinstance(raw, float):
            raise CheckFailure(f"{label}: booleans/floats are not proof inputs")
        if isinstance(raw, int):
            q = Fraction(raw)
            return cls(q, q)
        if not isinstance(raw, str):
            raise CheckFailure(f"{label}: expected an integer or interval string")
        value = raw.strip()
        if value.startswith("[") and value.endswith("]"):
            parts = value[1:-1].split(",")
            if len(parts) != 2:
                raise CheckFailure(f"{label}: expected exactly two endpoints")
            lo, hi = (_rational(part) for part in parts)
        else:
            lo = hi = _rational(value)
        if lo > hi:
            raise CheckFailure(f"{label}: reversed interval [{lo}, {hi}]")
        return cls(lo, hi)

    def __add__(self, other: "Interval") -> "Interval":
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: "Interval") -> "Interval":
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other: "Interval") -> "Interval":
        products = (
            self.lo * other.lo, self.lo * other.hi,
            self.hi * other.lo, self.hi * other.hi,
        )
        return Interval(min(products), max(products))

    @property
    def abs_upper(self) -> Fraction:
        return max(abs(self.lo), abs(self.hi))

    def __str__(self) -> str:
        return f"[{self.lo}, {self.hi}]"


ZERO = Interval(Fraction(0), Fraction(0))

def _vector(raw: Any, n: int, label: str) -> list[Interval]:
    if not isinstance(raw, list) or len(raw) != n:
        raise CheckFailure(f"{label}: expected a vector of length {n}")
    return [Interval.parse(value, f"{label}[{i}]") for i, value in enumerate(raw)]


def _matrix(raw: Any, n: int, label: str, square: bool) -> list[list[Interval]]:
    if not isinstance(raw, list) or len(raw) != n:
        raise CheckFailure(f"{label}: expected {n} matrix rows")
    rows: list[list[Interval]] = []
    width: int | None = None
    for i, row in enumerate(raw):
        if not isinstance(row, list):
            raise CheckFailure(f"{label}[{i}]: expected a row")
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise CheckFailure(f"{label}: ragged matrix")
        rows.append([Interval.parse(v, f"{label}[{i}][{j}]")
                     for j, v in enumerate(row)])
    width = 0 if width is None else width
    if square and width != n:
        raise CheckFailure(f"{label}: expected an {n}x{n} matrix")
    return rows


def _symmetric(matrix: list[list[Interval]], label: str) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i):
            if matrix[i][j] != matrix[j][i]:
                raise CheckFailure(f"{label}: symmetry not certified at ({i},{j})")


def _entrywise_nonnegative(matrix: list[list[Interval]], label: str) -> None:
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value.lo < 0:
                raise CheckFailure(
                    f"{label}[{i}][{j}]: lower endpoint {value.lo} is negative"
                )


def _gram(matrix: list[list[Interval]]) -> list[list[Interval]]:
    n = len(matrix)
    width = len(matrix[0]) if n else 0
    result: list[list[Interval]] = []
    for i in range(n):
        row: list[Interval] = []
        for j in range(n):
            total = ZERO
            for k in range(width):
                total = total + matrix[i][k] * matrix[j][k]
            row.append(total)
        result.append(row)
    return result


def _check_node(node: Any, p: list[Interval], m: list[Interval],
                w: list[Interval]) -> dict[str, Any]:
    if not isinstance(node, dict):
        raise CheckFailure("node: expected an object")
    n = len(p)
    node_id = node.get("id")
    if not isinstance(node_id, str) or not node_id:
        raise CheckFailure("node.id: expected a nonempty string")

    U_raw = node.get("U")
    if not isinstance(U_raw, list):
        raise CheckFailure(f"{node_id}.U: expected an index list")
    U: list[int] = []
    for value in U_raw:
        if isinstance(value, bool) or not isinstance(value, int):
            raise CheckFailure(f"{node_id}.U: indices must be integers")
        if value < 0 or value >= n or value in U:
            raise CheckFailure(f"{node_id}.U: invalid or duplicate index {value}")
        U.append(value)

    p_xi_raw = node.get("p_xi")
    if not isinstance(p_xi_raw, dict):
        raise CheckFailure(f"{node_id}.p_xi: expected an index-to-interval object")
    if set(p_xi_raw) != {str(j) for j in U}:
        raise CheckFailure(f"{node_id}.p_xi: keys must match U exactly")

    H = _matrix(node.get("H"), n, f"{node_id}.H", square=True)
    K = _matrix(node.get("K"), n, f"{node_id}.K", square=True)
    H_prime = _matrix(node.get("H_prime"), n, f"{node_id}.H_prime", square=True)
    K_prime = _matrix(node.get("K_prime"), n, f"{node_id}.K_prime", square=True)
    Y_prime = _matrix(node.get("Y_prime"), n, f"{node_id}.Y_prime", square=False)
    Y = _matrix(node.get("Y"), n, f"{node_id}.Y", square=False)

    for matrix, name in ((H, "H"), (K, "K"),
                         (H_prime, "H_prime"), (K_prime, "K_prime")):
        _symmetric(matrix, f"{node_id}.{name}")
    _entrywise_nonnegative(H_prime, f"{node_id}.H_prime")
    _entrywise_nonnegative(K_prime, f"{node_id}.K_prime")

    for j in U:
        p_local = Interval.parse(p_xi_raw[str(j)], f"{node_id}.p_xi[{j}]")
        if p_local.lo <= 0:
            raise CheckFailure(f"{node_id}.p_xi[{j}]: pivot value is not positive")
        available = p[j].lo - m[j].hi
        if p_local.hi > available:
            raise CheckFailure(
                f"{node_id}.p_xi[{j}] <= p[{j}]-m[{j}] not certified: "
                f"{p_local.hi} > {available}"
            )

    for j, weight in enumerate(w):
        if weight.lo <= 0:
            raise CheckFailure(f"{node_id}: w[{j}] is not certified positive")

    gram_prime = _gram(Y_prime)
    gram = _gram(Y)
    U_set = set(U)
    B: list[list[Interval]] = []
    for i in range(n):
        row = []
        for j in range(n):
            value = H[i][j]
            if i == j and i in U_set:
                value = value - p[j]
            value = value - gram_prime[i][j] + gram[i][j] - K[i][j]
            row.append(value)
        B.append(row)

    rows = []
    for i in range(n):
        weighted_upper = Fraction(0)
        for j in range(n):
            numerator = (B[i][j].abs_upper
                         + H_prime[i][j].hi + K_prime[i][j].hi)
            weighted_upper += numerator / w[j].lo
        row_upper = w[i].hi * weighted_upper
        m_lower = m[i].lo
        if row_upper > m_lower:
            raise CheckFailure(
                f"{node_id}: B.40 row {i} fails: upper bound {row_upper} "
                f"> lower m[{i}]={m_lower}"
            )
        rows.append({
            "index": i,
            "row_upper": str(row_upper),
            "m_lower": str(m_lower),
            "passed": True,
        })

    return {"id": node_id, "passed": True, "rows": rows}

def verify_payload(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
        raise CheckFailure(f"expected schema {SCHEMA!r}")
    global_data = payload.get("global")
    if not isinstance(global_data, dict):
        raise CheckFailure("global: expected an object")
    p_raw = global_data.get("p")
    if not isinstance(p_raw, list):
        raise CheckFailure("global.p: expected a vector")
    n = len(p_raw)
    if n == 0:
        raise CheckFailure("global.p: at least one global unknown is required")
    p = _vector(p_raw, n, "global.p")
    m = _vector(global_data.get("m"), n, "global.m")
    w = _vector(global_data.get("w"), n, "global.w")

    nodes = payload.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        raise CheckFailure("nodes: expected a nonempty list")
    seen: set[str] = set()
    results = []
    for node in nodes:
        result = _check_node(node, p, m, w)
        if result["id"] in seen:
            raise CheckFailure(f"duplicate node id {result['id']!r}")
        seen.add(result["id"])
        results.append(result)
    return {"schema": SCHEMA, "passed": True, "nodes": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check the real-coordinate Appendix B.40 node row bounds."
    )
    parser.add_argument("payload", type=Path,
                        help="JSON payload using appendix-b-b40-real-v1")
    args = parser.parse_args(argv)
    try:
        payload = json.loads(args.payload.read_text())
        report = verify_payload(payload)
    except (OSError, json.JSONDecodeError, CheckFailure) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    for node in report["nodes"]:
        for row in node["rows"]:
            print(
                f"PASS: node {node['id']} B.40 row {row['index']}: "
                f"{row['row_upper']} <= {row['m_lower']}"
            )
    print(f"PASS: {len(report['nodes'])} node(s); B.40 only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
