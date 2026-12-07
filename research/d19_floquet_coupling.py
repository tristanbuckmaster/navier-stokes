#!/usr/bin/env python3
"""Replay D19 pressure couplings for explicitly normalized log-Fourier modes.

The radial Fourier derivative is retained: lambda = 1 + 2*a - i*kappa*n.
This certifies finite model arithmetic in the declared basis and at an exact
rational kappa. It does not identify the basis, period, or coefficients of an
actual DSS profile, nor validate an omitted-mode bound or prove blow-up.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import sys

import check_d19_finite_inventory as coverage
import check_dss_d19_vector_type_pressure_couplings as algebra


BASIS = "d19.legendre-constant-or-leading.floquet.v1"
MAX_MODES = 64
MAX_PAIRS = 128
MAX_ELL = 64
MAX_FREQUENCY_INDEX = 64


def rational_kappa(value):
    """Require positive canonical rational text; floats are never accepted."""
    if (not isinstance(value, str) or len(value) > 256
            or not coverage.RATIONAL.fullmatch(value)):
        raise ValueError("kappa must be bounded canonical rational text")
    result = Fraction(value)
    if str(result) != value or result <= 0:
        raise ValueError("kappa must be positive and canonical")
    return result


def gaussian_text(value):
    return {"real": str(value[0]), "imag": str(value[1])}


def _gradient(lam, m, ur, ut, up):
    """Spherical orthonormal gradient, with complex radial homogeneity."""
    neg_lam = algebra.g_scale(lam, -1)
    im = algebra.g_scale(algebra.IMAG, m)
    return [
        [algebra.e_scale(ur, neg_lam),
         algebra.e_add(algebra.e_dtheta(ur), algebra.e_scale(ut, -1)),
         algebra.e_add(algebra.e_div_s(algebra.e_scale(ur, im)),
                       algebra.e_scale(up, -1))],
        [algebra.e_scale(ut, neg_lam),
         algebra.e_add(algebra.e_dtheta(ut), ur),
         algebra.e_add(algebra.e_div_s(algebra.e_scale(ut, im)),
                       algebra.e_scale(algebra.e_c_over_s(up), -1))],
        [algebra.e_scale(up, neg_lam), algebra.e_dtheta(up),
         algebra.e_add(algebra.e_add(
             algebra.e_div_s(algebra.e_scale(up, im)), ur),
             algebra.e_c_over_s(ut))],
    ]


def mode_gradient(family, radial_order, ell, m, n, kappa):
    """Build one exact gradient; caller-independent bounds protect this API."""
    if family not in ("poloidal", "toroidal"):
        raise ValueError("family must be poloidal or toroidal")
    if (any(type(v) is not int for v in (radial_order, ell, m, n))
            or not 0 <= radial_order <= 19
            or not 1 <= ell <= MAX_ELL or abs(m) > ell
            or abs(n) > MAX_FREQUENCY_INDEX):
        raise ValueError("unsupported mode indices or resource bound")
    if type(kappa) is not Fraction or kappa < 0:
        raise ValueError("internal kappa must be a nonnegative Fraction")
    # Keep cached algebra private: caller mutation must not alter a later
    # certificate replay in the same interpreter.
    cached = _mode_gradient(family, radial_order, ell, m, n, kappa)
    return [[{q: dict(poly) for q, poly in entry.items()} for entry in row]
            for row in cached]


@lru_cache(maxsize=MAX_MODES)
def _mode_gradient(family, radial_order, ell, m, n, kappa):
    # Zero is allowed here only to recover the earlier nonoscillatory model;
    # public certificate replay requires strictly positive kappa.
    lam = (Fraction(1 + 2 * radial_order), -kappa * n)
    harmonic = algebra.associated_harmonic(
        ell, abs(m), algebra.legendre_polynomials(ell))
    if family == "poloidal":
        tangential = algebra.g_scale(
            algebra.g_add(algebra.g(2), algebra.g_scale(lam, -1)),
            Fraction(1, ell * (ell + 1)))
        ur = harmonic
        ut = algebra.e_scale(algebra.e_dtheta(harmonic), tangential)
        up = algebra.e_scale(algebra.e_div_s(algebra.e_scale(
            harmonic, algebra.g_scale(algebra.IMAG, m))), tangential)
    else:
        ur = {}
        ut = algebra.e_scale(algebra.e_div_s(algebra.e_scale(
            harmonic, algebra.g_scale(algebra.IMAG, m))), -1)
        up = algebra.e_dtheta(harmonic)
    result = _gradient(lam, m, ur, ut, up)
    if algebra.matrix_trace(result):
        raise ArithmeticError("constructed mode is not divergence-free")
    return result


def coupling(left, right, kappa):
    """Normalized, symmetrized coefficient for the (19,39,38,0) channel."""
    for key, expected in (("radial_order", 19), ("m", 38), ("n", 0)):
        if left[key] + right[key] != expected:
            raise ValueError("pair does not belong to the target channel")
    gradients = [mode_gradient(mode["family"], mode["radial_order"],
                               mode["ell"], mode["m"], mode["n"], kappa)
                 for mode in (left, right)]
    # Radial order 19 is odd, so the inventory cannot have a diagonal pair.
    # Each unordered pair contributes both orientations to tr((grad u)^2).
    source = algebra.cross_pressure_source(*gradients)
    q, poly = algebra.e_canonical_max_sin(source)
    if (q + 38) % 2 or q + 38 < 0:
        raise ArithmeticError("unexpected nonintegrable angular expression")
    projection = algebra.ZERO
    for power, coefficient in poly.items():
        if (power + 1) % 2 == 0:
            projection = algebra.g_add(projection, algebra.g_scale(
                coefficient, algebra.beta_even_moment(
                    (power + 1) // 2, (q + 38) // 2)))
    return algebra.g_scale(projection,
                           1 / algebra.beta_even_moment(1, 38))


def _aggregate_verifier():
    path = (Path(__file__).resolve().parents[1] / "moana-kernel" / "packs"
            / "navier_stokes" / "d19_order19_resonance" / "verify.py")
    spec = importlib.util.spec_from_file_location("d19_aggregate_replay", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify_floquet_couplings(inventory, certificate, binding, kappa_text):
    kappa = rational_kappa(kappa_text)
    if not isinstance(inventory, dict) or inventory.get("basis_convention") != BASIS:
        raise ValueError("unsupported declared basis convention")
    if (not isinstance(inventory.get("modes"), list)
            or len(inventory["modes"]) > MAX_MODES):
        raise ValueError("coupling replay mode resource limit exceeded")
    if (not isinstance(certificate, dict)
            or not isinstance(certificate.get("pair_contributions"), list)
            or len(certificate["pair_contributions"]) > MAX_PAIRS):
        raise ValueError("coupling replay pair resource limit exceeded")
    coverage_result = coverage.verify_inventory_binding(
        inventory, certificate, binding)
    aggregate = _aggregate_verifier().verify_certificate(certificate)
    modes = coverage.parse_inventory(inventory)
    # Validate even modes with no selected partner, so an unsupported basis
    # mode cannot hide behind a vacuous pair set.
    for mode in modes.values():
        mode_gradient(mode["family"], mode["radial_order"], mode["ell"],
                      mode["m"], mode["n"], kappa)
    rows = {row["pair_id"]: row for row in certificate["pair_contributions"]}
    comparisons = []
    total = algebra.ZERO
    # Missing/extra pairs have no claim to be a complete finite projection.
    # Do not run the expensive replay on a nonmatching coverage statement.
    if coverage_result["finite_pair_coverage_verified"]:
        for link in binding["pairs"]:
            left, right = (modes[link[key]]
                           for key in ("mode_a_id", "mode_b_id"))
            derived = coupling(left, right, kappa)
            row = rows[link["pair_id"]]
            supplied = coverage.gaussian(row["coupling"], "row.coupling")
            amplitudes = [coverage.gaussian(mode["amplitude"], "amplitude")
                          for mode in (left, right)]
            total = algebra.g_add(total, algebra.g_mul(
                derived, algebra.g_mul(*amplitudes)))
            comparisons.append({"pair_id": link["pair_id"],
                                "mode_ids": sorted((left["mode_id"], right["mode_id"])),
                                "derived_coupling": gaussian_text(derived),
                                "supplied_coupling": gaussian_text(supplied),
                                "matches": derived == supplied})
    complete = coverage_result["finite_pair_coverage_verified"]
    matched = complete and all(row["matches"] for row in comparisons)
    sum_matches = (complete and
                   gaussian_text(total) == aggregate["source_sum_exact"])
    verified = matched and sum_matches
    return {
        "schema_version": "ns.d19.floquet-coupling-result.v1",
        "status": ("finite-couplings-replayed" if verified else
                   "aggregate-mismatch" if matched else
                   "coupling-mismatch" if complete else "finite-coverage-mismatch"),
        "basis_convention": BASIS,
        "kappa_exact": str(kappa),
        "source_convention": "minus_laplacian_pressure_equals_gradient_trace",
        "target": dict(coverage.TARGET),
        "inventory_sha256": coverage.canonical_sha256(inventory),
        "certificate_sha256": coverage.canonical_sha256(certificate),
        "binding_sha256": coverage.canonical_sha256(binding),
        "finite_pair_coverage_verified": complete,
        "declared_basis_couplings_match": matched,
        "finite_model_replay_verified": verified,
        "pair_comparisons": comparisons,
        "derived_finite_sum": gaussian_text(total) if complete else None,
        "supplied_aggregate_sum": aggregate["source_sum_exact"],
        "aggregate_arithmetic_replayed": True,
        "finite_sum_matches_aggregate": sum_matches,
        "missing_pairs": coverage_result["missing_pairs"],
        "unexpected_pairs": coverage_result["unexpected_pairs"],
        "profile_basis_and_period_verified": False,
        "profile_coefficients_verified": False,
        "full_D19_half_turn_and_reality_verified": False,
        "profile_inventory_completeness_verified": False,
        "tail_error_bound_verified": False,
        "blowup_claim": False,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    parser.add_argument("certificate")
    parser.add_argument("binding")
    parser.add_argument("--kappa", required=True,
                        help="positive canonical rational value of 4*pi/S")
    args = parser.parse_args(argv)
    try:
        result = verify_floquet_couplings(
            coverage.read_json(args.inventory), coverage.read_json(args.certificate),
            coverage.read_json(args.binding), args.kappa)
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0 if result["finite_model_replay_verified"] else 1
    except (OSError, UnicodeError, ValueError, ArithmeticError, RecursionError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
