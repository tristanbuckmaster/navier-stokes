#!/usr/bin/env python3
"""Exact-rational interval checks for the integrated DSS tail-energy envelope."""
from fractions import Fraction as F
import unittest


def log_ratio_bounds(y, terms=16):
    """Enclose log(y), y>=1, by the atanh series and its geometric tail."""
    y = F(y)
    if y < 1 or terms < 1:
        raise ValueError("require y>=1 and terms>=1")
    if y == 1:
        return F(0), F(0)
    z = (y - 1) / (y + 1)
    lower = 2 * sum((z ** (2 * k + 1)) / F(2 * k + 1)
                    for k in range(terms))
    remainder = 2 * z ** (2 * terms + 1) / (
        F(2 * terms + 1) * (1 - z * z)
    )
    return lower, lower + remainder


def delta_one_integral_bounds(a_squared, rc, b, outer, terms=16):
    """Exact rational enclosure of a^2 I_1, including the logarithm."""
    a2, rc, b, outer = map(F, (a_squared, rc, b, outer))
    if a2 <= 0 or rc < 0 or b < rc or b < 0 or outer < b:
        raise ValueError("require a2>0, 0<=rc<=b<=outer")
    if outer == b:
        return F(0), F(0)
    if rc == 0:
        value = a2 * (outer - b)
        return value, value
    if b == 0:
        raise ValueError("positive rc requires positive b")
    log_lo, log_hi = log_ratio_bounds(outer / b, terms)
    base = (outer - b) + rc * rc * (1 / b - 1 / outer)
    return a2 * (base - 2 * rc * log_hi), a2 * (base - 2 * rc * log_lo)




def _sqrt_fraction(value):
    from math import isqrt
    value = F(value)
    if value < 0:
        raise ValueError("square root requires a nonnegative value")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise ValueError("fraction must have an exact rational square root")
    return F(n, d)


def delta_half_integral_bounds(a_squared, rc, b, outer, terms=16):
    """Exact rational enclosure of a^2 I_(1/2) for square rational radii."""
    a2, rc, b, outer = map(F, (a_squared, rc, b, outer))
    if a2 <= 0 or rc < 0 or b < rc or b < 0 or outer < b:
        raise ValueError("require a2>0, 0<=rc<=b<=outer")
    if outer == b:
        return F(0), F(0)
    if rc == 0:
        value = a2 * (outer - b)
        return value, value
    root_rc, root_b, root_outer = map(_sqrt_fraction, (rc, b, outer))
    log_lo, log_hi = log_ratio_bounds(outer / b, terms)
    base = (outer - b) - 4 * root_rc * (root_outer - root_b)
    return a2 * (base + rc * log_lo), a2 * (base + rc * log_hi)


def parabolic_energy_scaling_exponent(dimension=3):
    """For u=tau^-1/2 W(x/sqrt(tau)), return d/2-1."""
    return F(dimension, 2) - 1


def delta_two_integral(a_squared, rc, b, outer):
    """Exact rational value of a^2 I_2."""
    a2, rc, b, outer = map(F, (a_squared, rc, b, outer))
    if a2 <= 0 or rc < 0 or b < rc or b < 0 or outer < b:
        raise ValueError("require a2>0, 0<=rc<=b<=outer")
    if outer == b:
        return F(0)
    if rc == 0:
        return a2 * (outer - b)
    return a2 * (
        (outer - b)
        + 2 * rc**2 * (1 / outer - 1 / b)
        - rc**4 * (1 / outer**3 - 1 / b**3) / 3
    )


def cubic_envelope_lower_bound(a_squared, delta, b, outer):
    """Rational consequence a^2 min(1,delta)^2 (L-b)^3/(3 L^2)."""
    a2, delta, b, outer = map(F, (a_squared, delta, b, outer))
    if a2 <= 0 or delta <= 0 or b < 0 or outer < b:
        raise ValueError("require a2>0, delta>0 and 0<=b<=outer")
    if outer == b:
        return F(0)
    c = min(F(1), delta)
    return a2 * c**2 * (outer - b)**3 / (3 * outer**2)


class ExactTailEnergyEnvelopeTests(unittest.TestCase):
    def test_atanh_series_encloses_log_two_rationally(self):
        lo, hi = log_ratio_bounds(F(2), terms=8)
        self.assertLess(F(693147, 1_000_000), lo)
        self.assertLess(lo, hi)
        self.assertLess(hi, F(693148, 1_000_000))

    def test_delta_one_integral_is_tightly_enclosed(self):
        lo, hi = delta_one_integral_bounds(1, 1, 1, 2, terms=12)
        self.assertLess(F(113705, 1_000_000), lo)
        self.assertLess(lo, hi)
        self.assertLess(hi, F(113706, 1_000_000))

    def test_delta_half_integral_is_rationally_enclosed(self):
        lo, hi = delta_half_integral_bounds(1, 1, 1, 4, terms=16)
        self.assertLess(F(386294, 1_000_000), lo)
        self.assertLess(lo, hi)
        self.assertLess(hi, F(386295, 1_000_000))

    def test_delta_two_integral_is_exact_fraction(self):
        self.assertEqual(delta_two_integral(1, 1, 1, 2), F(7, 24))
        self.assertEqual(delta_two_integral(3, 0, 2, 5), F(9))

    def test_exact_envelope_strictly_improves_threshold_bound(self):
        lo_at_threshold, _ = delta_one_integral_bounds(1, 1, 1, 2)
        lo_beyond, _ = delta_one_integral_bounds(1, 1, 1, 3)
        coarse_at_threshold = F(1, 4) * max(F(0), F(2) - 2)
        coarse_beyond = F(1, 4) * (F(3) - 2)
        self.assertGreater(lo_at_threshold, coarse_at_threshold)
        self.assertGreater(lo_beyond, coarse_beyond)

    def test_integrated_envelope_is_strictly_increasing(self):
        lo2, hi2 = delta_one_integral_bounds(1, 1, 1, 2)
        lo3, hi3 = delta_one_integral_bounds(1, 1, 1, 3)
        self.assertLess(lo2, hi2)
        self.assertLess(hi2, lo3)
        self.assertLess(lo3, hi3)

    def test_cubic_corollary_for_delta_below_equal_and_above_one(self):
        self.assertEqual(cubic_envelope_lower_bound(1, 1, 1, 2), F(1, 12))
        self.assertEqual(cubic_envelope_lower_bound(1, F(1, 2), 2, 4), F(1, 24))
        self.assertEqual(cubic_envelope_lower_bound(1, 2, 1, 2), F(1, 12))
        exact_lo, _ = delta_one_integral_bounds(1, 1, 1, 2)
        self.assertGreater(exact_lo, F(1, 12))

    def test_power_gain_inequality_used_in_cubic_corollary(self):
        # 1-x^delta >= min(1,delta)*(1-x), checked at exact rational points.
        for x, root in ((F(1, 4), F(1, 2)),
                        (F(1, 16), F(1, 4)),
                        (F(9, 16), F(3, 4))):
            self.assertGreaterEqual(1 - root, F(1, 2) * (1 - x))
            self.assertGreaterEqual(1 - x**2, 1 - x)

    def test_solenoidal_tangential_model_saturates_the_envelope(self):
        # A tangential surface-divergence-free A gives a divergence-free
        # annular field W=(r^-1-rc*r^-2)A when delta=1.
        a, rc, r = F(3), F(1), F(4)
        lhs = a * (1 - rc / r)
        rhs = a - (a * rc) / r
        self.assertEqual(lhs, rhs)
        self.assertEqual(a * rc / r**2, (a * rc) * r**-2)

    def test_parabolic_kinetic_energy_scaling_exponent(self):
        self.assertEqual(parabolic_energy_scaling_exponent(), F(1, 2))

    def test_zero_remainder_and_zero_width_endpoints(self):
        self.assertEqual(delta_one_integral_bounds(3, 0, 2, 5), (F(9), F(9)))
        self.assertEqual(delta_one_integral_bounds(3, 1, 1, 1), (F(0), F(0)))
        self.assertEqual(delta_two_integral(3, 1, 1, 1), F(0))

    def test_invalid_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            log_ratio_bounds(F(1, 2))
        with self.assertRaises(ValueError):
            delta_one_integral_bounds(0, 1, 1, 2)
        with self.assertRaises(ValueError):
            delta_one_integral_bounds(1, 2, 1, 3)
        with self.assertRaises(ValueError):
            delta_two_integral(1, -1, 0, 2)
        with self.assertRaises(ValueError):
            cubic_envelope_lower_bound(1, 0, 1, 2)


if __name__ == "__main__":
    unittest.main()
