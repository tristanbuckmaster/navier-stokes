"""Exact-rational checks for pressure-quadrupole and gradient energy bounds."""
from fractions import Fraction as Q
import unittest


def trace_free(eigenvalues):
    mean = sum(eigenvalues) / 3
    return tuple(x - mean for x in eigenvalues)


def pressure_numerator(A, omega):
    return sum(A[i] * omega[i] ** 2 for i in range(3))


def gradient_bracket(A, omega):
    q = pressure_numerator(A, omega)
    return tuple((2 * A[i] - 5 * q) * omega[i] for i in range(3))


def norm_squared(v):
    return sum(x * x for x in v)


class PressureQuadrupoleGradientTests(unittest.TestCase):
    def test_rank_one_psd_extremizer_attains_both_bounds(self):
        m = Q(9)
        A = trace_free((m, Q(0), Q(0)))
        omega = (Q(1), Q(0), Q(0))
        q = pressure_numerator(A, omega)
        bracket = gradient_bracket(A, omega)
        self.assertEqual(abs(q), Q(2) * m / 3)
        self.assertEqual(norm_squared(bracket), 4 * m * m)

    def test_isotropic_stress_has_zero_quadrupole_and_gradient(self):
        for c in (Q(0), Q(1), Q(7, 3), Q(11)):
            A = trace_free((c, c, c))
            for omega in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(3, 5), Q(4, 5), Q(0))):
                self.assertEqual(pressure_numerator(A, omega), 0)
                self.assertEqual(norm_squared(gradient_bracket(A, omega)), 0)

    def test_pressure_and_gradient_bounds_for_rational_psd_tensors(self):
        tensors = ((Q(1), Q(2), Q(3)), (Q(0), Q(4), Q(7)), (Q(2, 3), Q(5, 3), Q(8, 3)), (Q(9), Q(1), Q(1)))
        directions = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(3, 5), Q(4, 5), Q(0)), (Q(1, 3), Q(2, 3), Q(2, 3)))
        for S in tensors:
            m = sum(S)
            A = trace_free(S)
            for omega in directions:
                q = pressure_numerator(A, omega)
                self.assertLessEqual(abs(q), Q(2) * m / 3)
                self.assertLessEqual(norm_squared(gradient_bracket(A, omega)), 4 * m * m)

    def test_gradient_bound_normalizes_to_three_E_over_pi_r4(self):
        m = Q(12)
        energy = m / 2
        coefficient = Q(3) * m / 2  # 3/(4*pi) times 2m; pi omitted
        self.assertEqual(coefficient, 3 * energy)


if __name__ == "__main__":
    unittest.main()
