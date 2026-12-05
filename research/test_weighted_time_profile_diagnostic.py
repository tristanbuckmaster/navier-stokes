#!/usr/bin/env python3
"""Exact-rational tests for the time-weighted profile diagnostic."""
from fractions import Fraction as F
import unittest

from weighted_time_profile_diagnostic import weighted_profile_diagnostic


class WeightedProfileDiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.samples = [
            {"B": F(1), "A": F(2), "D": F(1, 10), "H": F(1), "dt": F(1)},
            {"B": F(4), "A": F(1), "D": F(1, 5), "H": F(1), "dt": F(1)},
        ]

    def test_unweighted_and_inverse_enstrophy_weights(self):
        unweighted = weighted_profile_diagnostic(
            self.samples, F(1), F(1, 4), F(3), 0
        )
        inverse = weighted_profile_diagnostic(
            self.samples, F(1), F(1, 4), F(3), 1
        )
        self.assertTrue(unweighted["sampled_inequality_holds"])
        self.assertTrue(inverse["sampled_inequality_holds"])
        self.assertEqual(inverse["weighted_mass"], F(2))
        self.assertEqual(inverse["weighted_A"], F(9, 4))
        self.assertEqual(inverse["weighted_D"], F(3, 20))
        self.assertEqual(inverse["rhs"], F(12, 5))
        self.assertEqual(inverse["weighted_superlevel_fraction"], F(5, 8))
        self.assertEqual(inverse["required_fraction"], F(24, 55))

    def test_detects_sampled_violation(self):
        bad = [
            {"B": F(1), "A": F(10), "D": F(0), "H": F(0), "dt": F(1)}
        ]
        result = weighted_profile_diagnostic(bad, F(1), F(1, 4), F(2))
        self.assertFalse(result["sampled_inequality_holds"])
        self.assertLess(result["residual"], 0)

    def test_rejects_invalid_data(self):
        for sample in (
            {"B": F(0), "A": F(1), "D": F(0), "H": F(0)},
            {"B": F(1), "A": F(-1), "D": F(0), "H": F(0)},
            {"B": F(1), "A": F(1), "D": F(-1), "H": F(0)},
            {"B": F(1), "A": F(1), "D": F(0), "H": F(-1)},
            {"B": F(1), "A": F(1), "D": F(0), "H": F(0), "dt": F(0)},
        ):
            with self.assertRaises(ValueError):
                weighted_profile_diagnostic([sample], F(1), F(1, 4), F(2))

    def test_rejects_empty_samples_and_bad_caps(self):
        with self.assertRaises(ValueError):
            weighted_profile_diagnostic([], F(1), F(1, 4), F(2))
        with self.assertRaises(ValueError):
            weighted_profile_diagnostic(self.samples, F(1), F(2), F(2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
