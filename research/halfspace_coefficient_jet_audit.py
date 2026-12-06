#!/usr/bin/env python3
"""Exact-rational coefficient-jet audit for mirrored half-space splines.

The input describes upper/lower eta-polynomial coefficients in one common
global sigma coordinate. This is a cross-plane precheck, never a certificate
verification or dispatch token.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys

SCHEMA = "navier_stokes.halfspace_coefficient_jets.v1"
REPORT_SCHEMA = "navier_stokes.halfspace_coefficient_jet_report.v1"
BASIS = "global_sigma_monomial_ascending"
MAX_INPUT_BYTES = 1_048_576
MAX_CELLS = 4096
MAX_POLY_DEGREE = 64
REQUIRED_COEFFICIENTS = {0, 1, 2}


def _fraction(value, where):
    if type(value) is int:
        return Fraction(value)
    if not isinstance(value, str) or len(value) > 128:
        raise ValueError(f"{where}: expected integer or exact rational string")
    match = re.fullmatch(r"([+-]?\d+)(?:/([+-]?\d+))?", value)
    if not match:
        raise ValueError(f"{where}: floats and non-rational strings are forbidden")
    numerator = int(match.group(1))
    denominator = int(match.group(2) or "1")
    if denominator == 0:
        raise ValueError(f"{where}: zero denominator")
    return Fraction(numerator, denominator)


def _trim(poly):
    values = list(poly)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values or [Fraction(0)])


def _parse_poly(raw, where):
    if not isinstance(raw, list) or not 1 <= len(raw) <= MAX_POLY_DEGREE + 1:
        raise ValueError(f"{where}: polynomial must be a coefficient array of length 1..65")
    return _trim([_fraction(value, f"{where}[{i}]") for i, value in enumerate(raw)])


def _poly_add(left, right, right_sign=1):
    size = max(len(left), len(right))
    values = []
    for i in range(size):
        a = left[i] if i < len(left) else Fraction(0)
        b = right[i] if i < len(right) else Fraction(0)
        values.append(a + right_sign * b)
    return _trim(values)


def _poly_scale(poly, factor):
    return _trim([factor * value for value in poly])


def _poly_zero(poly):
    return all(value == 0 for value in poly)


def _poly_json(poly):
    return [str(value) for value in poly]


def _parse_domain(raw):
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError("sigma_domain must be [lower, upper]")
    lo, hi = (_fraction(raw[0], "sigma_domain[0]"),
              _fraction(raw[1], "sigma_domain[1]"))
    if not lo < hi:
        raise ValueError("sigma_domain must have positive length")
    return lo, hi


def _parse_side(raw, domain, side_name):
    if not isinstance(raw, dict) or set(raw) != {"cells"}:
        raise ValueError(f"{side_name}: expected exactly a cells array")
    cells_raw = raw["cells"]
    if not isinstance(cells_raw, list) or not 1 <= len(cells_raw) <= MAX_CELLS:
        raise ValueError(f"{side_name}: cell count outside 1..{MAX_CELLS}")

    cells = []
    expected_lo = domain[0]
    for index, item in enumerate(cells_raw):
        where = f"{side_name}.cells[{index}]"
        if not isinstance(item, dict) or set(item) != {"lo", "hi", "eta_coefficients"}:
            raise ValueError(f"{where}: expected lo, hi, eta_coefficients")
        lo = _fraction(item["lo"], f"{where}.lo")
        hi = _fraction(item["hi"], f"{where}.hi")
        if not lo < hi:
            raise ValueError(f"{where}: cell must have positive length")
        if lo != expected_lo:
            raise ValueError(f"{where}: gap, overlap, or unsorted cell boundary")
        raw_coefficients = item["eta_coefficients"]
        if not isinstance(raw_coefficients, dict):
            raise ValueError(f"{where}: eta_coefficients must be an object")
        parsed = {}
        for key, values in raw_coefficients.items():
            if not isinstance(key, str) or not re.fullmatch(r"0|[1-9][0-9]*", key):
                raise ValueError(f"{where}: invalid eta power key {key!r}")
            power = int(key)
            if power > MAX_POLY_DEGREE:
                raise ValueError(f"{where}: eta power exceeds {MAX_POLY_DEGREE}")
            parsed[power] = _parse_poly(values, f"{where}.eta_coefficients[{key}]")
        if not REQUIRED_COEFFICIENTS.issubset(parsed):
            raise ValueError(f"{where}: coefficients for eta powers 0, 1 and 2 are required")
        cells.append({"lo": lo, "hi": hi, "coefficients": parsed})
        expected_lo = hi

    if expected_lo != domain[1]:
        raise ValueError(f"{side_name}: cells do not cover the complete sigma_domain")
    return cells


def _zero_poly():
    return (Fraction(0),)


def _coefficient(cell, power):
    return cell["coefficients"].get(power, _zero_poly())


def _surface_classification(j0, j1, j2):
    if not _poly_zero(j0):
        return {
            "first_derivative_delta": "present",
            "second_normal_delta_prime": "present",
            "second_normal_delta": "not_simplified_when_value_jumps",
            "second_normal_delta_prime_coefficient": _poly_json(j0),
            "second_normal_delta_coefficient": None,
            "second_normal_delta_coefficient_note":
                "requires the full physical sigma jet because J0 is nonzero",
            "second_normal_trace_difference_numerator": None,
        }
    if not _poly_zero(j1):
        return {
            "first_derivative_delta": "absent",
            "second_normal_delta_prime": "absent",
            "second_normal_delta": "present",
            "second_normal_delta_prime_coefficient": ["0"],
            "second_normal_delta_coefficient": {
                "numerator_polynomial": _poly_json(j1),
                "denominator": "rho",
            },
            "second_normal_delta_coefficient_note": "J1(sigma)/rho",
            "second_normal_trace_difference_numerator": None,
        }
    return {
        "first_derivative_delta": "absent",
        "second_normal_delta_prime": "absent",
        "second_normal_delta": "absent",
        "second_normal_delta_prime_coefficient": ["0"],
        "second_normal_delta_coefficient": ["0"],
        "second_normal_delta_coefficient_note": "no Hessian surface measure",
        "second_normal_trace_difference_numerator": {
            "polynomial": _poly_json(_poly_scale(j2, 2)),
            "denominator": "rho^2",
        },
    }


def audit_document(document):
    required_keys = {
        "schema", "basis", "sigma_definition_sha256", "sigma_domain",
        "required_join_order", "upper", "lower",
    }
    if not isinstance(document, dict) or set(document) != required_keys:
        raise ValueError("document must contain exactly the seven documented fields")
    if document["schema"] != SCHEMA:
        raise ValueError("unknown coefficient-jet schema")
    if document["basis"] != BASIS:
        raise ValueError(f"basis must be {BASIS}")
    digest = document["sigma_definition_sha256"]
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError("sigma_definition_sha256 must be 64 lowercase hexadecimal characters")
    order = document["required_join_order"]
    if type(order) is not int or order not in (0, 1, 2):
        raise ValueError("required_join_order must be integer 0, 1 or 2")

    domain = _parse_domain(document["sigma_domain"])
    upper = _parse_side(document["upper"], domain, "upper")
    lower = _parse_side(document["lower"], domain, "lower")

    breakpoints = {domain[0], domain[1]}
    for cell in upper + lower:
        breakpoints.add(cell["lo"])
        breakpoints.add(cell["hi"])
    points = sorted(breakpoints)

    refined = []
    upper_index = 0
    lower_index = 0
    for lo, hi in zip(points, points[1:]):
        while upper_index + 1 < len(upper) and upper[upper_index]["hi"] <= lo:
            upper_index += 1
        while lower_index + 1 < len(lower) and lower[lower_index]["hi"] <= lo:
            lower_index += 1
        upper_cell = upper[upper_index]
        lower_cell = lower[lower_index]
        if not (upper_cell["lo"] <= lo and hi <= upper_cell["hi"]):
            raise ValueError("internal common-refinement error on upper partition")
        if not (lower_cell["lo"] <= lo and hi <= lower_cell["hi"]):
            raise ValueError("internal common-refinement error on lower partition")

        j0 = _poly_add(_coefficient(upper_cell, 0), _coefficient(lower_cell, 0), -1)
        j1 = _poly_add(_coefficient(upper_cell, 1), _coefficient(lower_cell, 1), +1)
        j2 = _poly_add(_coefficient(upper_cell, 2), _coefficient(lower_cell, 2), -1)
        defects = (j0, j1, j2)
        names = ("C0", "C1", "C2")
        statuses = {
            name: ("PASS" if _poly_zero(defect) else "FAIL")
            for name, defect in zip(names, defects)
        }
        required_status = {
            name: ("required_pass" if _poly_zero(defect) else "required_fail")
                  if index <= order else "not_required"
            for index, (name, defect) in enumerate(zip(names, defects))
        }
        required_passed = all(_poly_zero(defects[i]) for i in range(order + 1))
        refined.append({
            "sigma_interval": [str(lo), str(hi)],
            "upper_cell_index": upper_index,
            "lower_cell_index": lower_index,
            "defects": {
                "J0_c0_upper_minus_lower": _poly_json(j0),
                "J1_c1_upper_plus_lower": _poly_json(j1),
                "J2_c2_upper_minus_lower": _poly_json(j2),
            },
            "jet_status": statuses,
            "required_status": required_status,
            "required_join_passed": required_passed,
            "distributional_hessian": _surface_classification(j0, j1, j2),
        })

    canonical = json.dumps(document, sort_keys=True, separators=(",", ":")).encode()
    return {
        "schema": REPORT_SCHEMA,
        "input_sha256": hashlib.sha256(canonical).hexdigest(),
        "basis": BASIS,
        "sigma_definition_sha256": digest,
        "physical_sigma_map_verified": False,
        "within_side_spline_joins_checked": False,
        "interval_coefficient_enclosures_supported": False,
        "axis_rho_zero_checked": False,
        "common_refinement_cell_count": len(refined),
        "all_required_joins_passed": all(
            item["required_join_passed"] for item in refined
        ),
        "full_certificate_verified": False,
        "scope": "exact rational cross-plane coefficient jets only",
        "remaining_checks": [
            "verify the physical sigma map and its common use on both half-spaces",
            "verify internal sigma-cell spline joins on each side",
            "verify the coefficient basis and source fields against the paper and certificate",
            "verify interval coefficient enclosures with outward-rounded arithmetic",
            "verify all Appendix B predicates and replay the external certificate",
        ],
        "refined_intervals": refined,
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
                        help="JSON coefficient file; default reads stdin")
    args = parser.parse_args(argv)
    try:
        raw = (sys.stdin.buffer.read(MAX_INPUT_BYTES + 1) if args.input == "-"
               else Path(args.input).read_bytes())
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
            "schema": REPORT_SCHEMA,
            "all_required_joins_passed": False,
            "full_certificate_verified": False,
            "error": str(exc),
        }, sort_keys=True, indent=2))
        return 2
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0 if report["all_required_joins_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
