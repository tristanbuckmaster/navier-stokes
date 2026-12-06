"""Exact algebra/scaling regression for the DSS quantitative vorticity floor.

These tests do not verify PDE estimates, imported theorems, profile existence,
or the external computer-assisted certificate.
"""
from fractions import Fraction as Q
import math
import unittest


class QuantitativeFixedShellVorticityFloorTests(unittest.TestCase):
    def test_bp_period_conversion_and_gamma_chain(self):
        S, E, Cw = Q(7, 5), Q(101), Q(3, 2)
        L = S / 2
        gamma_bp = S / E
        gamma3 = 2 * gamma_bp
        gamma2 = gamma3 / Cw
        gamma_omega = Q(4, 3) * gamma2
        self.assertEqual(gamma_bp / L, Q(2) / E)
        self.assertEqual(gamma3, 2 * S / E)
        self.assertEqual(gamma_omega, Q(8, 3) * S / (Cw * E))

    def test_spherical_spectral_gap_polynomial(self):
        for lam in (Q(2), Q(6), Q(12), Q(20), Q(42)):
            for x in (Q(0), Q(1, 16), Q(1, 3), Q(1), Q(9), Q(100)):
                polynomial = (
                    (3 * lam + 2) * (lam - 2)
                    + (6 * lam - 1) * x
                    + 3 * x * x
                )
                ratio = ((lam + x) ** 2 + x) / (lam + 1 + x)
                self.assertGreaterEqual(polynomial, 0)
                self.assertGreaterEqual(ratio, Q(4, 3))
                self.assertGreaterEqual(lam + x, 2)

    def test_divergence_form_kernel_powers(self):
        # rho^2/(1+rho)^2 <= 1, hence the interior tensor L1 mass is O(R).
        for R in (Q(2), Q(7), Q(31), Q(1000)):
            interior_mass_bound = R / 2
            inner_projected_bound = R ** -4 * interior_mass_bound
            self.assertLessEqual(inner_projected_bound, R ** -3 / 2)
            # Integral_(2R)^infinity rho^-4 d rho = 1/(24 R^3).
            exterior = Q(1, 3) * (2 * R) ** -3
            self.assertEqual(exterior, Q(1, 24) * R ** -3)

    def test_characteristic_tail_integral(self):
        # r(s+h)^-2 = r(s)^-2 exp(-h), whose integral on [0,infinity) is r(s)^-2.
        for r in (1.0, 1.5, 11.0, 100.0):
            for H in (1.0, 3.0, 8.0):
                finite_integral = r ** -2 * (1.0 - math.exp(-H))
                tail = r ** -2 * math.exp(-H)
                self.assertTrue(math.isclose(finite_integral + tail, r ** -2, rel_tol=1e-14))

    def test_c1_interpolation_exponents(self):
        # ||e||_inf=O(r^-2), ||D^2 e||_inf=O(1), h=r^-1 => ||De||=O(r^-1).
        for r in (Q(2), Q(5), Q(17), Q(100)):
            e_bound, h = r ** -2, r ** -1
            derivative_bound = e_bound / h + h
            self.assertEqual(derivative_bound, 2 * r ** -1)
            self.assertEqual(r ** -1 * e_bound, r ** -3)
            self.assertEqual(r ** -2 * derivative_bound, 2 * r ** -3)

    def test_fixed_shell_radius_condition(self):
        for m in (Q(1, 7), Q(3, 11), Q(5, 13)):
            for c in (Q(2), Q(9), Q(31)):
                R0 = 2 * c / m
                self.assertLessEqual(c / R0, m / 2)

    def test_curl_shell_similarity_scaling(self):
        # curl_z(R W(R z))=R^2 curl_y W(R z), and dz=R^-3 dy.
        for R in (Q(2), Q(5), Q(19)):
            physical_shell_norm_sq = Q(3, 7) * R ** -1
            rescaled_norm_sq = R * physical_shell_norm_sq
            self.assertEqual(rescaled_norm_sq, Q(3, 7))

    def test_physical_vorticity_and_critical_line_exponents(self):
        for q in (Q(2), Q(3), Q(4), Q(6), Q(12)):
            p = Q(2) / (2 - Q(3) / q)
            lq_decay_exponent = 1 - Q(3, 2) / q
            self.assertEqual(p * lq_decay_exponent, 1)
        # The q=infinity endpoint is p=1 and has tau^-1 vorticity growth.
        p_inf, decay_inf = Q(1), Q(1)
        self.assertEqual(p_inf * decay_inf, Q(1))

    def test_bp_to_vorticity_floor_factor(self):
        S, Cw, E = Q(3, 2), Q(4), Q(13)
        gamma_omega_floor = Q(8, 3) * S / (Cw * E)
        self.assertGreater(gamma_omega_floor, 0)
        self.assertEqual(gamma_omega_floor, Q(1, 13))

    def test_physical_shell_volume_and_l2_to_linf_scaling(self):
        # Choose tau=a^4 so tau^(3/2)=a^6 and tau^(-1/4)=a^-1 exactly.
        for a in (Q(2), Q(3), Q(5), Q(11)):
            tau = a ** 4
            volume_scale = a ** 6
            l2_scale = a ** -1
            linf_lower_scale = l2_scale / (a ** 3)
            self.assertEqual(volume_scale, a ** 6)
            self.assertEqual(l2_scale, Q(1, a))
            self.assertEqual(linf_lower_scale, Q(1, a ** 4))


if __name__ == "__main__":
    unittest.main(verbosity=2)
