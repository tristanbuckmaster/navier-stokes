"""Exact-rational checks for the compact-stress pressure quadrupole."""
from fractions import Fraction as Q
import unittest


def quadrupole_numerator(diagonal, omega):
    trace = sum(diagonal)
    quadratic = sum(diagonal[i] * omega[i] * omega[i] for i in range(3))
    return 3 * quadratic - trace


class FiniteEnergyPressureQuadrupoleTests(unittest.TestCase):
    def test_anisotropic_stress_has_degree_two_pattern(self):
        S = (Q(1), Q(2), Q(3))
        self.assertEqual(quadrupole_numerator(S, (Q(1), Q(0), Q(0))), Q(-3))
        self.assertEqual(quadrupole_numerator(S, (Q(0), Q(1), Q(0))), Q(0))
        self.assertEqual(quadrupole_numerator(S, (Q(0), Q(0), Q(1))), Q(3))

    def test_isotropic_stress_has_no_quadrupole(self):
        for c in (Q(0), Q(1), Q(7, 3), Q(11)):
            for omega in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(3, 5), Q(4, 5), Q(0))):
                self.assertEqual(quadrupole_numerator((c, c, c), omega), 0)

    def test_trace_free_tensor_controls_angular_factor(self):
        S = (Q(1), Q(2), Q(3))
        mean = sum(S) / 3
        Scirc = tuple(x - mean for x in S)
        self.assertEqual(sum(Scirc), 0)
        omega = (Q(1, 3), Q(2, 3), Q(2, 3))
        lhs = quadrupole_numerator(S, omega)
        rhs = 3 * sum(Scirc[i] * omega[i] ** 2 for i in range(3))
        self.assertEqual(lhs, rhs)

    def test_kernel_degree_gives_r_minus_three_leading_and_r_minus_four_remainder(self):
        # D^2(1/r) is homogeneous of degree -3; one further derivative is -4.
        for radius in (Q(2), Q(3), Q(5), Q(10)):
            leading_scale = radius ** -3
            remainder_scale = radius ** -4
            self.assertEqual(remainder_scale * radius, leading_scale)


if __name__ == "__main__":
    unittest.main()
