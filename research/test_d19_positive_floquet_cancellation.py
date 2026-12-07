#!/usr/bin/env python3
"""Independent Cartesian controls for full positive-parameter Floquet models."""
from fractions import Fraction as Q
import unittest

import check_d19_finite_inventory as coverage
import d19_floquet_coupling as floquet
import d19_symmetry_packets as packets
import d19_positive_floquet_cancellation as positive
import test_d19_floquet_coupling as cart
from test_d19_symmetry_packets import signed_cartesian_gradient, signed_fourier_source


def nonzero_frequency_source(inventory, kappa, target_n):
    """Ordered Cartesian Fourier sum at +38, with arbitrary target frequency."""
    modes = inventory["modes"]
    gradients = [signed_cartesian_gradient(mode, kappa) for mode in modes]
    source = {}
    for a, ga in zip(modes, gradients):
        for b, gb in zip(modes, gradients):
            if (a["radial_order"] + b["radial_order"] == 19
                    and a["m"] + b["m"] == 38 and a["n"] + b["n"] == target_n):
                factor = cart.cm(coverage.gaussian(a["amplitude"], "a"),
                                 coverage.gaussian(b["amplitude"], "b"))
                for i in range(3):
                    for j in range(3):
                        source = cart.pa(source, cart.ps(cart.pm(ga[i][j], gb[j][i]), factor))
    numerator = cart.sphere_integral_over_2pi(cart.pm(source, {(0, 38, 1): cart.ONE}))
    denominator = cart.sphere_integral_over_2pi({(38, 38, 2): cart.ONE})[0]
    return cart.cs(numerator, 1 / denominator)


def inputs(kappa_text, family):
    values = positive.positive_parameters(kappa_text, family)
    seeds = positive.seed_coefficients(values, family)
    return positive.build_inputs(kappa_text, seeds)


class PositiveFloquetCancellationTests(unittest.TestCase):
    def test_all_eight_coupling_polynomials_have_two_coordinate_derivations(self):
        # PP degree<=4, TT<=2, PT/TP<=3. Five exact points establish each
        # asserted polynomial identity, rather than a numerical interpolation.
        for k in map(Q, range(5)):
            table = positive.closed_coupling_table(k)
            for (a, b), expected in table.items():
                fa, ra, la = positive.CATALOG[a]
                fb, rb, lb = positive.CATALOG[b]
                left = cart.mode("a", ra, la, 19, 1, fa)
                right = cart.mode("b", rb, lb, 19, -1, fb)
                with self.subTest(kappa=k, pair=(a, b)):
                    self.assertEqual(floquet.coupling(left, right, k), expected)
                    self.assertEqual(cart.cartesian_coupling(fa, fb, lb, k), expected)

    def test_both_families_have_positive_parameters_and_all_24_modes(self):
        for family in positive.FAMILIES:
            for kt in ("1/3", "1", "2", "17/5"):
                parameters = positive.positive_parameters(kt, family)
                self.assertTrue(all(value > 0 for value in parameters.values()))
                inventory, certificate, binding = inputs(kt, family)
                self.assertEqual(len(inventory["modes"]), 24)
                self.assertEqual(len(binding["pairs"]), 16)
                self.assertTrue(all(coverage.gaussian(m["amplitude"], "amplitude") != cart.ZERO
                                    for m in inventory["modes"]))
                self.assertTrue(packets.verify_inventory_symmetries(inventory)[
                    "finite_declared_mode_symmetries_verified"])
                zero_rows = [row for row in certificate["pair_contributions"]
                             if row["coupling"] == floquet.gaussian_text(cart.ZERO)]
                self.assertEqual(len(zero_rows), 8)

    def test_full_ordered_cartesian_sum_cancels_in_both_signed_n0_targets(self):
        for family in positive.FAMILIES:
            for kt in ("1/3", "1", "2", "17/5"):
                with self.subTest(family=family, kappa=kt):
                    inventory, certificate, binding = inputs(kt, family)
                    report = packets.verify_symmetry_packet(inventory, certificate, binding, kt)
                    self.assertTrue(report["finite_symmetry_coupling_replay_verified"])
                    self.assertEqual(report["positive_target_coefficient"],
                                     floquet.gaussian_text(cart.ZERO))
                    self.assertEqual(signed_fourier_source(inventory, Q(kt), 38), cart.ZERO)
                    self.assertEqual(signed_fourier_source(inventory, Q(kt), -38), cart.ZERO)

    def test_positive_parameter_perturbations_produce_the_predicted_nonzero_source(self):
        for family, name, factor in (("real_seeds", "T21", Q(-41656)),
                                     ("degree20_imaginary_seeds", "T20", Q(-120080))):
            parameters = positive.positive_parameters("2/3", family)
            parameters[name] += Q(1, 7)
            seeds = positive.seed_coefficients(parameters, family)
            inventory, certificate, binding = positive.build_inputs("2/3", seeds)
            expected = (Q(0), factor / 7)
            self.assertEqual(positive.packet_source_formula(seeds, Q(2, 3)), expected)
            replay = packets.verify_symmetry_packet(inventory, certificate, binding, "2/3")
            self.assertTrue(replay["finite_symmetry_coupling_replay_verified"])
            self.assertEqual(replay["positive_target_coefficient"], floquet.gaussian_text(expected))
            self.assertEqual(signed_fourier_source(inventory, Q(2, 3), 38), expected)

    def test_n0_cancellation_does_not_cancel_all_phase_frequencies(self):
        for family in positive.FAMILIES:
            inventory, _, _ = inputs("1", family)
            plus = nonzero_frequency_source(inventory, Q(1), 2)
            minus = nonzero_frequency_source(inventory, Q(1), -2)
            self.assertNotEqual(plus, cart.ZERO)
            self.assertNotEqual(minus, cart.ZERO)
            # H gives S(-38,n)=-S(+38,n), while reality flips both m,n.
            self.assertEqual(minus, packets.scale(packets.conjugate(plus), -1))

    def test_omitting_a_zero_coupling_pair_fails_full_coverage(self):
        inventory, certificate, binding = inputs("1", "real_seeds")
        row = next(row for row in certificate["pair_contributions"]
                   if row["coupling"] == floquet.gaussian_text(cart.ZERO))
        certificate["pair_contributions"].remove(row)
        binding["pairs"] = [link for link in binding["pairs"] if link["pair_id"] != row["pair_id"]]
        binding["certificate_sha256"] = coverage.canonical_sha256(certificate)
        replay = packets.verify_symmetry_packet(inventory, certificate, binding, "1")
        self.assertFalse(replay["finite_symmetry_coupling_replay_verified"])
        self.assertEqual(replay["status"], "finite-coverage-mismatch")

    def test_report_keeps_every_profile_and_blowup_obligation_open(self):
        for family in positive.FAMILIES:
            result = positive.run_family("1", family)
            self.assertTrue(result["finite_n0_cancellation_verified"])
            self.assertEqual(result["mode_count"], 24)
            self.assertEqual(result["unordered_target_pair_count"], 16)
            self.assertEqual(result["zero_coupling_pair_count"], 8)
            self.assertTrue(result["example_only"])
            for key in ("all_phase_target_cancellation_claim", "actual_profile_verified",
                        "profile_period_verified", "omitted_profile_modes_bounded",
                        "finite_energy_initial_data_constructed", "navier_stokes_solution_constructed",
                        "blowup_claim", "P_equals_NP_assumed"):
                self.assertFalse(result[key])

    def test_exact_positive_domain_and_known_phase_convention_are_enforced(self):
        for value in ("0", "-1", "2/2", "0.5", 1, True):
            with self.subTest(kappa=value), self.assertRaises(ValueError):
                positive.positive_parameters(value, "real_seeds")
        with self.assertRaises(ValueError):
            positive.positive_parameters("1", "unknown")
        values = positive.positive_parameters("1", "real_seeds")
        for invalid in (0, Q(0), Q(-1), 1.0, True):
            with self.subTest(seed=invalid), self.assertRaises(ValueError):
                positive.seed_coefficients(dict(values, P19=invalid), "real_seeds")
        with self.assertRaises(ValueError):
            positive.closed_coupling_table(1.0)


if __name__ == "__main__":
    unittest.main()
