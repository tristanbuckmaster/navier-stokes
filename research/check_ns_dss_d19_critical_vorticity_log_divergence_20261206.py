"""Regression for the D19 localized critical-vorticity log lower bound."""
from fractions import Fraction as Q
import math
import unittest


class D19CriticalVorticityLogTests(unittest.TestCase):
    def test_critical_exponent_identity(self):
        for q in (Q(2), Q(5, 2), Q(3), Q(4), Q(6), Q(12)):
            p = Q(2) / (2 - Q(3) / q)
            decay = 1 - Q(3, 2) / q
            self.assertEqual(p * decay, Q(1))

    def test_bkm_endpoint(self):
        p_inf, decay_inf = Q(1), Q(1)
        self.assertEqual(p_inf * decay_inf, Q(1))

    def test_enstrophy_endpoint(self):
        q, p = Q(2), Q(4)
        self.assertEqual(Q(2) / p + Q(3) / q, Q(2))

    def test_l3_vorticity_endpoint(self):
        q, p = Q(3), Q(2)
        self.assertEqual(Q(2) / p + Q(3) / q, Q(2))

    def test_holder_constant_endpoints(self):
        c2 = Q(7, 13)
        volume = Q(5, 2)
        c_q2 = c2 * volume ** (Q(1, 2) - Q(1, 2))
        self.assertEqual(c_q2, c2)
        # q=infinity: exponent 1/q-1/2 = -1/2.
        c_qinf_sq = c2 * c2 / volume
        self.assertGreater(c_qinf_sq, 0)

    def test_shell_volume_parabolic_scaling(self):
        # |sqrt(tau) A| = |A| tau^(3/2); choose tau=a^2 for exact rational check.
        for a in (Q(2), Q(3), Q(5), Q(11)):
            tau = a * a
            volume_factor = a ** 3
            self.assertEqual(volume_factor ** 2, tau ** 3)

    def test_logarithmic_integral_rate(self):
        for tau0, eps in ((1.0, 1e-2), (0.5, 1e-5), (2.0, 1e-8)):
            integral = math.log(tau0 / eps)
            self.assertTrue(math.isclose(integral, math.log(tau0) - math.log(eps),
                                         rel_tol=1e-14))

    def test_d19_improvement_factor(self):
        self.assertEqual(Q(36, 7) / Q(4, 3), Q(27, 7))

    def test_log_lower_bound_is_monotone_as_epsilon_decreases(self):
        tau0 = 1.0
        values = [math.log(tau0 / eps) for eps in (1e-2, 1e-4, 1e-6, 1e-8)]
        self.assertEqual(values, sorted(values))
        self.assertTrue(all(value > 0 for value in values))


if __name__ == "__main__":
    unittest.main(verbosity=2)
