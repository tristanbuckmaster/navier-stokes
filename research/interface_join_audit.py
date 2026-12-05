#!/usr/bin/env python3
"""Exact-rational audit of piecewise multiplier interface traces.

Input schema:
{
  "schema": "navier_stokes.interface_join_traces.v1",
  "interfaces": [{
    "id": "plane-y3=0",
    "kind": "mirrored_plane",
    "multipliers": {
      "strain": {"lower": ["1", "-2", "3"], "upper": ["1", "2", "3"]},
      "vorticity": {"lower": ["1", "-2", "3"], "upper": ["1", "2", "3"]},
      "eps": {"lower": ["1"], "upper": ["1"]},
      "mu": {"lower": ["1"], "upper": ["1"]}
    }
  }]
}

Trace arrays contain exact rational derivatives in each local chart coordinate.
At a mirrored plane, upper[o] must equal (-1)^o * lower[o]. At an ordinary
mesh interface, upper[o] must equal lower[o].

This checks trace joins only. It does not reconstruct spline coefficients,
prove global C2/Lipschitz bounds, inspect the external certificate, or prove
the Navier-Stokes theorem. A passing report is not certificate verification.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys


SCHEMA = "navier_stokes.interface_join_traces.v1"
MAX_INPUT_BYTES = 1_048_576
MAX_INTERFACES = 512
POLICY = {
    "strain": {
        "join_order": 2,
        "derivative_order_used": 2,
        "formula": "WeightValues.strainWeight -> PieceWeights.convD -> baseDensity",
        "global_regularity": "ContDiff R 2; baseDensity uses secondDerivNorm",
        "lipschitz_hypothesis_required": False,
    },
    "vorticity": {
        "join_order": 2,
        "derivative_order_used": 2,
        "formula": "WeightValues.vorticityWeight -> PieceWeights.convZ -> baseDensity",
        "global_regularity": "ContDiff R 2; baseDensity uses secondDerivNorm",
        "lipschitz_hypothesis_required": False,
    },
    "eps": {
        "join_order": 0,
        "derivative_order_used": 1,
        "formula": "EpsPiece.wt in pieceEpsBlock through wtGrad",
        "global_regularity": "LipschitzWith K required separately",
        "lipschitz_hypothesis_required": True,
    },
    "mu": {
        "join_order": 0,
        "derivative_order_used": 1,
        "formula": "MuPiece.wt in pieceMuBlock through wtGrad",
        "global_regularity": "LipschitzWith K required separately",
        "lipschitz_hypothesis_required": True,
    },
}


def _exact_fraction(value, where):
    if type(value) is int:
        return Fraction(value)
    if not isinstance(value, str) or len(value) > 128:
        raise ValueError(f"{where}: trace must be an integer or exact rational string")
    match = re.fullmatch(r"([+-]?\d+)(?:/([+-]?\d+))?", value)
    if not match:
        raise ValueError(f"{where}: trace must be an exact rational, not a float")
    numerator = int(match.group(1))
    denominator = int(match.group(2) or "1")
    if denominator == 0:
        raise ValueError(f"{where}: zero denominator")
    return Fraction(numerator, denominator)


def _fraction_text(value):
    return str(value)


def _expected_sign(kind, order):
    return -1 if kind == "mirrored_plane" and order % 2 else 1


def _audit_multiplier(name, item, kind, interface_id):
    policy = POLICY[name]
    if not isinstance(item, dict) or set(item) != {"lower", "upper"}:
        raise ValueError(f"{interface_id}/{name}: expected exactly lower and upper traces")
    lower_raw, upper_raw = item["lower"], item["upper"]
    if not isinstance(lower_raw, list) or not isinstance(upper_raw, list):
        raise ValueError(f"{interface_id}/{name}: traces must be arrays")
    if len(lower_raw) != len(upper_raw) or not 1 <= len(lower_raw) <= 3:
        raise ValueError(f"{interface_id}/{name}: trace arrays must have equal length 1..3")
    if len(lower_raw) < policy["join_order"] + 1:
        raise ValueError(f"{interface_id}/{name}: missing required derivative traces")

    lower = [_exact_fraction(v, f"{interface_id}/{name}/lower[{i}]")
             for i, v in enumerate(lower_raw)]
    upper = [_exact_fraction(v, f"{interface_id}/{name}/upper[{i}]")
             for i, v in enumerate(upper_raw)]
    mismatches = []
    for order in range(policy["join_order"] + 1):
        expected = _expected_sign(kind, order) * lower[order]
        difference = upper[order] - expected
        if difference:
            mismatches.append({
                "derivative_order": order,
                "expected_upper": _fraction_text(expected),
                "actual_upper": _fraction_text(upper[order]),
                "difference": _fraction_text(difference),
            })

    value_jump = upper[0] - lower[0]
    normal_derivative_jump = None
    if len(lower) >= 2:
        normal_derivative_jump = upper[1] - _expected_sign(kind, 1) * lower[1]

    if policy["derivative_order_used"] >= 2:
        hessian_surface_term = (
            "not_assessed" if normal_derivative_jump is None
            else ("present" if normal_derivative_jump else "absent")
        )
    else:
        hessian_surface_term = "not_used_by_current_formula"

    return {
        "formal_join_order": policy["join_order"],
        "derivative_order_used": policy["derivative_order_used"],
        "formula": policy["formula"],
        "global_regularity": policy["global_regularity"],
        "global_regularity_checked": False,
        "lipschitz_hypothesis_required": policy["lipschitz_hypothesis_required"],
        "lipschitz_hypothesis_checked": False,
        "schema_join_satisfied": not mismatches,
        "mismatches": mismatches,
        "function_value_jump": _fraction_text(value_jump),
        "first_derivative_surface_term": "present" if value_jump else "absent",
        "normal_derivative_jump": (
            None if normal_derivative_jump is None
            else _fraction_text(normal_derivative_jump)
        ),
        "hessian_surface_term": hessian_surface_term,
    }


def audit_document(document):
    if not isinstance(document, dict) or set(document) != {"schema", "interfaces"}:
        raise ValueError("document must contain exactly schema and interfaces")
    if document["schema"] != SCHEMA:
        raise ValueError("unknown interface trace schema")
    interfaces = document["interfaces"]
    if not isinstance(interfaces, list) or not 1 <= len(interfaces) <= MAX_INTERFACES:
        raise ValueError("interface count outside 1..512")

    seen = set()
    reports = []
    for interface in interfaces:
        if not isinstance(interface, dict) or set(interface) != {"id", "kind", "multipliers"}:
            raise ValueError("each interface must contain exactly id, kind and multipliers")
        interface_id, kind = interface["id"], interface["kind"]
        if not isinstance(interface_id, str) or not interface_id or len(interface_id) > 128:
            raise ValueError("invalid interface id")
        if interface_id in seen:
            raise ValueError("duplicate interface id")
        seen.add(interface_id)
        if kind not in ("mirrored_plane", "mesh"):
            raise ValueError(f"{interface_id}: kind must be mirrored_plane or mesh")
        multipliers = interface["multipliers"]
        if not isinstance(multipliers, dict) or set(multipliers) != set(POLICY):
            raise ValueError(f"{interface_id}: all four known multipliers are required")
        rows = {
            name: _audit_multiplier(name, multipliers[name], kind, interface_id)
            for name in POLICY
        }
        reports.append({
            "id": interface_id,
            "kind": kind,
            "trace_joins_passed": all(row["schema_join_satisfied"] for row in rows.values()),
            "multipliers": rows,
        })

    canonical = json.dumps(document, sort_keys=True, separators=(",", ":")).encode()
    return {
        "schema": "navier_stokes.interface_join_audit_report.v1",
        "input_sha256": hashlib.sha256(canonical).hexdigest(),
        "trace_joins_passed": all(row["trace_joins_passed"] for row in reports),
        "full_certificate_verified": False,
        "scope": "exact rational interface traces only",
        "remaining_checks": [
            "reconstruct traces from the actual certificate spline coefficients",
            "verify global ContDiff R 2 for strain/vorticity weights",
            "verify LipschitzWith bounds for epsilon/mu weights",
            "compare the pinned paper hypotheses with the Lean instance",
            "reproduce the external interval-arithmetic certificate",
        ],
        "interfaces": reports,
    }


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_float(value):
    raise ValueError(f"non-rational JSON number is forbidden: {value}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="-",
                        help="JSON trace file; default reads stdin")
    args = parser.parse_args(argv)
    try:
        if args.input == "-":
            raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
        else:
            raw = Path(args.input).read_bytes()
        if len(raw) > MAX_INPUT_BYTES:
            raise ValueError("input exceeds one-megabyte bound")
        document = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_reject_duplicate_keys,
            parse_float=_reject_float,
            parse_constant=_reject_float,
        )
        report = audit_document(document)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({
            "schema": "navier_stokes.interface_join_audit_report.v1",
            "trace_joins_passed": False,
            "full_certificate_verified": False,
            "error": str(exc),
        }, sort_keys=True, indent=2))
        return 2
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0 if report["trace_joins_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
