from fractions import Fraction as F
import unittest


def gradient_form(a, x, y):
    return 8*x*y + 12*a*y*y


def material_form(dt_a, a, eta2):
    # The pressure contribution is kept separate as p.
    return -2*dt_a - 2*a*a + eta2


def mixed_by_parts(lap_a):
    return -2*lap_a


class MaterialPressureRewrite(unittest.TestCase):
    def test_chain_rule_coefficient(self):
        # grad(eta^4)=4 eta^3 grad eta, so 8 eta^3 grad A.grad eta
        # equals 2 grad A.grad(eta^4).
        for eta, grad_a, grad_eta in [
            (F(1), F(2), F(3)),
            (F(2), F(-3, 2), F(5, 7)),
            (F(3, 4), F(7), F(-2)),
        ]:
            lhs = 8*eta**3*grad_a*grad_eta
            rhs = 2*grad_a*(4*eta**3*grad_eta)
            self.assertEqual(lhs, rhs)

    def test_laplacian_substitution(self):
        # From nu Delta A = D_t A + A^2 - eta^2 + Pi.
        for dt_a, a, eta2, pressure in [
            (F(1, 3), F(2), F(5), F(-7, 4)),
            (F(-3), F(1, 2), F(0), F(8)),
            (F(0), F(-2), F(9, 5), F(1, 7)),
        ]:
            nu_lap_a = dt_a + a*a - eta2 + pressure
            self.assertEqual(-2*nu_lap_a,
                             -2*dt_a - 2*a*a + 2*eta2 - 2*pressure)

    def test_pressure_swirl_combination(self):
        # (Pi-eta^2) - 2(D_t A + A^2 - eta^2 + Pi)
        # = -2D_t A -2A^2 + eta^2 -Pi.
        for dt_a, a, eta2, pressure in [
            (F(1), F(2), F(3), F(4)),
            (F(-2, 3), F(5, 7), F(11, 4), F(-9)),
            (F(0), F(-1), F(0), F(1, 2)),
        ]:
            lhs = (pressure-eta2) - 2*(dt_a+a*a-eta2+pressure)
            rhs = -2*dt_a - 2*a*a + eta2 - pressure
            self.assertEqual(lhs, rhs)

    def test_two_representations_are_identical(self):
        # Verify full identity after substituting the strain equation.
        for dt_a, a, eta2, pressure, m, var, grad_debt in [
            (F(1, 3), F(2), F(5), F(-7, 4), F(1, 2), F(3, 5), F(9, 4)),
            (F(-3), F(1, 2), F(0), F(8), F(-2), F(7), F(-1, 3)),
        ]:
            lap_a = dt_a+a*a-eta2+pressure
            gradient_debt = -2*lap_a
            lhs = (m*m + 7*var + pressure-eta2
                   + gradient_debt + grad_debt)
            rhs = (m*m + 7*var - 2*dt_a - 2*a*a
                   + eta2-pressure + grad_debt)
            self.assertEqual(lhs, rhs)


if __name__ == "__main__":
    unittest.main()
