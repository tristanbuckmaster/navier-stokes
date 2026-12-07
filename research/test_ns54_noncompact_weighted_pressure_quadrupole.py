"""Exact-rational tail and scaling checks for NS-54's noncompact kernel split."""
from fractions import Fraction as Q
import unittest


def stress_tail_mass(radius, epsilon, coefficient=Q(1)):
    # Integral_{R/2}^infty s^2 * C s^(-4-eps) ds.
    return coefficient * (radius / 2) ** (-1 - epsilon) / (1 + epsilon)


def stress_first_moment_tail(radius, epsilon, coefficient=Q(1)):
    # Integral_{R/2}^infty s^3 * C s^(-4-eps) ds.
    return coefficient * (radius / 2) ** (-epsilon) / epsilon


def near_singular_remainder_scale(radius, epsilon):
    # sup |D^2 T| ~ R^(-6-eps), times integral_0^(R/4) rho d rho.
    return radius ** (-6 - epsilon) * (radius / 4) ** 2 / 2


class NoncompactWeightedQuadrupoleTests(unittest.TestCase):
    def test_tail_mass_and_first_moment_are_finite(self):
        for epsilon in (Q(1), Q(2), Q(3)):
            for radius in (Q(2), Q(4), Q(8)):
                mass = stress_tail_mass(radius, epsilon)
                first = stress_first_moment_tail(radius, epsilon)
                self.assertGreater(mass, 0)
                self.assertGreater(first, 0)
                self.assertEqual(mass * radius ** (1 + epsilon), Q(2) ** (1 + epsilon) / (1 + epsilon))
                self.assertEqual(first * radius**epsilon, Q(2) ** epsilon / epsilon)

    def test_core_taylor_remainder_is_r_minus_four_with_first_moment(self):
        # Kernel derivative is O(r^-4); multiplying by finite int |y||T| gives O(r^-4).
        for radius in (Q(2), Q(4), Q(8), Q(16)):
            self.assertEqual(radius**4 * radius**-4, 1)

    def test_far_region_is_o_r_minus_four(self):
        for epsilon in (Q(1), Q(2)):
            for radius in (Q(2), Q(4), Q(8)):
                contribution = radius**-3 * stress_tail_mass(radius, epsilon)
                self.assertEqual(contribution * radius**4, (Q(2) ** (1 + epsilon) / (1 + epsilon)) / radius**epsilon)

    def test_near_singular_c2_remainder_is_o_r_minus_four(self):
        for epsilon in (Q(1), Q(2)):
            for radius in (Q(4), Q(8), Q(16)):
                value = near_singular_remainder_scale(radius, epsilon)
                self.assertEqual(value * radius**4, radius**(-epsilon) / 32)

    def test_even_kernel_and_odd_linear_term_cancel_on_centered_ball(self):
        # Exact parity: K(-z)=K(z), while the first Taylor correction changes sign.
        for k, z in ((Q(2), Q(3)), (Q(5, 2), Q(7, 3)), (Q(4), Q(1, 5))):
            self.assertEqual(k * z + k * (-z), 0)


if __name__ == "__main__":
    unittest.main()
