#!/usr/bin/env python3
"""Independent polynomial identities, range bounds, and fail-closed interval replay."""
import copy
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import d19_floquet_interval as interval
import d19_floquet_coupling as replay
import d19_positive_floquet_cancellation as cancellation
from test_d19_floquet_coupling import cartesian_coupling, fixture, mode, rebind


def request(lower="1/3", upper="2/3", anchor="1/2", count=2, tail="0"):
    return {"schema_version": interval.REQUEST_SCHEMA,
            "kappa_lower": lower, "kappa_upper": upper, "kappa_anchor": anchor,
            "subdivisions": count, "uniform_tail_error_bound": tail,
            "uniform_tail_evidence_sha256": "e" * 64}


def gaussian_poly(real, imag=()):
    return tuple((Q(real[i]) if i < len(real) else Q(0),
                  Q(imag[i]) if i < len(imag) else Q(0)) for i in range(5))


class FrequencyIntervalTests(unittest.TestCase):
    def test_derived_polynomials_match_independent_cartesian_calculation(self):
        examples = [
            ("poloidal", "poloidal", 20,
             gaussian_poly([Q(6403, 210), 0, Q(1561, 210)], [0, -Q(267, 35)])),
            ("toroidal", "toroidal", 20, gaussian_poly([-60040])),
            ("poloidal", "toroidal", 21, gaussian_poly([0, 5740], [-20828])),
        ]
        for left_family, right_family, ell, expected in examples:
            left = mode("a", 9, 19, 19, 1, left_family)
            right = mode("b", 10, ell, 19, -1, right_family)
            actual = interval.coupling_polynomial(left, right)
            self.assertEqual(actual, expected)
            # These are not the integer interpolation nodes. The oracle uses
            # independent Cartesian differentiation and binomial sphere moments.
            for kappa in (Q(1, 7), Q(7, 3), Q(13, 2)):
                self.assertEqual(interval.polynomial_value(actual, kappa),
                                 cartesian_coupling(left_family, right_family, ell, kappa))

    def test_interpolation_recovers_degrees_zero_through_four_exactly(self):
        for degree in range(5):
            expected = tuple((Q((-1) ** k * (k + 2), k + 1), Q(k - 2, k + 3))
                             if k <= degree else (Q(0), Q(0)) for k in range(5))
            samples = [tuple(sum((expected[k][axis] * Q(node) ** k
                                  for k in range(5)), Q(0)) for axis in range(2))
                       for node in range(degree + 1)]
            self.assertEqual(interval.interpolate_integer_samples(samples), expected)

    def test_bernstein_identity_and_enclosure_against_direct_power_evaluation(self):
        for degree in range(5):
            coefficients = tuple(Q((-1) ** k * (k + 3), k + 1)
                                 for k in range(degree + 1))
            for lower, upper in ((Q(1, 3), Q(7, 2)), (Q(2), Q(2)),
                                 (Q(-5, 4), Q(-1, 2))):
                bernstein = interval.bernstein_coefficients(coefficients, lower, upper)
                for j in range(17):
                    t = Q(j, 16)
                    x = lower + (upper - lower) * t
                    power_value = sum((c * x ** k for k, c in enumerate(coefficients)), Q(0))
                    bernstein_value = sum((b * comb(4, i) * t ** i * (1 - t) ** (4 - i)
                                           for i, b in enumerate(bernstein)), Q(0))
                    self.assertEqual(power_value, bernstein_value)
                    self.assertLessEqual(min(bernstein), power_value)
                    self.assertLessEqual(power_value, max(bernstein))

    def test_subdivision_certifies_positive_polynomial_and_covers_shared_endpoints(self):
        # (kappa-2)^2+1/4 is positive. The degree-four whole-interval
        # Bernstein box crosses zero; two exact cells remove that slack.
        coefficients = gaussian_poly([Q(17, 4), -4, 1])
        coarse = interval.enclose_polynomial(coefficients, Q(1), Q(3), 1, Q(0))
        fine = interval.enclose_polynomial(coefficients, Q(1), Q(3), 2, Q(0))
        self.assertFalse(coarse["finite_polynomial_excludes_zero"])
        self.assertTrue(fine["finite_polynomial_excludes_zero"])
        self.assertEqual(fine["minimum_distance_squared_lower"], "1/16")
        self.assertEqual(fine["cells"][0]["kappa_upper"], fine["cells"][1]["kappa_lower"])
        self.assertEqual(fine["cells"][0]["kappa_lower"], "1")
        self.assertEqual(fine["cells"][-1]["kappa_upper"], "3")

    def test_roots_at_interior_and_boundary_cannot_be_pruned(self):
        for lower, upper, count in ((Q(1), Q(3), 2), (Q(2), Q(3), 3),
                                    (Q(1), Q(2), 3), (Q(2), Q(2), 1)):
            result = interval.enclose_polynomial(gaussian_poly([-2, 1]), lower, upper, count, Q(0))
            self.assertFalse(result["finite_polynomial_excludes_zero"])
            self.assertEqual(result["minimum_distance_squared_lower"], "0")

    def test_complex_distance_retains_two_coordinate_gain_and_strict_tail_margin(self):
        polynomial = gaussian_poly([3], [4])
        equal = interval.enclose_polynomial(polynomial, Q(1), Q(2), 1, Q(5))
        strict = interval.enclose_polynomial(polynomial, Q(1), Q(2), 1, Q(49, 10))
        self.assertEqual(equal["minimum_distance_squared_lower"], "25")
        self.assertFalse(equal["uniform_tail_margin_positive"])
        self.assertTrue(strict["uniform_tail_margin_positive"])
        # Both coordinate magnitudes are below 4.9, but their distance is 5.
        self.assertEqual(strict["uniform_tail_margin_squared_lower"], "99/100")

    def test_complete_finite_replay_and_explicit_uniform_tail_contract(self):
        inputs = fixture("1/2")
        result = interval.verify_frequency_interval(*inputs, request())
        self.assertTrue(result["polynomial_range_enclosure_verified"])
        self.assertTrue(result["finite_model_nonzero_for_entire_interval"])
        expected = (Q(6403, 210) + Q(1561, 210) / 9) ** 2 + Q(89, 35) ** 2
        self.assertEqual(Q(result["range_certificate"]["minimum_distance_squared_lower"]), expected)
        self.assertFalse(result["conditional_nonzero_from_supplied_uniform_tail"])
        for flag in ("profile_basis_and_period_verified", "profile_coefficients_verified",
                     "profile_inventory_completeness_verified", "uniform_tail_error_bound_verified",
                     "full_D19_half_turn_and_reality_verified", "blowup_claim", "P_equals_NP_assumed"):
            self.assertFalse(result[flag])
        with_large_uniform_tail = interval.verify_frequency_interval(*inputs, request(tail="100"))
        self.assertTrue(with_large_uniform_tail["finite_model_nonzero_for_entire_interval"])
        self.assertFalse(with_large_uniform_tail["range_certificate"]["uniform_tail_margin_positive"])
        self.assertNotEqual(result["interval_request_sha256"], with_large_uniform_tail["interval_request_sha256"])

    def test_point_interval_recovers_exact_squared_modulus(self):
        result = interval.verify_frequency_interval(*fixture(), request("1", "1", "1", 1))
        expected = Q(3982, 105) ** 2 + Q(267, 35) ** 2
        self.assertEqual(Q(result["range_certificate"]["minimum_distance_squared_lower"]), expected)

    def test_full_channel_flag_is_conditional_and_requires_recorded_completeness(self):
        inventory, certificate, binding = fixture("1/2")
        certificate["example_only"] = False
        certificate["evidence"]["method"] = "exact-rational"
        rebind(inventory, certificate, binding)
        result = interval.verify_frequency_interval(inventory, certificate, binding, request())
        self.assertTrue(result["conditional_nonzero_from_supplied_uniform_tail"])
        self.assertFalse(result["uniform_tail_error_bound_verified"])
        self.assertFalse(result["profile_basis_and_period_verified"])
        self.assertFalse(result["blowup_claim"])
        certificate["complete_mode_set"] = False
        rebind(inventory, certificate, binding)
        result = interval.verify_frequency_interval(inventory, certificate, binding, request())
        self.assertTrue(result["polynomial_range_enclosure_verified"])
        self.assertFalse(result["conditional_nonzero_from_supplied_uniform_tail"])

    def test_actual_positive_packet_cancellation_inside_interval_is_retained(self):
        seeds = cancellation.seed_coefficients(cancellation.positive_parameters("1", "real_seeds"),
                                              "real_seeds")
        inputs = cancellation.build_inputs("1", seeds)
        result = interval.verify_frequency_interval(*inputs, request("1/2", "3/2", "1", 2))
        self.assertTrue(result["polynomial_range_enclosure_verified"])
        self.assertEqual(len(result["pair_polynomials"]), 16)
        self.assertEqual(result["power_coefficients"], [replay.gaussian_text(z) for z in
                         gaussian_poly([], [-Q(534, 35), Q(534, 35)])])
        self.assertFalse(result["finite_model_nonzero_for_entire_interval"])

    def test_exact_cancellation_is_summed_before_bounding(self):
        parameters = cancellation.positive_parameters("1", "real_seeds")
        parameters["T21"] = Q(1)
        seeds = cancellation.seed_coefficients(parameters, "real_seeds")
        seeds["P20"] = (Q(0), Q(0))
        inputs = cancellation.build_inputs("1", seeds)
        result = interval.verify_frequency_interval(*inputs, request("1/2", "3/2", "1", 1))
        self.assertTrue(result["polynomial_range_enclosure_verified"])
        self.assertTrue(result["finite_polynomial_identically_zero"])
        self.assertEqual(result["power_coefficients"], [replay.gaussian_text(interval.ZERO)] * 5)
        self.assertTrue(any(any(Q(z["real"]) or Q(z["imag"]) for z in row["coupling_power_coefficients"])
                            for row in result["pair_polynomials"]))
        for coordinate in result["range_certificate"]["cells"][0]["enclosure"].values():
            self.assertEqual(coordinate["lower"], "0")
            self.assertEqual(coordinate["upper"], "0")

    def test_stale_anchor_missing_coverage_and_changed_binding_fail_closed(self):
        inventory, certificate, binding = fixture("1/2")
        certificate["pair_contributions"][0]["coupling"]["real"] = "0"
        with self.assertRaises(ValueError):
            interval.verify_frequency_interval(inventory, certificate, binding, request())
        rebind(inventory, certificate, binding)
        result = interval.verify_frequency_interval(inventory, certificate, binding, request())
        self.assertEqual(result["status"], "anchor-replay-mismatch")
        self.assertFalse(result["polynomial_range_enclosure_verified"])
        inventory, certificate, binding = fixture("1/2")
        twin = copy.deepcopy(inventory["modes"][0])
        twin.update(mode_id="a_toroidal", family="toroidal")
        inventory["modes"].append(twin)
        rebind(inventory, certificate, binding)
        result = interval.verify_frequency_interval(inventory, certificate, binding, request())
        self.assertFalse(result["finite_pair_coverage_verified"])
        self.assertFalse(result["polynomial_range_enclosure_verified"])

    def test_interval_request_rejects_ambiguous_invalid_and_unbounded_inputs(self):
        invalid = [("kappa_lower", "0"), ("kappa_lower", "1"),
                   ("kappa_upper", "1/4"), ("kappa_anchor", "7"),
                   ("kappa_anchor", "2/4"), ("kappa_anchor", 0.5),
                   ("subdivisions", True), ("subdivisions", 257),
                   ("uniform_tail_error_bound", -1), ("uniform_tail_error_bound", "-1"),
                   ("uniform_tail_evidence_sha256", "E" * 64)]
        for field, value in invalid:
            data = request()
            data[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                interval.parse_request(data)
        with self.assertRaises(ValueError):
            interval.parse_request(request("1", "1", "1", 2))
        data = request()
        del data["uniform_tail_error_bound"]
        with self.assertRaises(ValueError):
            interval.parse_request(data)

    def test_internal_polynomial_corruption_is_detected_by_anchor_replay(self):
        wrong = gaussian_poly([1])
        with patch.object(interval, "coupling_polynomial", return_value=wrong):
            with self.assertRaisesRegex(ArithmeticError, "anchor"):
                interval.verify_frequency_interval(*fixture("1/2"), request())

    def test_cli_roundtrip_and_duplicate_key_rejection(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / (name + ".json") for name in
                     ("inventory", "certificate", "binding", "interval")]
            values = (*fixture("1/2"), request())
            for path, value in zip(paths, values):
                path.write_text(json.dumps(value))
            command = [sys.executable, "-B", str(Path(interval.__file__)), *map(str, paths)]
            run = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads(run.stdout), interval.verify_frequency_interval(*values))
            paths[-1].write_text('{"schema_version":"x","schema_version":"y"}')
            bad = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(bad.returncode, 2)
            self.assertIn("duplicate JSON", bad.stderr)

    def test_published_synthetic_receipt_is_reproducible(self):
        base = Path(__file__).parent / "fixtures"
        inputs = [interval.coverage.read_json(base / ("d19_frequency_interval." + name + ".json"))
                  for name in ("inventory", "certificate", "binding", "request")]
        expected = interval.coverage.read_json(base / "d19_frequency_interval.receipt.json")
        self.assertEqual(interval.verify_frequency_interval(*inputs), expected)


if __name__ == "__main__":
    unittest.main()
