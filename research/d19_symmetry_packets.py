#!/usr/bin/env python3
"""Check real D19 symmetry packets and their finite Floquet pressure sum.

The spatial half-turn preserves n and flips m. Reality flips both m and n.
All conclusions concern the declared finite exterior model, not a PDE profile.
"""
from __future__ import annotations

import argparse
import json
import sys

import check_d19_finite_inventory as coverage
import d19_floquet_coupling as floquet


TASK = "NS-PNP-D19-SYMMETRY-PACKETS-20261207"


def identity(mode):
    return tuple(mode[k] for k in ("family", "radial_order", "ell", "m", "n"))


def half_turn_sign(ell, m):
    return -1 if (ell + m) % 2 else 1


def conjugate(z):
    return (z[0], -z[1])


def scale(z, factor):
    return (factor * z[0], factor * z[1])


def verify_inventory_symmetries(inventory):
    """Check explicit finite closure under H and complex conjugation.

    Zero-amplitude entries also require their partner entries: this is an
    explicit inventory-closure contract, not a minimal-support completion.
    """
    if not isinstance(inventory, dict) or inventory.get("basis_convention") != floquet.BASIS:
        raise ValueError("unsupported declared basis convention")
    by_id = coverage.parse_inventory(inventory)
    if len(by_id) > floquet.MAX_MODES:
        raise ValueError("symmetry replay mode resource limit exceeded")
    for mode in by_id.values():
        if (mode["family"] not in ("poloidal", "toroidal")
                or not 0 <= mode["radial_order"] <= 19
                or not 1 <= mode["ell"] <= floquet.MAX_ELL
                or abs(mode["n"]) > floquet.MAX_FREQUENCY_INDEX):
            raise ValueError("unsupported finite mode family or indices")
    by_identity = {identity(mode): mode for mode in by_id.values()}
    checks = []
    for mode in by_id.values():
        family, a, ell, m, n = identity(mode)
        amplitude = coverage.gaussian(mode["amplitude"], "amplitude")
        relations = [
            ("half_turn", (family, a, ell, -m, n),
             scale(amplitude, half_turn_sign(ell, m))),
            ("reality", (family, a, ell, -m, -n), conjugate(amplitude)),
        ]
        for relation, partner_key, expected in relations:
            partner = by_identity.get(partner_key)
            actual = (coverage.gaussian(partner["amplitude"], "partner.amplitude")
                      if partner is not None else None)
            checks.append({"mode_id": mode["mode_id"], "relation": relation,
                           "partner_identity": list(partner_key),
                           "partner_mode_id": None if partner is None else partner["mode_id"],
                           "expected_amplitude": floquet.gaussian_text(expected),
                           "actual_amplitude": None if actual is None else floquet.gaussian_text(actual),
                           "matches": actual == expected})
    half_turn = all(c["matches"] for c in checks if c["relation"] == "half_turn")
    reality = all(c["matches"] for c in checks if c["relation"] == "reality")
    return {
        "schema_version": "ns.d19.finite-symmetry-result.v1",
        "inventory_sha256": coverage.canonical_sha256(inventory),
        "finite_C19_and_screw_indices_verified": True,
        "finite_half_turn_invariance_verified": half_turn,
        "finite_reality_verified": reality,
        "finite_declared_mode_symmetries_verified": half_turn and reality,
        "checks": checks,
        "profile_symmetries_verified": False,
        "blowup_claim": False,
    }


def verify_symmetry_packet(inventory, certificate, binding, kappa_text):
    """Compose finite symmetry closure with independent coupling replay."""
    # Validate frequency even if the symmetry gate fails before arithmetic.
    floquet.rational_kappa(kappa_text)
    symmetry = verify_inventory_symmetries(inventory)
    arithmetic = None
    positive = negative = None
    line_verified = False
    verified = False
    if symmetry["finite_declared_mode_symmetries_verified"]:
        arithmetic = floquet.verify_floquet_couplings(
            inventory, certificate, binding, kappa_text)
        positive = arithmetic["derived_finite_sum"]
        if positive is not None:
            z = coverage.gaussian(positive, "derived_finite_sum")
            negative = floquet.gaussian_text(conjugate(z))
            # The target has h_(39,38)=-1. Together with reality this forces
            # the +38 coefficient to be purely imaginary.
            line_verified = z[0] == 0
        verified = arithmetic["finite_model_replay_verified"] and line_verified
        status = ("real-D19-finite-model-replayed" if verified else
                  "target-symmetry-line-mismatch" if arithmetic["finite_model_replay_verified"] else
                  arithmetic["status"])
    else:
        status = "finite-symmetry-mismatch"
    return {
        "schema_version": "ns.d19.symmetry-packet-result.v1",
        "task": TASK,
        "status": status,
        "scope": "declared finite exterior Floquet field",
        "kappa_exact": kappa_text,
        "finite_symmetry_coupling_replay_verified": verified,
        "symmetry": symmetry,
        "arithmetic": arithmetic,
        "target_half_turn_line_verified": line_verified,
        "positive_target_coefficient": positive,
        "negative_target_coefficient_inferred_from_reality": negative,
        "profile_basis_and_period_verified": False,
        "profile_coefficients_verified": False,
        "profile_inventory_completeness_verified": False,
        "tail_error_bound_verified": False,
        "blowup_claim": False,
    }


def _packet(prefix, radial_order, ell, family, amplitude):
    h = half_turn_sign(ell, 19)
    entries = [(19, 1, amplitude), (-19, 1, scale(amplitude, h)),
               (-19, -1, conjugate(amplitude)), (19, -1, scale(conjugate(amplitude), h))]
    return [{"mode_id": prefix + str(i), "family": family,
             "radial_order": radial_order, "ell": ell, "m": m, "n": n,
             "amplitude": floquet.gaussian_text(z)}
            for i, (m, n, z) in enumerate(entries)]


def example_inputs(family_a="poloidal", family_b="poloidal", ell_b=20,
                   amplitude_a=None, amplitude_b=None, kappa_text="1"):
    """Synthetic complete real packets; no actual profile data are exported."""
    one = floquet.algebra.ONE
    amplitude_a = one if amplitude_a is None else amplitude_a
    amplitude_b = one if amplitude_b is None else amplitude_b
    kappa = floquet.rational_kappa(kappa_text)
    modes = (_packet("a", 9, 19, family_a, amplitude_a)
             + _packet("b", 10, ell_b, family_b, amplitude_b))
    inventory = {"schema_version": coverage.INVENTORY_SCHEMA,
                 "target": dict(coverage.TARGET), "basis_convention": floquet.BASIS,
                 "modes": modes}
    by_id = coverage.parse_inventory(inventory)
    certificate = floquet._aggregate_verifier().example_certificate()
    certificate["pair_contributions"] = []
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": "", "certificate_sha256": "", "pairs": []}
    for left_id, right_id in sorted(coverage.expected_pairs(by_id)):
        left, right = by_id[left_id], by_id[right_id]
        pair_id = left_id + ":" + right_id
        certificate["pair_contributions"].append({
            "pair_id": pair_id, "a": left["radial_order"], "b": right["radial_order"],
            "mode_a": {k: left[k] for k in ("ell", "m", "n")},
            "mode_b": {k: right[k] for k in ("ell", "m", "n")},
            "coupling": floquet.gaussian_text(floquet.coupling(left, right, kappa)),
            "amplitude_a": left["amplitude"], "amplitude_b": right["amplitude"],
        })
        binding["pairs"].append({"pair_id": pair_id, "mode_a_id": left_id,
                                 "mode_b_id": right_id})
    binding["inventory_sha256"] = coverage.canonical_sha256(inventory)
    binding["certificate_sha256"] = coverage.canonical_sha256(certificate)
    return inventory, certificate, binding


def examples():
    kappa = "1"
    pp = example_inputs(kappa_text=kappa)
    # A=conjugate(C_PP(1)), B=1 gives C*A real, hence exact cancellation.
    coefficient = floquet.coupling(pp[0]["modes"][0], pp[0]["modes"][7],
                                   floquet.rational_kappa(kappa))
    cases = {
        "PP_real_seeds_Floquet_gain": pp,
        "TT_real_seeds_cancellation": example_inputs("toroidal", "toroidal"),
        "PT_real_seeds": example_inputs("poloidal", "toroidal", 21),
        "PP_nonzero_phase_cancellation": example_inputs(amplitude_a=conjugate(coefficient)),
    }
    return {name: verify_symmetry_packet(*inputs, kappa)
            for name, inputs in cases.items()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", nargs="?")
    parser.add_argument("certificate", nargs="?")
    parser.add_argument("binding", nargs="?")
    parser.add_argument("--kappa")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)
    if args.demo:
        if any((args.inventory, args.certificate, args.binding, args.kappa)):
            parser.error("--demo does not accept input files or --kappa")
        print(json.dumps(examples(), sort_keys=True, indent=2))
        return 0
    if not all((args.inventory, args.certificate, args.binding, args.kappa)):
        parser.error("provide inventory, certificate, binding and --kappa, or --demo")
    try:
        result = verify_symmetry_packet(
            coverage.read_json(args.inventory), coverage.read_json(args.certificate),
            coverage.read_json(args.binding), args.kappa)
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0 if result["finite_symmetry_coupling_replay_verified"] else 1
    except (OSError, UnicodeError, ValueError, ArithmeticError, RecursionError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
