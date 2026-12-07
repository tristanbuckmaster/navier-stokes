#!/usr/bin/env python3
"""Finite D19 packets: signed Fourier bookkeeping and Cartesian checks."""
from fractions import Fraction as Q
import unittest

import check_d19_finite_inventory as coverage
import d19_floquet_coupling as floquet
import d19_symmetry_packets as packets
import test_d19_floquet_coupling as cart


def conjugate_cartesian_polynomial(poly):
    return {(v, w, z): (coefficient[0], -coefficient[1])
            for (w, v, z), coefficient in poly.items()}


def signed_cartesian_gradient(mode, kappa):
    if mode["m"] == 19:
        return cart.cartesian_gradient(mode["family"], mode["ell"],
                                       mode["radial_order"], mode["n"], kappa)
    if mode["m"] == -19:
        positive = cart.cartesian_gradient(mode["family"], mode["ell"],
                                           mode["radial_order"], -mode["n"], kappa)
        return [[conjugate_cartesian_polynomial(entry) for entry in row]
                for row in positive]
    raise ValueError("independent signed reference supports |m|=19")


def half_turn_cartesian_gradient(gradient):
    signs = (1, -1, -1)
    return [[{(v, w, z): cart.cs(coefficient, (-1) ** z * signs[i] * signs[j])
              for (w, v, z), coefficient in gradient[i][j].items()}
             for j in range(3)] for i in range(3)]


def signed_fourier_source(inventory, kappa, target_m):
    modes = inventory["modes"]
    gradients = [signed_cartesian_gradient(mode, kappa) for mode in modes]
    source = {}
    # This is an ordered Fourier sum. Each orientation is included once,
    # independently of the production unordered-pair factor of two.
    for a, ga in zip(modes, gradients):
        for b, gb in zip(modes, gradients):
            if (a["radial_order"] + b["radial_order"] == 19
                    and a["m"] + b["m"] == target_m and a["n"] + b["n"] == 0):
                amplitudes = [coverage.gaussian(mode["amplitude"], "amplitude")
                              for mode in (a, b)]
                factor = cart.cm(*amplitudes)
                for i in range(3):
                    for j in range(3):
                        source = cart.pa(source, cart.ps(cart.pm(ga[i][j], gb[j][i]), factor))
    conjugate_target = (0, 38, 1) if target_m == 38 else (38, 0, 1)
    numerator = cart.sphere_integral_over_2pi(cart.pm(source, {conjugate_target: cart.ONE}))
    denominator = cart.sphere_integral_over_2pi({(38, 38, 2): cart.ONE})[0]
    return cart.cs(numerator, 1 / denominator)


def rebind(inventory, certificate, binding):
    binding["inventory_sha256"] = coverage.canonical_sha256(inventory)
    binding["certificate_sha256"] = coverage.canonical_sha256(certificate)


class SymmetryPacketTests(unittest.TestCase):
    def test_half_turn_preserves_n_in_both_vector_families(self):
        for family in ("poloidal", "toroidal"):
            for ell in (19, 20, 21):
                with self.subTest(family=family, ell=ell):
                    positive = cart.mode("p", 9, ell, 19, 1, family)
                    negative = dict(positive, m=-19)
                    transformed = half_turn_cartesian_gradient(
                        signed_cartesian_gradient(positive, Q(1, 3)))
                    sign = packets.half_turn_sign(ell, 19)
                    expected = [[cart.ps(entry, (Q(sign), Q(0))) for entry in row]
                                for row in signed_cartesian_gradient(negative, Q(1, 3))]
                    self.assertEqual(transformed, expected)

    def test_real_seed_packet_sources_in_both_signed_target_channels(self):
        for kappa_text in ("1/3", "1", "2"):
            kappa = Q(kappa_text)
            cases = [("poloidal", "poloidal", 20, (Q(0), Q(534, 35) * kappa)),
                     ("toroidal", "toroidal", 20, cart.ZERO),
                     ("poloidal", "toroidal", 21, (Q(0), Q(-41656)))]
            for fa, fb, ell, expected in cases:
                with self.subTest(kappa=kappa, families=(fa, fb)):
                    inputs = packets.example_inputs(fa, fb, ell, kappa_text=kappa_text)
                    report = packets.verify_symmetry_packet(*inputs, kappa_text)
                    self.assertTrue(report["finite_symmetry_coupling_replay_verified"])
                    self.assertEqual(report["positive_target_coefficient"], floquet.gaussian_text(expected))
                    self.assertEqual(signed_fourier_source(inputs[0], kappa, 38), expected)
                    self.assertEqual(signed_fourier_source(inputs[0], kappa, -38), packets.conjugate(expected))

    def test_nonzero_phase_seeds_can_cancel_exactly(self):
        initial = packets.example_inputs()
        c = floquet.coupling(initial[0]["modes"][0], initial[0]["modes"][7], Q(1))
        inputs = packets.example_inputs(amplitude_a=packets.conjugate(c))
        self.assertTrue(all(coverage.gaussian(mode["amplitude"], "amplitude") != cart.ZERO
                            for mode in inputs[0]["modes"]))
        report = packets.verify_symmetry_packet(*inputs, "1")
        self.assertTrue(report["finite_symmetry_coupling_replay_verified"])
        self.assertEqual(report["positive_target_coefficient"], floquet.gaussian_text(cart.ZERO))
        self.assertEqual(signed_fourier_source(inputs[0], Q(1), 38), cart.ZERO)
        self.assertEqual(signed_fourier_source(inputs[0], Q(1), -38), cart.ZERO)

    def test_complex_phases_follow_exact_packet_formula(self):
        amplitude_a = (Q(1), Q(1))
        amplitude_b = (Q(2), Q(-1))
        z = cart.cm(amplitude_a, packets.conjugate(amplitude_b))
        for fa, fb, ell, sign in (("poloidal", "poloidal", 20, -1),
                                  ("toroidal", "toroidal", 20, -1),
                                  ("poloidal", "toroidal", 21, 1)):
            inputs = packets.example_inputs(fa, fb, ell, amplitude_a, amplitude_b)
            c = floquet.coupling(inputs[0]["modes"][0], inputs[0]["modes"][7], Q(1))
            expected = (Q(0), sign * 2 * cart.cm(c, z)[1])
            report = packets.verify_symmetry_packet(*inputs, "1")
            self.assertEqual(report["positive_target_coefficient"], floquet.gaussian_text(expected))
            self.assertEqual(signed_fourier_source(inputs[0], Q(1), 38), expected)

    def test_missing_same_n_half_turn_partner_is_not_reality(self):
        inventory, _, _ = packets.example_inputs(amplitude_a=(Q(1), Q(2)))
        # Keep a0=(+19,+1) and a2=(-19,-1), its reality partner. Remove
        # a1=(-19,+1), the different same-n spatial half-turn partner.
        inventory["modes"] = [m for m in inventory["modes"] if m["mode_id"] != "a1"]
        report = packets.verify_inventory_symmetries(inventory)
        a0 = [c for c in report["checks"] if c["mode_id"] == "a0"]
        self.assertFalse(next(c["matches"] for c in a0 if c["relation"] == "half_turn"))
        self.assertTrue(next(c["matches"] for c in a0 if c["relation"] == "reality"))
        self.assertFalse(report["finite_declared_mode_symmetries_verified"])

    def test_wrong_conjugation_in_same_n_half_turn_relation_is_rejected(self):
        inventory, certificate, binding = packets.example_inputs(amplitude_a=(Q(1), Q(2)))
        inventory["modes"][1]["amplitude"] = {"real": "1", "imag": "-2"}
        result = packets.verify_symmetry_packet(inventory, certificate, binding, "1")
        self.assertEqual(result["status"], "finite-symmetry-mismatch")
        self.assertIsNone(result["arithmetic"])

    def test_self_partner_conditions_for_axisymmetric_modes(self):
        inventory, _, _ = packets.example_inputs()
        inventory["modes"].append(cart.mode("axis", 9, 1, 0, 0))
        report = packets.verify_inventory_symmetries(inventory)
        self.assertFalse(report["finite_half_turn_invariance_verified"])
        inventory["modes"][-1]["ell"] = 2
        inventory["modes"][-1]["amplitude"] = {"real": "0", "imag": "1"}
        report = packets.verify_inventory_symmetries(inventory)
        self.assertTrue(report["finite_half_turn_invariance_verified"])
        self.assertFalse(report["finite_reality_verified"])
        inventory["modes"][-1]["amplitude"] = {"real": "1", "imag": "0"}
        self.assertTrue(packets.verify_inventory_symmetries(inventory)[
            "finite_declared_mode_symmetries_verified"])

    def test_full_symmetry_does_not_hide_an_omitted_pair(self):
        inventory, certificate, binding = packets.example_inputs()
        certificate["pair_contributions"].pop()
        binding["pairs"].pop()
        rebind(inventory, certificate, binding)
        result = packets.verify_symmetry_packet(inventory, certificate, binding, "1")
        self.assertTrue(result["symmetry"]["finite_declared_mode_symmetries_verified"])
        self.assertFalse(result["finite_symmetry_coupling_replay_verified"])
        self.assertEqual(result["status"], "finite-coverage-mismatch")

    def test_profile_and_blowup_claims_stay_false(self):
        result = packets.verify_symmetry_packet(*packets.example_inputs(), "1")
        for key in ("profile_basis_and_period_verified", "profile_coefficients_verified",
                    "profile_inventory_completeness_verified", "tail_error_bound_verified",
                    "blowup_claim"):
            self.assertFalse(result[key])
        self.assertFalse(result["symmetry"]["profile_symmetries_verified"])
        self.assertFalse(result["arithmetic"]["full_D19_half_turn_and_reality_verified"])
        # That false flag is an unmodified S2 sub-result; S3's distinct finite
        # declared-model result supplies exactly the new symmetry statement.

    def test_bounded_typed_basis_is_required(self):
        for field, value in (("family", "unknown"), ("ell", 65), ("radial_order", 20)):
            inventory, _, _ = packets.example_inputs()
            inventory["modes"][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                packets.verify_inventory_symmetries(inventory)

    def test_examples_are_reproducible_synthetic_finite_models(self):
        examples = packets.examples()
        self.assertEqual(len(examples), 4)
        self.assertTrue(all(r["finite_symmetry_coupling_replay_verified"]
                            for r in examples.values()))
        self.assertTrue(all(r["blowup_claim"] is False for r in examples.values()))


if __name__ == "__main__":
    unittest.main()
