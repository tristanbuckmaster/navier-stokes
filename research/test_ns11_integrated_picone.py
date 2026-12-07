"""Exact checks for integrated signed-source Picone bounds."""
from fractions import Fraction as F
import unittest

from signed_picone_integrated import (
    check_integrated_witness, p1_square_range, sharp_weighted_source_lower,
)


class IntegratedSourceTests(unittest.TestCase):
    def test_independent_scalar_cases(self):
        for inputs, expected in (
            ((1, 4, 2, 1), F(-1)),
            ((1, 4, -3, 1), F(-4)),
            ((1, 4, F(-1, 2), 1), F(-7, 2)),
            ((2, 2, -3, 1), F(-2)),
            ((0, 4, 2, 1), F(-4)),
            ((1, 4, -3, 0), F(0)),
        ):
            self.assertEqual(sharp_weighted_source_lower(*inputs), expected)

    def test_p1_ranges_include_interior_zero(self):
        self.assertEqual(p1_square_range(2, -3), (F(0), F(9)))
        self.assertEqual(p1_square_range(-2, -3), (F(4), F(9)))
        self.assertEqual(p1_square_range(2, 3), (F(4), F(9)))
        self.assertEqual(p1_square_range(0, 2), (F(0), F(4)))
        self.assertEqual(p1_square_range(0, 0), (F(0), F(0)))

    def test_exact_two_cell_fixture(self):
        receipt = check_integrated_witness(
            [0, F(1, 2), 1], [1, 1], [F(1, 2)] * 2,
            [F(1, 16)] * 2, [1, F(1, 2), 0], F(19, 20))
        self.assertEqual(receipt.kinetic_cost, F(1))
        self.assertEqual(receipt.cell_source_lowers, (F(5, 64), F(-1, 64)))
        self.assertEqual(receipt.weighted_source_lower, F(1, 16))
        self.assertEqual(receipt.scalar_receipt.cost, F(15, 16))
        self.assertEqual(receipt.scalar_receipt.margin, F(1, 80))
        self.assertTrue(receipt.scalar_receipt.strict_margin_positive)
        self.assertFalse(receipt.as_dict()["navier_stokes_blowup_proved"])
        self.assertFalse(receipt.as_dict()["extremal_sources_are_pde_realizable"])

    def test_no_cell_width_factor_on_integrated_masses(self):
        # Stretch time by two and halve a; kinetic cost is unchanged.
        one = check_integrated_witness([0, 1], [1], [2], [1], [1, 0], 0)
        two = check_integrated_witness([0, 2], [F(1, 2)], [2], [1], [1, 0], 0)
        self.assertEqual(one.scalar_receipt.cost, two.scalar_receipt.cost)
        self.assertEqual(one.weighted_source_lower, F(-1))

    def test_sharpness_approached_by_integrable_densities(self):
        # w=(1+x)^2; +3/eps on [0,eps], -1/eps on [1-eps,1].
        exact_infimum = sharp_weighted_source_lower(1, 4, 2, 1)
        gaps = []
        for k in (4, 8, 16, 32):
            eps = F(1, k)
            integral = 3 * (1 + eps + eps * eps / 3)
            integral -= 4 - 2 * eps + eps * eps / 3
            gap = integral - exact_infimum
            self.assertEqual(gap, 5 * eps + F(2, 3) * eps * eps)
            self.assertGreater(gap, 0)
            gaps.append(gap)
        self.assertTrue(all(a > b for a, b in zip(gaps, gaps[1:])))

    def test_signed_mass_without_variation_cap_is_unbounded(self):
        # Fixed width 1/4: masses +(N+2), -N retain signed mass 2.
        eps = F(1, 4)
        def integral(n):
            return ((n + 2) * (1 + eps + eps * eps / 3)
                    - n * (4 - 2 * eps + eps * eps / 3))
        for n in (0, 1, 10, 100):
            self.assertEqual(integral(n), F(61, 24) - F(9, 4) * n)
        self.assertLess(integral(100), -200)

    def test_finite_mass_optimization_independent_enumeration(self):
        # Enumerate feasible positive and negative masses on extrema.
        for lower, upper in ((0, 1), (1, 4), (2, 2)):
            for mass in (F(-3), F(-1, 2), F(0), F(2)):
                debt = F(1)
                predicted = sharp_weighted_source_lower(lower, upper, mass, debt)
                values = []
                for j in range(21):
                    negative = F(j, 20)
                    positive = max(F(0), mass + negative)
                    values.append(lower * positive - upper * negative)
                self.assertEqual(min(values), predicted)

    def test_larger_cap_and_weaker_mass_lower_are_conservative(self):
        base = sharp_weighted_source_lower(1, 4, 2, 1)
        self.assertLessEqual(sharp_weighted_source_lower(1, 4, 2, 2), base)
        self.assertLessEqual(sharp_weighted_source_lower(1, 4, 1, 1), base)

    def test_vanishing_weight_and_negative_lower_feasibility(self):
        self.assertEqual(sharp_weighted_source_lower(0, 0, -99, 3), 0)
        # Integral f >= -99 is weaker than f_- <=3; the actual floor is -3.
        self.assertEqual(sharp_weighted_source_lower(1, 1, -99, 3), -3)

    def test_invalid_inputs(self):
        for args in ((-1, 2, 0, 1), (2, 1, 0, 1), (0, 1, 0, -1),
                     (False, 1, 0, 1), (0, 1.0, 0, 1)):
            with self.assertRaises(ValueError):
                sharp_weighted_source_lower(*args)
        with self.assertRaises(ValueError):
            check_integrated_witness([0, 1], [1], [], [0], [1, 0], 0)
        with self.assertRaises(ValueError):
            check_integrated_witness([0, 1], [1], [0], [0], [0, 1], 0)
        with self.assertRaises(ValueError):
            check_integrated_witness([0, 0], [1], [0], [0], [1, 0], 0)


if __name__ == "__main__":
    unittest.main()
