#!/usr/bin/env python3
"""A real D19/screw-symmetric finite model with exact target cancellation.

The independent phase is held fixed in spatial derivatives. The fields are
homogeneous and singular at the origin, not an actual Navier-Stokes profile.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path

import check_d19_complete_typed_model as model
import check_d19_finite_inventory as coverage

ZERO, ONE, I = model.ZERO, model.ONE, model.I
BASE_MODES = tuple((name, family, radial, ell)
                   for name, family, radial, ell, _ in model.MODES)


def conjugate(value):
    return value[0], -value[1]


def add3(*polynomials):
    result = {}
    for poly in polynomials:
        for degree, value in poly.items():
            result[degree] = model.cadd(result.get(degree, ZERO), value)
    return {key: value for key, value in result.items() if value != ZERO}


def scale3(poly, value):
    scalar = value if isinstance(value, tuple) else (F(value), F(0))
    return {key: new for key, old in poly.items()
            if (new := model.cmul(old, scalar)) != ZERO}


def multiply3(a, b):
    result = {}
    for da, ca in a.items():
        for db, cb in b.items():
            degree = tuple(x + y for x, y in zip(da, db))
            result = add3(result, {degree: model.cmul(ca, cb)})
    return result


def derivative3(poly, axis):
    result = {}
    for degree, value in poly.items():
        power = degree[axis]
        if power:
            reduced = list(degree)
            reduced[axis] -= 1
            result[tuple(reduced)] = model.cmul(value, (F(power), F(0)))
    return result


COORDINATES = [{tuple(int(i == j) for i in range(3)): ONE} for j in range(3)]


def harmonic3(ell):
    w19 = {}
    ipower = ONE
    for ypower in range(20):
        w19[(19 - ypower, ypower, 0)] = model.cmul(
            (F(comb(19, ypower)), F(0)), ipower)
        ipower = model.cmul(ipower, I)
    if ell == 19:
        return w19
    if ell == 20:
        return multiply3(COORDINATES[2], w19)
    if ell == 21:
        factor = {(2, 0, 0): ONE, (0, 2, 0): ONE,
                  (0, 0, 2): (F(-40), F(0))}
        return multiply3(factor, w19)
    raise ValueError("unsupported solid harmonic")


def field3(family, ell, radial):
    """Polynomial vector at r=1; rotation preserves the omitted radial factors."""
    harmonic = harmonic3(ell)
    gradient = [derivative3(harmonic, j) for j in range(3)]
    if family == "P":
        lam = 1 + 2 * radial
        c = F(2 - lam, ell * (ell + 1))
        d = 1 - c * ell
        return [add3(scale3(gradient[j], c),
                     scale3(multiply3(harmonic, COORDINATES[j]), d))
                for j in range(3)]
    if family == "T":
        return [
            add3(multiply3(COORDINATES[1], gradient[2]),
                 scale3(multiply3(COORDINATES[2], gradient[1]), -1)),
            add3(multiply3(COORDINATES[2], gradient[0]),
                 scale3(multiply3(COORDINATES[0], gradient[2]), -1)),
            add3(multiply3(COORDINATES[0], gradient[1]),
                 scale3(multiply3(COORDINATES[1], gradient[0]), -1)),
        ]
    raise ValueError("unknown vector family")


def verify_basis_symmetry():
    """Full 3D polynomial checks of half-turn and azimuthal generator identities."""
    checked = 0
    for name, family, radial, ell in BASE_MODES:
        field = field3(family, ell, radial)
        spin = [scale3(field[1], -1), field[0], {}]
        parity = (-1) ** (ell + 19)
        for axis, poly in enumerate(field):
            reflected = {d: model.cmul(v, (F((-1) ** (d[1] + d[2])), F(0)))
                         for d, v in poly.items()}
            rhs = scale3({d: conjugate(v) for d, v in poly.items()},
                         parity * (1 if axis == 0 else -1))
            if reflected != rhs:
                raise ValueError(name + ": half-turn covariance failed")
            orbital = add3(
                multiply3(COORDINATES[0], derivative3(poly, 1)),
                scale3(multiply3(COORDINATES[1], derivative3(poly, 0)), -1))
            if add3(orbital, scale3(spin[axis], -1),
                    scale3(poly, (F(0), F(-19)))):
                raise ValueError(name + ": azimuthal generator identity failed")
        checked += 1
    return checked


def exact_amplitudes(amplitudes):
    names = {mode[0] for mode in BASE_MODES}
    if not isinstance(amplitudes, dict) or set(amplitudes) != names:
        raise ValueError("exactly the six named mode amplitudes are required")
    if any(type(value) not in (int, F) for value in amplitudes.values()):
        raise ValueError("amplitudes must be exact rational values")
    return {name: F(value) for name, value in amplitudes.items()}


def mode_inventory(amplitudes):
    amplitudes = exact_amplitudes(amplitudes)
    modes = []
    for name, family, radial, ell in BASE_MODES:
        phase = I if ell == 20 else ONE
        for sign in (1, -1):
            coefficient = model.cmul(phase, (amplitudes[name] / 2, F(0)))
            if sign == -1:
                coefficient = conjugate(coefficient)
            for frequency in (1, -1):
                mode_id = name + (".mp" if sign == 1 else ".mm")
                mode_id += ".np" if frequency == 1 else ".nm"
                modes.append({
                    "mode_id": mode_id, "family": family, "radial_order": radial,
                    "ell": ell, "m": 19 * sign, "n": frequency,
                    "amplitude": model.text_complex(coefficient)})
    return {"schema_version": coverage.INVENTORY_SCHEMA,
            "target": dict(coverage.TARGET),
            "basis_convention": "real-solid-harmonic-PT-independent-phase-v1",
            "modes": modes}


def verify_mode_symmetry(inventory):
    by_id = coverage.parse_inventory(inventory)
    by_label = {(row["family"], row["radial_order"], row["ell"], row["m"], row["n"]):
                coverage.gaussian(row["amplitude"], "amplitude")
                for row in by_id.values()}
    expected = {(family, radial, ell, 19 * sign, n)
                for _, family, radial, ell in BASE_MODES
                for sign in (1, -1) for n in (1, -1)}
    if set(by_label) != expected or inventory["basis_convention"] != (
            "real-solid-harmonic-PT-independent-phase-v1"):
        raise ValueError("the real model requires exactly the stated 24 typed modes")
    for (family, radial, ell, m, n), value in by_label.items():
        if by_label.get((family, radial, ell, -m, -n)) != conjugate(value):
            raise ValueError("Fourier reality pairing failed")
        parity = (-1) ** (ell + 19)
        if by_label.get((family, radial, ell, -m, n)) != model.cmul(
                value, (F(parity), F(0))):
            raise ValueError("half-turn coefficient pairing failed")
        if m % 19 or (m // 19 + n) % 2:
            raise ValueError("D19/screw selection failed")
    return True


def build_inputs(couplings, amplitudes):
    inventory = mode_inventory(amplitudes)
    verify_mode_symmetry(inventory)
    by_id = coverage.parse_inventory(inventory)
    certificate = model.pack_module().example_certificate()
    certificate["pair_contributions"] = []
    links = []
    for left, right in sorted(coverage.expected_pairs(by_id)):
        a, b = by_id[left], by_id[right]
        if a["radial_order"] > b["radial_order"]:
            left, right, a, b = right, left, b, a
        names = (a["family"] + str(a["ell"]), b["family"] + str(b["ell"]))
        pair_id = left + "." + right
        certificate["pair_contributions"].append({
            "pair_id": pair_id, "a": a["radial_order"], "b": b["radial_order"],
            "mode_a": {key: a[key] for key in ("ell", "m", "n")},
            "mode_b": {key: b[key] for key in ("ell", "m", "n")},
            "amplitude_a": a["amplitude"], "amplitude_b": b["amplitude"],
            "coupling": model.text_complex(couplings[names])})
        links.append({"pair_id": pair_id, "mode_a_id": left, "mode_b_id": right})
    certificate["evidence"]["profile_coefficients_sha256"] = coverage.canonical_sha256(inventory)
    certificate["evidence"]["angular_couplings_sha256"] = coverage.canonical_sha256(
        [{"pair": list(pair), "coupling": model.text_complex(value)}
         for pair, value in sorted(couplings.items())])
    certificate["evidence"]["tail_bound_sha256"] = coverage.canonical_sha256({
        "scope": "exactly-the-real-24-mode-model", "outside-model-bound-proved": False})
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": coverage.canonical_sha256(inventory),
               "certificate_sha256": coverage.canonical_sha256(certificate),
               "pairs": links}
    return inventory, certificate, binding


def direct_phase_projection(amplitudes):
    """Assemble gradients first, then differentiate-source/project, without pair table."""
    inventory = mode_inventory(amplitudes)
    gradients = {name: model.cartesian_gradient(family, ell, radial)
                 for name, family, radial, ell in BASE_MODES}
    totals = {(radial, n): [[{} for _ in range(3)] for _ in range(3)]
              for radial in (9, 10) for n in (1, -1)}
    for row in inventory["modes"]:
        if row["m"] != 19:
            continue
        amplitude = coverage.gaussian(row["amplitude"], "amplitude")
        gradient = gradients[row["family"] + str(row["ell"])]
        total = totals[(row["radial_order"], row["n"])]
        for i in range(3):
            for j in range(3):
                total[i][j] = model.padd(total[i][j],
                                        model.pscale(gradient[i][j], amplitude))
    sources = {n: {} for n in (-2, 0, 2)}
    for n in (1, -1):
        for k in (1, -1):
            sources[n + k] = model.padd(
                sources[n + k], model.cross_source(totals[(9, n)], totals[(10, k)]))
    return {n: model.cartesian_projection(source) for n, source in sources.items()}


def run_model():
    basis_count = verify_basis_symmetry()
    couplings = model.derive_couplings()
    unit = {name: F(1) for name, _, _, _ in BASE_MODES}
    cancellation = dict(unit, P20=F(663600, 337), P21=F(29337, 25631))
    results = {}
    for case, amplitudes in (("unit_amplitudes", unit),
                             ("exact_cancellation", cancellation)):
        inventory, certificate, binding = build_inputs(couplings, amplitudes)
        cover = coverage.verify_inventory_binding(inventory, certificate, binding)
        receipt = model.pack_module().verify_certificate(certificate)
        direct = direct_phase_projection(amplitudes)
        summed = coverage.gaussian(receipt["source_sum_exact"], "source sum")
        if not cover["finite_pair_coverage_verified"] or cover["expected_pair_count"] != 16:
            raise ValueError("real finite model must cover all 16 target pairs")
        if direct[0] != summed or direct[-2] != direct[2] or model.cadd(
                direct[2], direct[2]) != direct[0]:
            raise ValueError("direct gradient and complete-pair phase coefficients disagree")
        if receipt["status"] != "example-only-computed" or receipt["blowup_claim"]:
            raise ValueError("synthetic evidence scope changed")
        if summed[0] != 0:
            raise ValueError("half-turn symmetry requires a purely imaginary target coefficient")
        results[case] = {
            "amplitudes": {name: str(value) for name, value in amplitudes.items()},
            "mean_positive_m_complex_coefficient": receipt["source_sum_exact"],
            "mean_real_sine_coefficient": str(-2 * summed[1]),
            "positive_m_phase_coefficients": {
                str(n): model.text_complex(value) for n, value in direct.items()},
            "mode_count": len(inventory["modes"]), "pair_count": cover["expected_pair_count"],
            "finite_pair_coverage_verified": True,
            "inventory_sha256": binding["inventory_sha256"],
            "certificate_sha256": binding["certificate_sha256"],
        }
    if results["unit_amplitudes"]["mean_positive_m_complex_coefficient"] != {
            "real": "0", "imag": "-6890467/220"}:
        raise ValueError("unit-amplitude real model sum changed")
    if any(value != {"real": "0", "imag": "0"} for value in
           results["exact_cancellation"]["positive_m_phase_coefficients"].values()):
        raise ValueError("all-phase target cancellation failed")
    return {
        "model": "real-D19-screw-symmetric-independent-phase-homogeneous-PT",
        "dependency_sha256": hashlib.sha256(Path(model.__file__).read_bytes()).hexdigest(),
        "basis_symmetry_checks": basis_count,
        "real_valued_fields_verified": True,
        "D19_and_screw_symmetry_verified": True,
        "phase_is_independent_of_radius": True,
        "direct_gradient_and_pair_sum_agree": True,
        "cases": results,
        "actual_profile_coefficients_used": False,
        "finite_energy_initial_data": False,
        "navier_stokes_solution_verified": False,
        "blowup_claim": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    text = json.dumps(run_model(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()

