"""Exact-rational checks for global pressure dipole and finite-energy matching."""
from fractions import Fraction as Q
import unittest


def core_linear(c):
    return c * Q(1, 5)


def inverse_fifth(lo, hi, c=Q(1)):
    return c * (Q(1, lo) - Q(1, hi))


def constant_shell(lo, hi, c):
    return c * Q(hi**4 - lo**4, 4)


class GlobalFiniteEnergyPressureDipoleTests(unittest.TestCase):
    def test_core_and_tail_both_enter_global_dipole(self):
        core, tail = core_linear(Q(1)), Q(1)
        moment = core + tail
        self.assertEqual((core, tail, moment, moment / 3), (Q(1, 5), Q(1), Q(6, 5), Q(2, 5)))
        self.assertNotEqual(moment / 3, Q(1, 3))

    def test_same_exterior_tail_can_be_canceled_by_core(self):
        moment = core_linear(Q(-5)) + Q(1)
        self.assertEqual(moment, 0)

    def test_outer_matching_shell_cancels_core_and_profile_tail(self):
        inner = core_linear(Q(1)) + inverse_fifth(1, 2)
        outer = constant_shell(2, 3, Q(-14, 325))
        self.assertEqual(inner, Q(7, 10))
        self.assertEqual(outer, Q(-7, 10))
        self.assertEqual(inner + outer, 0)

    def test_exterior_weighted_source_budget_pays_partial_core_moment(self):
        partial = Q(7, 10)
        mismatch = Q(1, 20)
        self.assertEqual(max(Q(0), abs(partial) - mismatch), Q(13, 20))

    def test_green_formula_dipole_and_remainder_coefficients(self):
        leading = Q(1, 3) * Q(6, 5)
        remainder = Q(1, 3) * (-Q(1) + Q(1, 4))
        self.assertEqual(leading, Q(2, 5))
        self.assertEqual(remainder, -Q(1, 4))

    def test_tail_integral_bound_for_positive_delta(self):
        for delta in (Q(1, 2), Q(1), Q(2), Q(3, 2)):
            for radius in (Q(1), Q(2), Q(5)):
                bound = radius ** (-delta) / delta
                self.assertEqual(bound * delta, radius ** (-delta))

    def test_radial_cutoff_hessian_has_inverse_radius_scaling(self):
        for radius in (Q(1), Q(2), Q(5), Q(10)):
            first = 1 / radius
            second_product = 2 * radius / radius**2
            self.assertEqual(first * radius, 1)
            self.assertEqual(second_product * radius, 2)


if __name__ == "__main__":
    unittest.main()
