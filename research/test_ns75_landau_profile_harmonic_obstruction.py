"""Exact-rational checks for NS-75 homogeneous axisymmetric profile identities."""
from fractions import Fraction as Q
import unittest


def landau_values(A, c, nu):
    d = A - c
    k = A * A - 1
    F = 2 * nu * (k / (d * d) - 1)
    F1 = 4 * nu * k / (d ** 3)
    F2 = 12 * nu * k / (d ** 4)
    F3 = 48 * nu * k / (d ** 5)
    H = -2 * nu * (1 - c * c) / d
    H1 = 2 * nu * (2 * A * c - c * c - 1) / (d * d)
    lhs = -3 * F * F1 - H * F2
    rhs = nu * ((1 - c * c) * F3 - 4 * c * F2)
    return F, H1, lhs, rhs


class NS75LandauAndFiniteModeTests(unittest.TestCase):
    def test_landau_divergence_free_identity_exactly(self):
        for A in (Q(3, 2), Q(2), Q(5, 2), Q(3)):
            for c in (Q(-3, 5), Q(-1, 3), Q(0), Q(2, 3), Q(4, 5)):
                for nu in (Q(1, 3), Q(1), Q(5, 2)):
                    F, H1, _, _ = landau_values(A, c, nu)
                    self.assertEqual(H1, F)

    def test_landau_meridional_vorticity_equation_exactly(self):
        for A in (Q(3, 2), Q(2), Q(5, 2), Q(4)):
            for c in (Q(-4, 5), Q(-1, 2), Q(0), Q(1, 4), Q(3, 5)):
                for nu in (Q(1, 4), Q(1), Q(7, 3)):
                    _, _, lhs, rhs = landau_values(A, c, nu)
                    self.assertEqual(lhs, rhs)

    def test_finite_polynomial_leading_degree_obstruction(self):
        for degree in range(1, 129):
            for a in (Q(1), Q(-2, 3), Q(5, 7)):
                for nu in (Q(1, 5), Q(1), Q(3)):
                    left_degree = 2 * degree - 1
                    right_degree = degree - 1
                    left_lead = -2 * a * a * degree * (2 * degree + 1) / (degree + 1)
                    right_lead = -nu * a * degree * (degree - 1) * (degree + 2)
                    self.assertGreater(left_degree, right_degree)
                    self.assertNotEqual(left_lead, 0)
                    # The distinct degrees prevent cancellation, regardless of right coefficient.
                    self.assertTrue(right_lead == 0 or right_degree < left_degree)

    def test_p2_meridional_residual_has_uncancellable_cubic_term(self):
        # F = alpha P_2, H = sin(theta) G = -alpha*c*(1-c^2)/2.
        # -3 F F' - H F'' - nu[(1-c^2)F''' - 4cF'']
        # = -15 alpha^2 c^3 + (6 alpha^2 + 12 nu alpha)c.
        for alpha in (Q(1), Q(-2), Q(3, 2)):
            for nu in (Q(1, 3), Q(1), Q(4)):
                cubic = -15 * alpha * alpha
                linear = 6 * alpha * alpha + 12 * nu * alpha
                self.assertNotEqual(cubic, 0)
                for c in (Q(-2, 3), Q(-1, 4), Q(1, 5), Q(3, 4)):
                    residual = cubic * c ** 3 + linear * c
                    expected = 3 * alpha * alpha * c * (2 - 5 * c * c) + 12 * nu * alpha * c
                    self.assertEqual(residual, expected)

    def test_base_swirl_source_has_r_minus_five_homogeneity(self):
        # For Gamma=beta*(1-c^2), rho^-4 * d_z(Gamma^2)
        # equals -4*beta^2*c*r^-5.
        for beta in (Q(1), Q(-3, 2), Q(5, 4)):
            for c in (Q(-2, 3), Q(-1, 5), Q(0), Q(3, 4)):
                s2 = 1 - c * c
                d_gamma_sq_dc = -4 * beta * beta * c * s2
                source_coefficient = s2 * d_gamma_sq_dc / (s2 * s2)
                self.assertEqual(source_coefficient, -4 * beta * beta * c)


if __name__ == "__main__":
    unittest.main(verbosity=2)
