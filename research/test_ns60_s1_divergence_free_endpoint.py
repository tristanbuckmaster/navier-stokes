"""Optimisation-safe exact-rational tests for NS-60-S1.

No Python assert statements are used: unittest checks remain active under -O/-OO.
"""
from fractions import Fraction as F
import unittest


class DivergenceFreeEndpointTests(unittest.TestCase):
    def test_curl_witness_is_divergence_free(self):
        # Y=a.omega, B_r=2Y, B_T=(1-delta) grad_S Y.
        # div(r^(-1-delta) B) has coefficient
        # (1-delta) B_r + div_S B_T, with Delta_S Y=-2Y.
        for delta in (F(1, 4), F(1), F(7, 4), F(2), F(3)):
            radial = (1 - delta) * 2
            tangential = -2 * (1 - delta)
            self.assertEqual(radial + tangential, F(0))

    def test_witness_angular_moments_and_endpoint(self):
        # Normalize the common factor 8*pi/3: c=1, b=2-delta.
        for delta in (F(1, 4), F(1), F(7, 4), F(2), F(9, 4), F(3)):
            c = F(1)
            b = 2 - delta
            self.assertEqual(b, (2 - delta) * c)
            if delta == 2:
                self.assertEqual(b, F(0))
                self.assertNotEqual(c, F(0))
            elif delta < 2:
                self.assertNotEqual(b, F(0))

    def test_raw_polar_formula_reduces_to_divergence_free_formula(self):
        c = F(7, 5)
        r0 = F(1)
        radius = F(4)
        for delta in (F(1), F(3)):
            b = (2 - delta) * c
            raw = (
                delta / (2 * (2 - delta)) * radius ** (2 - delta) * b
                - r0 ** (2 - delta) / (2 - delta) * b
            )
            reduced = (
                delta / 2 * radius ** (2 - delta) * c
                - r0 ** (2 - delta) * c
            )
            self.assertEqual(raw, reduced)

    def test_subcritical_witness_remainder_grows(self):
        delta = F(1)
        c = F(7, 5)
        r0 = F(1)

        def remainder(radius):
            return delta / 2 * radius ** (2 - delta) * c - r0 ** (2 - delta) * c

        self.assertGreater(remainder(F(8)), remainder(F(4)))

    def test_supercritical_remainder_converges_to_finite_limit(self):
        delta = F(3)
        c = F(7, 5)
        r0 = F(1)
        limit = -r0 ** (2 - delta) * c

        def error(radius):
            return abs(delta / 2 * radius ** (2 - delta) * c)

        self.assertLess(error(F(8)), error(F(4)))
        self.assertEqual(limit, -c)

    def test_critical_homogeneous_endpoint_is_finite_and_zero(self):
        delta = F(2)
        c = F(7, 5)
        r0 = F(1)
        radius = F(8)
        b = F(0)
        raw_volume = (radius ** 0) * b
        outer_sphere = F(1, 2) * (radius ** 0) * b
        reduced = delta / 2 * radius ** 0 * c - r0 ** 0 * c
        self.assertEqual(raw_volume, F(0))
        self.assertEqual(outer_sphere, F(0))
        self.assertEqual(reduced, F(0))

    def test_general_radial_moment_identity_at_degree_minus_three(self):
        # c_E(r)=c*r^-3; then b_E(r)=3c_E+r*c_E'=0.
        c = F(7, 5)
        radius = F(4)
        r0 = F(1)
        c_r = c / radius ** 3
        r_c_prime = -3 * c / radius ** 3
        b_r = 3 * c_r + r_c_prime
        g = -F(1, 2) * radius ** 3 * (c_r + r_c_prime) - r0 ** 3 * c
        self.assertEqual(b_r, F(0))
        self.assertEqual(g, F(0))

    def test_full_ball_endpoint_can_retain_nonzero_core_constant(self):
        c = F(7, 5)
        radius = F(4)
        c_r = c / radius ** 3
        r_c_prime = -3 * c / radius ** 3
        full_ball = -F(1, 2) * radius ** 3 * (c_r + r_c_prime)
        self.assertEqual(full_ball, c)
        self.assertNotEqual(full_ball, F(0))

    def test_positive_delta_witness_is_in_unweighted_energy_class(self):
        # Radial exponents must be below -1 for integrability at infinity.
        for delta in (F(1, 4), F(1), F(7, 4), F(2)):
            l6_exponent = -4 - 6 * delta
            grad_l2_exponent = -2 - 2 * delta
            self.assertLess(l6_exponent, -1)
            self.assertLess(grad_l2_exponent, -1)


if __name__ == "__main__":
    unittest.main()
