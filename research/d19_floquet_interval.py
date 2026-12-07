#!/usr/bin/env python3
"""Exact frequency-interval certificates for a fixed finite D19 Floquet model.

The source coefficient is a Gaussian-rational polynomial of degree at most
four in kappa. Derive it from the declared modes, sum before enclosure, and
bound it on a positive rational interval using exact Bernstein coefficients.
No profile period, amplitudes, omitted-mode bound or PDE theorem is verified.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from math import comb
import sys

import check_d19_finite_inventory as coverage
import d19_floquet_coupling as replay


REQUEST_SCHEMA = "ns.d19.floquet-frequency-interval.v1"
RESULT_SCHEMA = "ns.d19.floquet-frequency-interval-result.v1"
DEGREE = 4
MAX_SUBDIVISIONS = 256
ZERO = (Q(0), Q(0))


def _q(value, field, *, positive=False):
    if (not isinstance(value, str) or len(value) > 256
            or not coverage.RATIONAL.fullmatch(value)):
        raise ValueError(field + " must be bounded canonical rational text")
    result = Q(value)
    if str(result) != value or result < 0 or (positive and result == 0):
        raise ValueError(field + " must be canonical and " +
                         ("positive" if positive else "nonnegative"))
    return result


def parse_request(request):
    keys = {"schema_version", "kappa_lower", "kappa_upper", "kappa_anchor",
            "subdivisions", "uniform_tail_error_bound", "uniform_tail_evidence_sha256"}
    coverage.exact_keys(request, keys, "interval request")
    if request["schema_version"] != REQUEST_SCHEMA:
        raise ValueError("unsupported interval request schema")
    lower, upper, anchor = (_q(request[k], k, positive=True)
                            for k in ("kappa_lower", "kappa_upper", "kappa_anchor"))
    if not lower <= anchor <= upper:
        raise ValueError("require lower <= anchor <= upper")
    count = request["subdivisions"]
    if type(count) is not int or not 1 <= count <= MAX_SUBDIVISIONS:
        raise ValueError("subdivisions outside supported range")
    if lower == upper and count != 1:
        raise ValueError("a point interval requires one subdivision")
    tail = _q(request["uniform_tail_error_bound"], "uniform_tail_error_bound")
    digest = request["uniform_tail_evidence_sha256"]
    if not isinstance(digest, str) or not coverage.HASH.fullmatch(digest):
        raise ValueError("uniform_tail_evidence_sha256 must be a SHA-256 digest")
    return lower, upper, anchor, count, tail


def _mul_linear(coefficients, root):
    out = [Q(0)] * (len(coefficients) + 1)
    for i, value in enumerate(coefficients):
        out[i] -= root * value
        out[i + 1] += value
    return out


def interpolate_integer_samples(values):
    """Interpolate <=5 exact Gaussian-rational values at nodes 0,...,d.

    This routine alone does not prove the degree bound of an unknown function.
    Its caller uses the algebraic gradient-degree theorem in the research note.
    """
    if not isinstance(values, (list, tuple)) or not 1 <= len(values) <= DEGREE + 1:
        raise ValueError("one through five exact samples required")
    if any(not isinstance(z, tuple) or len(z) != 2 or
           any(type(component) is not Q for component in z) for z in values):
        raise ValueError("samples must be Gaussian-rational tuples")
    result = [ZERO] * (DEGREE + 1)
    for node, value in enumerate(values):
        basis, denominator = [Q(1)], Q(1)
        for other in range(len(values)):
            if other != node:
                basis = _mul_linear(basis, Q(other))
                denominator *= node - other
        for power, coefficient in enumerate(basis):
            result[power] = replay.algebra.g_add(
                result[power], replay.algebra.g_scale(value, coefficient / denominator))
    return tuple(result)


def polynomial_value(coefficients, x):
    result = ZERO
    for coefficient in reversed(coefficients):
        result = replay.algebra.g_add(replay.algebra.g_scale(result, x), coefficient)
    return result


def coupling_polynomial(left, right):
    # P has components linear in kappa, and one spatial derivative raises
    # that degree by at most one; T has constant components and degree <=1
    # gradients. Pair contraction and fixed angular projection add degrees.
    degrees = {"poloidal": 2, "toroidal": 1}
    if left.get("family") not in degrees or right.get("family") not in degrees:
        raise ValueError("unsupported mode family")
    degree = degrees[left["family"]] + degrees[right["family"]]
    samples = [replay.coupling(left, right, Q(node)) for node in range(degree + 1)]
    return interpolate_integer_samples(samples)


def bernstein_coefficients(coefficients, lower, upper):
    """Power basis in kappa -> degree-four Bernstein basis on [lower,upper]."""
    if (not isinstance(coefficients, (tuple, list))
            or not 1 <= len(coefficients) <= DEGREE + 1
            or any(type(x) is not Q for x in coefficients)
            or type(lower) is not Q or type(upper) is not Q or upper < lower):
        raise ValueError("bounded-degree rational polynomial and interval required")
    width = upper - lower
    # q_j is the power coefficient after kappa=lower+width*t.
    transformed = [sum((coefficients[k] * comb(k, j) * lower ** (k - j)
                        * width ** j for k in range(j, len(coefficients))), Q(0))
                   for j in range(DEGREE + 1)]
    return tuple(sum((transformed[j] * Q(comb(i, j), comb(DEGREE, j))
                      for j in range(i + 1)), Q(0)) for i in range(DEGREE + 1))


def _distance_from_zero(lower, upper):
    return lower if lower > 0 else -upper if upper < 0 else Q(0)


def enclose_polynomial(coefficients, lower, upper, count, tail):
    if (not isinstance(coefficients, (tuple, list))
            or len(coefficients) != DEGREE + 1
            or any(not isinstance(z, tuple) or len(z) != 2 or
                   any(type(x) is not Q for x in z) for z in coefficients)
            or type(lower) is not Q or type(upper) is not Q
            or not 0 < lower <= upper or type(tail) is not Q or tail < 0
            or type(count) is not int or not 1 <= count <= MAX_SUBDIVISIONS
            or (lower == upper and count != 1)):
        raise ValueError("invalid exact polynomial enclosure arguments")
    width = (upper - lower) / count
    cells = []
    minimum_distance_squared = None
    for i in range(count):
        left, right = lower + i * width, lower + (i + 1) * width
        coordinates, distances = {}, []
        for axis, name in enumerate(("real", "imag")):
            bernstein = bernstein_coefficients([z[axis] for z in coefficients], left, right)
            low, high = min(bernstein), max(bernstein)
            coordinates[name] = {"lower": str(low), "upper": str(high),
                                 "bernstein_coefficients": [str(v) for v in bernstein]}
            distances.append(_distance_from_zero(low, high))
        distance_squared = sum((d * d for d in distances), Q(0))
        minimum_distance_squared = (distance_squared if minimum_distance_squared is None
                                    else min(minimum_distance_squared, distance_squared))
        cells.append({"kappa_lower": str(left), "kappa_upper": str(right),
                      "enclosure": coordinates,
                      "distance_squared_lower": str(distance_squared),
                      "uniform_tail_margin_squared_lower": str(distance_squared - tail * tail)})
    return {
        "cells": cells,
        "minimum_distance_squared_lower": str(minimum_distance_squared),
        "uniform_tail_margin_squared_lower": str(minimum_distance_squared - tail * tail),
        "finite_polynomial_excludes_zero": minimum_distance_squared > 0,
        "uniform_tail_margin_positive": minimum_distance_squared > tail * tail,
    }


def verify_frequency_interval(inventory, certificate, binding, request):
    lower, upper, anchor, count, tail = parse_request(request)
    point = replay.verify_floquet_couplings(
        inventory, certificate, binding, str(anchor))
    result = {
        "schema_version": RESULT_SCHEMA,
        "status": "anchor-replay-mismatch",
        "basis_convention": replay.BASIS,
        "target": dict(coverage.TARGET),
        "inventory_sha256": coverage.canonical_sha256(inventory),
        "certificate_sha256": coverage.canonical_sha256(certificate),
        "binding_sha256": coverage.canonical_sha256(binding),
        "interval_request_sha256": coverage.canonical_sha256(request),
        "frequency_interval": {"lower": str(lower), "upper": str(upper)},
        "kappa_anchor": str(anchor),
        "subdivisions": count,
        "uniform_tail_error_bound": str(tail),
        "uniform_tail_evidence_sha256": request["uniform_tail_evidence_sha256"],
        "example_only": certificate["example_only"],
        "anchor_finite_model_replay_verified": point["finite_model_replay_verified"],
        "anchor_replay_status": point["status"],
        "fixed_amplitudes_over_frequency_interval": True,
        "finite_pair_coverage_verified": point["finite_pair_coverage_verified"],
        "polynomial_range_enclosure_verified": False,
        "finite_polynomial_identically_zero": False,
        "finite_model_nonzero_for_entire_interval": False,
        "conditional_nonzero_from_supplied_uniform_tail": False,
        "profile_basis_and_period_verified": False,
        "profile_coefficients_verified": False,
        "profile_inventory_completeness_verified": False,
        "full_D19_half_turn_and_reality_verified": False,
        "uniform_tail_error_bound_verified": False,
        "blowup_claim": False,
        "P_equals_NP_assumed": False,
    }
    if not point["finite_model_replay_verified"]:
        return result
    modes = coverage.parse_inventory(inventory)
    coefficients = [ZERO] * (DEGREE + 1)
    pair_polynomials = []
    for link in sorted(binding["pairs"], key=lambda item: item["pair_id"]):
        left, right = (modes[link[key]] for key in ("mode_a_id", "mode_b_id"))
        polynomial = coupling_polynomial(left, right)
        amplitude = replay.algebra.g_mul(
            coverage.gaussian(left["amplitude"], "amplitude"),
            coverage.gaussian(right["amplitude"], "amplitude"))
        for k, value in enumerate(polynomial):
            coefficients[k] = replay.algebra.g_add(
                coefficients[k], replay.algebra.g_mul(value, amplitude))
        pair_polynomials.append({"pair_id": link["pair_id"],
                                 "mode_ids": sorted((left["mode_id"], right["mode_id"])),
                                 "coupling_power_coefficients": [replay.gaussian_text(z)
                                                                 for z in polynomial]})
    if replay.gaussian_text(polynomial_value(coefficients, anchor)) != point["derived_finite_sum"]:
        raise ArithmeticError("derived polynomial disagrees with independent anchor replay")
    enclosure = enclose_polynomial(tuple(coefficients), lower, upper, count, tail)
    result.update({
        "status": "finite-frequency-interval-replayed",
        "degree_bound": DEGREE,
        "power_coefficients": [replay.gaussian_text(z) for z in coefficients],
        "pair_polynomials": pair_polynomials,
        "polynomial_range_enclosure_verified": True,
        "finite_polynomial_identically_zero": all(z == ZERO for z in coefficients),
        "finite_model_nonzero_for_entire_interval": enclosure["finite_polynomial_excludes_zero"],
        "conditional_nonzero_from_supplied_uniform_tail": (
            not certificate["example_only"] and certificate["complete_mode_set"]
            and enclosure["uniform_tail_margin_positive"]),
        "range_certificate": enclosure,
    })
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    parser.add_argument("certificate")
    parser.add_argument("binding")
    parser.add_argument("interval_request")
    args = parser.parse_args(argv)
    try:
        result = verify_frequency_interval(*(
            coverage.read_json(path) for path in (
                args.inventory, args.certificate, args.binding, args.interval_request)))
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0 if result["polynomial_range_enclosure_verified"] else 1
    except (OSError, UnicodeError, ValueError, ArithmeticError, RecursionError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
