#!/usr/bin/env python3
"""Complete six-mode D19 model: two exact derivative routes, eight typed pairs.

The fields are complex, homogeneous and singular at the origin. They are
algebraic test fields, not Navier-Stokes solutions or real finite-energy data.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path

import check_d19_finite_inventory as coverage
import check_dss_d19_vector_type_pressure_couplings as spherical

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
I = (F(0), F(1))
ROOT = Path(__file__).resolve().parents[1]


def cadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def mono(x, z, value=ONE):
    return {(x, z): value} if value != ZERO else {}


def padd(*terms):
    out = {}
    for term in terms:
        for degree, value in term.items():
            out[degree] = cadd(out.get(degree, ZERO), value)
    return {key: value for key, value in out.items() if value != ZERO}


def pscale(poly, scalar):
    c = scalar if isinstance(scalar, tuple) else (F(scalar), F(0))
    return {key: value for key, old in poly.items()
            if (value := cmul(old, c)) != ZERO}


def pmul(a, b):
    out = {}
    for (xa, za), ca in a.items():
        for (xb, zb), cb in b.items():
            degree = xa + xb, za + zb
            out[degree] = cadd(out.get(degree, ZERO), cmul(ca, cb))
    return {key: value for key, value in out.items() if value != ZERO}


X, Z, UNIT = mono(1, 0), mono(0, 1), mono(0, 0)
POSITION = [X, {}, Z]  # y=0 only after differentiating.


def cross(a, b):
    return [
        padd(pmul(a[1], b[2]), pscale(pmul(a[2], b[1]), -1)),
        padd(pmul(a[2], b[0]), pscale(pmul(a[0], b[2]), -1)),
        padd(pmul(a[0], b[1]), pscale(pmul(a[1], b[0]), -1)),
    ]


def harmonic_jet(ell):
    """H19=(x+iy)^19; H20=z H19; H21=(x²+y²-40z²) H19.

    Return H, its full 3D gradient and Hessian, restricted afterwards to y=0.
    In particular the yy derivative of the quadratic factor is retained.
    """
    base = mono(19, 0)
    db = [mono(18, 0, (F(19), F(0))),
          mono(18, 0, (F(0), F(19))), {}]
    ddb = [[{} for _ in range(3)] for _ in range(3)]
    ddb[0][0] = mono(17, 0, (F(342), F(0)))
    ddb[0][1] = ddb[1][0] = mono(17, 0, (F(0), F(342)))
    ddb[1][1] = mono(17, 0, (F(-342), F(0)))
    factor, df = UNIT, [{}, {}, {}]
    ddf = [[{} for _ in range(3)] for _ in range(3)]
    if ell == 20:
        factor, df = Z, [{}, {}, UNIT]
    elif ell == 21:
        factor = padd(mono(2, 0), mono(0, 2, (F(-40), F(0))))
        df = [pscale(X, 2), {}, pscale(Z, -80)]
        for k, c in enumerate((2, 2, -80)):
            ddf[k][k] = pscale(UNIT, c)
    elif ell != 19:
        raise ValueError("only the explicit degree-19/20/21 model is supported")
    h = pmul(factor, base)
    dh = [padd(pmul(df[i], base), pmul(factor, db[i])) for i in range(3)]
    ddh = [[padd(pmul(ddf[i][j], base), pmul(df[i], db[j]),
                  pmul(df[j], db[i]), pmul(factor, ddb[i][j]))
            for j in range(3)] for i in range(3)]
    if padd(*(ddh[i][i] for i in range(3))):
        raise ValueError("solid harmonic has nonzero Laplacian")
    return h, dh, ddh


def restrict_unit_sphere(poly):
    out = {}
    for (xp, zp), coefficient in poly.items():
        h, odd = divmod(xp, 2)
        for j in range(h + 1):
            out = padd(out, mono(odd, zp + 2 * j,
                                cmul(coefficient, (F((-1)**j * comb(h, j)), F(0)))))
    return out


def cartesian_gradient(kind, ell, radial):
    h, dh, ddh = harmonic_jet(ell)
    lam = 1 + 2 * radial
    result = [[{} for _ in range(3)] for _ in range(3)]
    if kind == "P":
        c = F(2 - lam, ell * (ell + 1))
        d = 1 - c * ell
        for i in range(3):
            for j in range(3):
                result[i][j] = padd(
                    pscale(padd(pscale(pmul(POSITION[i], dh[j]), 1-lam-ell),
                                ddh[i][j]), c),
                    pscale(padd(pscale(pmul(pmul(POSITION[i], h), POSITION[j]),
                                      -lam-ell-1),
                                pmul(dh[i], POSITION[j]), h if i == j else {}), d))
    elif kind == "T":
        tangential = cross(POSITION, dh)
        for i in range(3):
            ei = [UNIT if j == i else {} for j in range(3)]
            delta = cross(ei, dh)
            delta_hessian = cross(POSITION, ddh[i])
            for j in range(3):
                result[i][j] = padd(
                    pscale(pmul(POSITION[i], tangential[j]), -lam-ell),
                    delta[j], delta_hessian[j])
    else:
        raise ValueError("unknown vector family")
    if restrict_unit_sphere(padd(*(result[i][i] for i in range(3)))):
        raise ValueError("Cartesian gradient violates divergence-free identity")
    return result


def cross_source(a, b):
    # One unordered pair includes both ordered cross terms exactly once.
    return pscale(padd(*(pmul(a[i][j], b[j][i])
                         for i in range(3) for j in range(3))), 2)


def beta_by_binomial(k, h):
    """Exact integral of z^(2k)*(1-z²)^h on [-1,1], without beta recurrence."""
    return sum((F(2 * (-1)**j * comb(h, j), 2 * (k + j) + 1)
                for j in range(h + 1)), F(0))


def cartesian_projection(source):
    total = ZERO
    for (xp, zp), coefficient in source.items():
        xp, zp = xp + 38, zp + 1  # Pair with z*(x+iy)^38 at y=0.
        if xp % 2:
            raise ValueError("unexpected odd sine power in target pairing")
        if zp % 2:
            continue
        moment = beta_by_binomial(zp // 2, xp // 2)
        total = cadd(total, cmul(coefficient, (moment, F(0))))
    norm = beta_by_binomial(1, 38)
    return total[0] / norm, total[1] / norm


MODES = [
    ("P19", "P", 9, 19, 1), ("T19", "T", 9, 19, 1),
    ("P20", "P", 10, 20, -1), ("T20", "T", 10, 20, -1),
    ("P21", "P", 10, 21, -1), ("T21", "T", 10, 21, -1),
]


def derive_couplings():
    legendre = spherical.legendre_polynomials(39)
    cart = {name: cartesian_gradient(kind, ell, r)
            for name, kind, r, ell, n in MODES}
    polar = {name: spherical.build_gradient(kind, ell, 19, r, legendre)
             for name, kind, r, ell, n in MODES}
    norm = spherical.beta_even_moment(1, 38)
    if norm != beta_by_binomial(1, 38):
        raise ValueError("independent normalization routes disagree")
    result = {}
    for a in MODES[:2]:
        for b in MODES[2:]:
            name_a, name_b = a[0], b[0]
            source = cross_source(cart[name_a], cart[name_b])
            calculated = cartesian_projection(source)
            if calculated != ZERO and restrict_unit_sphere(
                    padd(source, pscale(mono(38, 1, calculated), -1))):
                raise ValueError("nonzero model source is not the stated target harmonic")
            original = spherical.project_first_resonance(
                spherical.cross_pressure_source(polar[name_a], polar[name_b]))[2]
            expected = original[0] / norm, original[1] / norm
            if calculated != expected:
                raise ValueError("Cartesian/spherical coupling disagreement")
            result[(name_a, name_b)] = calculated
    return result


def pack_module():
    path = ROOT / "moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py"
    spec = importlib.util.spec_from_file_location("complete_typed_model_d19_pack", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def text_complex(value):
    return {"real": str(value[0]), "imag": str(value[1])}


def build_inputs(couplings, amplitudes):
    pack = pack_module()
    inventory = {
        "schema_version": coverage.INVENTORY_SCHEMA, "target": dict(coverage.TARGET),
        "basis_convention": "unnormalized-solid-harmonic-PT-fixed-phase-v1",
        "modes": [{"mode_id": name, "family": kind, "radial_order": radial,
                   "ell": ell, "m": 19, "n": n,
                   "amplitude": text_complex((amplitudes[name], F(0)))}
                  for name, kind, radial, ell, n in MODES],
    }
    modes = {m["mode_id"]: m for m in inventory["modes"]}
    certificate = pack.example_certificate()
    certificate["pair_contributions"] = []
    links = []
    for (left, right), coupling in couplings.items():
        a, b = modes[left], modes[right]
        pair_id = left + "." + right
        certificate["pair_contributions"].append({
            "pair_id": pair_id, "a": a["radial_order"], "b": b["radial_order"],
            "mode_a": {k: a[k] for k in ("ell", "m", "n")},
            "mode_b": {k: b[k] for k in ("ell", "m", "n")},
            "amplitude_a": a["amplitude"], "amplitude_b": b["amplitude"],
            "coupling": text_complex(coupling)})
        links.append({"pair_id": pair_id, "mode_a_id": left, "mode_b_id": right})
    # These hashes bind model artifacts only, never external certificate data.
    certificate["evidence"]["profile_coefficients_sha256"] = coverage.canonical_sha256(inventory)
    certificate["evidence"]["angular_couplings_sha256"] = coverage.canonical_sha256(
        [{"pair": list(pair), "coupling": text_complex(c)}
         for pair, c in sorted(couplings.items())])
    certificate["evidence"]["tail_bound_sha256"] = coverage.canonical_sha256(
        {"scope": "exactly-the-six-mode-model", "outside-model-bound-proved": False})
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": coverage.canonical_sha256(inventory),
               "certificate_sha256": coverage.canonical_sha256(certificate),
               "pairs": links}
    return inventory, certificate, binding


def run_model():
    couplings = derive_couplings()
    unit = {m[0]: F(1) for m in MODES}
    cancelling = dict(unit, P20=F(12608400, 6403), P21=F(29337, 25631))
    results = {}
    pack = pack_module()
    for name, amplitudes in (("unit_amplitudes", unit), ("exact_cancellation", cancelling)):
        inventory, certificate, binding = build_inputs(couplings, amplitudes)
        cover = coverage.verify_inventory_binding(inventory, certificate, binding)
        aggregate = pack.verify_certificate(certificate)
        if not cover["finite_pair_coverage_verified"] or cover["expected_pair_count"] != 8:
            raise ValueError("the complete eight-pair model did not pass coverage")
        if aggregate["status"] != "example-only-computed" or aggregate["blowup_claim"]:
            raise ValueError("model evidence scope unexpectedly changed")
        results[name] = {
            "amplitudes": {key: str(value) for key, value in amplitudes.items()},
            "sum": aggregate["source_sum_exact"],
            "modulus_squared": aggregate["source_modulus_squared_exact"],
            "finite_pair_coverage_verified": True,
            "pair_count": cover["expected_pair_count"],
            "inventory_sha256": binding["inventory_sha256"],
            "certificate_sha256": binding["certificate_sha256"],
        }
    if results["unit_amplitudes"]["sum"] != {"real": "-12601997/210", "imag": "-607784/231"}:
        raise ValueError("unit-amplitude exact sum changed")
    if results["exact_cancellation"]["sum"] != {"real": "0", "imag": "0"}:
        raise ValueError("all-nonzero-amplitude cancellation failed")
    source = Path(spherical.__file__)
    return {
        "model": "six-complex-fixed-phase-homogeneous-PT-modes",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "couplings": [{"mode_a": a, "mode_b": b, **text_complex(c)}
                      for (a, b), c in couplings.items()],
        "derivative_routes_agree": True,
        "cases": results,
        "actual_profile_coefficients_used": False,
        "real_finite_energy_initial_data": False,
        "blowup_claim": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run_model()
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
