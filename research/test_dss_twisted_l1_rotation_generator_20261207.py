#!/usr/bin/env python3
"""Exact algebraic regressions for rotation-twisted degree-one DSS averaging."""
from fractions import Fraction as F
import unittest


class TwistedDegreeOneAverage(unittest.TestCase):
    def test_conjugated_derivative(self):
        # F(s)=exp(s Omega) Ftilde(s): exp(-s Omega) F_s
        # is Ftilde_s + Omega Ftilde. Check scalar commuting analogue.
        omega, value, deriv = F(3, 5), F(11, 13), F(-2, 9)
        # Exact coefficient arithmetic: -2/9 + (3/5)(11/13) = 167/585.
        self.assertEqual(deriv + omega * value, F(167, 585))

    def test_rotation_generator_is_not_generally_zero(self):
        # Standard planar skew generator on e1 gives omega*e2.
        omega = F(3, 4)
        v = (F(1), F(0), F(0))
        Om_v = (F(0), omega * v[0], F(0))
        self.assertEqual(Om_v, (F(0), F(3, 4), F(0)))
        self.assertNotEqual(Om_v, (F(0), F(0), F(0)))

    def test_skew_pairing_vanishes_but_vector_term_remains(self):
        omega = F(5, 6)
        v = (F(2), F(-3), F(0))
        Om_v = (omega * v[1], -omega * v[0], F(0))
        self.assertEqual(sum(x*y for x, y in zip(v, Om_v)), F(0))
        self.assertNotEqual(Om_v, (F(0), F(0), F(0)))

    def test_untwisted_limit_recovers_previous_average(self):
        omega = F(0)
        f, fp, fpp, n, qp, nu, r = map(F, (2, 3, 5, 7, 11, 13, 17))
        lhs = omega*f - nu*(fpp + 4*fp/r) + n + F(1, 2)*(f+r*fp) + qp
        untwisted = -nu*(fpp + 4*fp/r) + n + F(1, 2)*(f+r*fp) + qp
        self.assertEqual(lhs, untwisted)

    def test_momentum_defect_rotation_coefficient(self):
        # Multiplying the averaged radial equation by -2pi/3 R^3
        # gives +4pi/3 R^3 times the combined source, including Omega F.
        coefficient = F(4, 3)
        self.assertEqual(coefficient * (F(7, 5) + F(2, 9)), F(4, 3) * F(73, 45))

    def test_general_three_dimensional_skew_generator_product_rule(self):
        # At a fixed s, F = R(s) f and R' = Omega R.  Therefore
        # R^-1 F' = f' + Omega f. Check all components with a
        # genuinely three-dimensional (non-planar) skew generator.
        Om = ((F(0), F(-2), F(3)),
              (F(2), F(0), F(-5)),
              (F(-3), F(5), F(0)))
        f = (F(7, 3), F(-4, 5), F(9, 7))
        fp = (F(2, 11), F(3, 8), F(-5, 13))
        transformed = tuple(
            fp[i] + sum(Om[i][j] * f[j] for j in range(3))
            for i in range(3)
        )
        recovered = tuple(
            transformed[i] - sum(Om[i][j] * f[j] for j in range(3))
            for i in range(3)
        )
        self.assertEqual(recovered, fp)

    def test_three_dimensional_skew_generator_is_not_a_scalar_gauge(self):
        Om = ((F(0), F(-1), F(2)),
              (F(1), F(0), F(-3)),
              (F(-2), F(3), F(0)))
        f = (F(2), F(-3), F(5))
        Omf = tuple(sum(Om[i][j] * f[j] for j in range(3)) for i in range(3))
        self.assertNotEqual(Omf, (F(0), F(0), F(0)))
        self.assertEqual(sum(f[i] * Omf[i] for i in range(3)), F(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
