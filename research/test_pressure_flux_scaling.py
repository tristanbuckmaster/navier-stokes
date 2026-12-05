import unittest
from fractions import Fraction as F

from pressure_flux_scaling import (
    lorentz_local_l1_volume_exponent,
    pressure_cutoff_flux_exponent,
    pressure_cutoff_flux_vanishes,
    pressure_flux_decay_threshold,
    pressure_weak_lorentz_exponent,
)


class PressureFluxScalingTests(unittest.TestCase):
    def test_three_dimensional_candidate_tail(self):
        self.assertEqual(pressure_weak_lorentz_exponent(1), F(3, 2))
        self.assertEqual(lorentz_local_l1_volume_exponent(F(3, 2)), F(1))
        self.assertEqual(pressure_cutoff_flux_exponent(1), F(-1))
        self.assertEqual(pressure_flux_decay_threshold(3), F(2, 3))
        self.assertTrue(pressure_cutoff_flux_vanishes(1))

    def test_three_dimensional_threshold(self):
        self.assertEqual(pressure_cutoff_flux_exponent(F(2, 3)), F(0))
        self.assertEqual(pressure_cutoff_flux_exponent(F(3, 5)), F(1, 5))
        self.assertEqual(pressure_cutoff_flux_exponent(F(3, 4)), F(-1, 4))
        self.assertFalse(pressure_cutoff_flux_vanishes(F(2, 3)))
        self.assertFalse(pressure_cutoff_flux_vanishes(F(3, 5)))
        self.assertTrue(pressure_cutoff_flux_vanishes(F(3, 4)))

    def test_dimension_general_formula(self):
        cases = [
            (2, F(1, 4), F(1, 4)),
            (3, F(1), F(-1)),
            (4, F(1), F(0)),
            (5, F(1), F(1)),
        ]
        for dimension, alpha, expected in cases:
            with self.subTest(dimension=dimension, alpha=alpha):
                self.assertEqual(
                    pressure_cutoff_flux_exponent(alpha, dimension), expected
                )
                self.assertEqual(
                    pressure_cutoff_flux_exponent(alpha, dimension),
                    F(dimension - 1) - 3 * alpha,
                )

    def test_threshold_characterization_across_dimensions(self):
        delta = F(1, 12)
        for dimension in range(2, 9):
            threshold = pressure_flux_decay_threshold(dimension)
            with self.subTest(dimension=dimension):
                self.assertEqual(
                    pressure_cutoff_flux_exponent(threshold, dimension), F(0)
                )
                self.assertFalse(
                    pressure_cutoff_flux_vanishes(threshold, dimension)
                )
                self.assertFalse(
                    pressure_cutoff_flux_vanishes(threshold - delta, dimension)
                )
                self.assertTrue(
                    pressure_cutoff_flux_vanishes(threshold + delta, dimension)
                )

    def test_local_l1_embedding_exponent(self):
        self.assertEqual(lorentz_local_l1_volume_exponent(F(3, 2), 3), F(1))
        self.assertEqual(lorentz_local_l1_volume_exponent(2, 4), F(2))
        self.assertEqual(lorentz_local_l1_volume_exponent(F(5, 2), 5), F(3))

    def test_rejects_invalid_inputs(self):
        for alpha, dimension in [
            (0, 3),
            (F(3, 2), 3),
            (2, 3),
            (True, 3),
            (1, True),
            (1, 1),
        ]:
            with self.subTest(alpha=alpha, dimension=dimension):
                with self.assertRaises((TypeError, ValueError)):
                    pressure_cutoff_flux_exponent(alpha, dimension)
        with self.assertRaises(ValueError):
            lorentz_local_l1_volume_exponent(1, 3)


if __name__ == "__main__":
    unittest.main()
