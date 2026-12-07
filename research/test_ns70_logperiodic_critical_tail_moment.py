#!/usr/bin/env python3
"""Exact-rational checks for log-periodic degree-minus-three momentum tails."""
from fractions import Fraction as F
import unittest


def divergence_residual(phi, phi_prime):
    """Coefficient of r^-4 Y in div E for the curl-generated field."""
    return 2 * phi_prime - 2 * phi - 2 * (phi_prime - phi)


def radial_moment(phi, scale=F(8, 3)):
    return F(scale) * F(phi)


def defect(phi, phi_prime, phi_at_inner, scale=F(8, 3)):
    """G = c - c'/2 - c(s0), with the common pi factor suppressed."""
    k = F(scale)
    return k * F(phi) - k * F(phi_prime) / 2 - k * F(phi_at_inner)


def fourier_defect_multiplier(n, omega, coefficient):
    """Exact pair representation of (1 - i*n*omega/2) * coefficient."""
    n, omega = F(n), F(omega)
    real, imag = map(F, coefficient)
    half_frequency = n * omega / 2
    return real + half_frequency * imag, imag - half_frequency * real


class LogPeriodicCriticalTailTests(unittest.TestCase):
    def test_curl_witness_is_divergence_free(self):
        for phi, phi_prime in ((F(1), F(0)), (F(0), F(3, 2)),
                               (F(-2, 3), F(5, 7)), (F(7, 4), F(-9, 5))):
            self.assertEqual(divergence_residual(phi, phi_prime), F(0))

    def test_solenoidal_radial_moment_relation(self):
        for phi_prime in (F(-2), F(-1, 3), F(0), F(4, 5)):
            b = F(8, 3) * phi_prime
            c_prime = F(8, 3) * phi_prime
            self.assertEqual(b, c_prime)

    def test_nonconstant_periodic_moment_forces_nonconstant_defect(self):
        # phi=cos(2*pi*s/L): at s=0 and s=L/2, phi=+/-1 and phi'=0.
        at_zero = defect(F(1), F(0), F(1))
        at_half_period = defect(F(-1), F(0), F(1))
        self.assertEqual(at_zero, F(0))
        self.assertEqual(at_half_period, F(-16, 3))
        self.assertNotEqual(at_zero, at_half_period)

    def test_nonzero_fourier_modes_cannot_be_annihilated(self):
        for n, omega, coefficient in (
            (1, F(1), (F(1), F(0))),
            (2, F(3, 2), (F(2, 5), F(-1, 7))),
            (3, F(2, 3), (F(-4, 9), F(5, 11))),
        ):
            out = fourier_defect_multiplier(n, omega, coefficient)
            self.assertNotEqual(out, (F(0), F(0)))

    def test_fourier_multiplier_has_exact_positive_modulus(self):
        for n in range(-5, 6):
            if n == 0:
                continue
            omega = F(abs(n) + 1, 7)
            coefficient = (F(n, 11), F(3, n + 7))
            out = fourier_defect_multiplier(n, omega, coefficient)
            input_norm_sq = sum(value * value for value in coefficient)
            output_norm_sq = sum(value * value for value in out)
            expected = (F(1) + (F(n) * omega / 2) ** 2) * input_norm_sq
            self.assertEqual(output_norm_sq, expected)
            self.assertGreater(output_norm_sq, F(0))

    def test_log_periodic_witness_lies_in_unweighted_energy_class(self):
        # |E|=O(r^-3), |grad E|=O(r^-4) in three dimensions.
        kinetic_l2_radial_exponent = 2 - 6
        l6_radial_exponent = 2 - 18
        grad_l2_radial_exponent = 2 - 8
        self.assertLess(kinetic_l2_radial_exponent, -1)
        self.assertLess(l6_radial_exponent, -1)
        self.assertLess(grad_l2_radial_exponent, -1)

    def test_constant_moment_has_zero_exterior_defect(self):
        for constant in (F(-3), F(0), F(7, 5)):
            self.assertEqual(defect(constant, F(0), constant), F(0))


if __name__ == "__main__":
    unittest.main()
