#!/usr/bin/env python3
"""Exact positive-parameter cancellation in two real D19 Floquet models.

The six symmetry packets have 24 signed modes and 16 unordered pairs for
the (a,l,m,n)=(19,39,38,0) pressure source. Only this n=0 projection is
cancelled. These singular exterior fields are not Navier--Stokes profiles.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json

import check_d19_finite_inventory as coverage
import d19_floquet_coupling as floquet
import d19_symmetry_packets as packets


TASK = "NS-PNP-D19-POSITIVE-FLOQUET-CANCELLATION-20261207"
FAMILIES = ("real_seeds", "degree20_imaginary_seeds")
CATALOG = {
    "P19": ("poloidal", 9, 19), "T19": ("toroidal", 9, 19),
    "P20": ("poloidal", 10, 20), "T20": ("toroidal", 10, 20),
    "P21": ("poloidal", 10, 21), "T21": ("toroidal", 10, 21),
}


def positive_parameters(kappa_text, family):
    """Return the six strictly positive rational parameters of a family."""
    k = floquet.rational_kappa(kappa_text)
    if family not in FAMILIES:
        raise ValueError("unknown positive-parameter phase convention")
    values = {name: Q(1) for name in CATALOG}
    values["P21"] = Q(29337, 25631)
    if family == "real_seeds":
        values["T21"] = 1 + Q(267, 728980) * k
    else:
        values["P20"] = Q(12608400) / (6403 + 1561 * k * k)
    return values


def seed_coefficients(parameters, family):
    """Use real seeds, or imaginary degree-20 seeds with positive magnitudes."""
    if family not in FAMILIES or set(parameters) != set(CATALOG):
        raise ValueError("phase convention or six-parameter catalog mismatch")
    if any(type(v) is not Q or v <= 0 for v in parameters.values()):
        raise ValueError("all six parameters must be positive exact Fractions")
    return {name: ((Q(0), value) if family == "degree20_imaginary_seeds"
                  and name in ("P20", "T20") else (value, Q(0)))
            for name, value in parameters.items()}


def closed_coupling_table(kappa):
    """Polynomial identities proved by the bounded-degree coordinate replay."""
    if type(kappa) is not Q or kappa < 0:
        raise ValueError("table argument must be an exact nonnegative Fraction")
    zero = (Q(0), Q(0))
    table = {(a, b): zero for a in ("P19", "T19")
             for b in ("P20", "T20", "P21", "T21")}
    table["P19", "P20"] = ((6403 + 1561 * kappa * kappa) / 210,
                            -Q(267, 35) * kappa)
    table["T19", "T20"] = (Q(-60040), Q(0))
    table["P19", "T21"] = (5740 * kappa, Q(-20828))
    table["T19", "P21"] = (Q(1218356, 231) * kappa, Q(4203484, 231))
    return table


def packet_source_formula(seeds, kappa):
    """Sum all four possibly nonzero typed packet channels exactly."""
    table = closed_coupling_table(kappa)
    imaginary = Q(0)
    for a, b, sign in (("P19", "P20", -1), ("T19", "T20", -1),
                       ("P19", "T21", 1), ("T19", "P21", 1)):
        z = floquet.algebra.g_mul(seeds[a], packets.conjugate(seeds[b]))
        imaginary += 2 * sign * floquet.algebra.g_mul(table[a, b], z)[1]
    return (Q(0), imaginary)


def build_inputs(kappa_text, seeds):
    """Build synthetic artifacts; the separate verifier rederives couplings."""
    kappa = floquet.rational_kappa(kappa_text)
    if set(seeds) != set(CATALOG):
        raise ValueError("exactly the six declared packet seeds are required")
    for value in seeds.values():
        if (not isinstance(value, tuple) or len(value) != 2
                or any(type(component) is not Q for component in value)):
            raise ValueError("seed coefficients must be pairs of exact Fractions")
    modes = []
    for name, (family, radial, ell) in CATALOG.items():
        modes.extend(packets._packet(name, radial, ell, family, seeds[name]))
    inventory = {"schema_version": coverage.INVENTORY_SCHEMA,
                 "target": dict(coverage.TARGET), "basis_convention": floquet.BASIS,
                 "modes": modes}
    by_id = coverage.parse_inventory(inventory)
    certificate = floquet._aggregate_verifier().example_certificate()
    certificate["pair_contributions"] = []
    links = []
    # Zero coupling rows remain required: the inventory determines coverage.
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
        links.append({"pair_id": pair_id, "mode_a_id": left_id,
                      "mode_b_id": right_id})
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": coverage.canonical_sha256(inventory),
               "certificate_sha256": coverage.canonical_sha256(certificate),
               "pairs": links}
    return inventory, certificate, binding


def run_family(kappa_text, family):
    parameters = positive_parameters(kappa_text, family)
    seeds = seed_coefficients(parameters, family)
    inventory, certificate, binding = build_inputs(kappa_text, seeds)
    replay = packets.verify_symmetry_packet(inventory, certificate, binding, kappa_text)
    formula = packet_source_formula(seeds, floquet.rational_kappa(kappa_text))
    zero = floquet.gaussian_text(floquet.algebra.ZERO)
    actual = replay["positive_target_coefficient"]
    verified = (replay["finite_symmetry_coupling_replay_verified"]
                and actual == floquet.gaussian_text(formula) == zero)
    return {
        "schema_version": "ns.d19.positive-floquet-cancellation.v1",
        "task": TASK, "family": family, "kappa_exact": kappa_text,
        "scope": "synthetic 24-mode exterior Floquet field; n=0 projection only",
        "example_only": True,
        "positive_parameters": {key: str(value) for key, value in parameters.items()},
        "seed_coefficients": {key: floquet.gaussian_text(value)
                              for key, value in seeds.items()},
        "mode_count": len(inventory["modes"]),
        "unordered_target_pair_count": len(binding["pairs"]),
        "zero_coupling_pair_count": sum(row["coupling"] == zero
                                        for row in certificate["pair_contributions"]),
        "finite_symmetry_coupling_replay_verified": replay[
            "finite_symmetry_coupling_replay_verified"],
        "finite_n0_cancellation_verified": verified,
        "positive_target_coefficient": actual,
        "closed_packet_formula": floquet.gaussian_text(formula),
        "inventory_sha256": binding["inventory_sha256"],
        "certificate_sha256": binding["certificate_sha256"],
        "binding_sha256": coverage.canonical_sha256(binding),
        "all_phase_target_cancellation_claim": False,
        "actual_profile_verified": False,
        "profile_period_verified": False,
        "omitted_profile_modes_bounded": False,
        "finite_energy_initial_data_constructed": False,
        "navier_stokes_solution_constructed": False,
        "blowup_claim": False,
        "P_equals_NP_assumed": False,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kappa", default="1", help="positive canonical rational 4*pi/S")
    parser.add_argument("--family", choices=(*FAMILIES, "both"), default="both")
    args = parser.parse_args(argv)
    families = FAMILIES if args.family == "both" else (args.family,)
    try:
        results = [run_family(args.kappa, family) for family in families]
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    print(json.dumps(results, sort_keys=True, indent=2))
    return 0 if all(r["finite_n0_cancellation_verified"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
