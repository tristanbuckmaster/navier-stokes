#!/usr/bin/env python3
"""Exact scaling and reach-threshold regressions for the DSS pressure lemma."""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt
import unittest


def sqrt_fraction(value: Fraction) -> Fraction:
    n = isqrt(value.numerator)
    d = isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise ValueError("fraction must have an exact rational square root")
    return Fraction(n, d)


def reach_ratio(k: int, beta: Fraction) -> Fraction:
    """sqrt(tau) * tau**(-beta), with tau = 2**(-8k)."""
    exponent = 8 * k * beta
    if exponent.denominator != 1:
        raise ValueError("chosen beta and k must give an integer binary exponent")
    tau = Fraction(1, 2 ** (8 * k))
    y_radius = Fraction(2 ** exponent.numerator, 1)
    return sqrt_fraction(tau) * y_radius


class PressureMatchingTests(unittest.TestCase):
    def test_period_average_cancels_radial_energy_exactly(self):
        for radial_energy in map(Fraction, ("0", "1/3", "2", "17/5")):
            for tangential_energy in map(Fraction, ("1/7", "1", "9/2")):
                averaged_bracket = (
                    Fraction(1, 2) * (2 * radial_energy - tangential_energy)
                    - radial_energy
                )
                self.assertEqual(averaged_bracket, -tangential_energy / 2)

    def test_exact_similarity_scaling_of_inverse_square_monopole(self):
        tau = Fraction(1, 256)
        sqrt_tau = sqrt_fraction(tau)
        physical_radius = Fraction(5, 7)
        dilation = Fraction(2, 1)
        similarity_radius = physical_radius / sqrt_tau

        # q(rho)=rho^-2 and p(r)=tau^-1 q(r/sqrt(tau))=r^-2.
        for r in (physical_radius, dilation * physical_radius):
            rho = r / sqrt_tau
            q_mean = Fraction(1, 1) / (rho * rho)
            p_mean = q_mean / tau
            self.assertEqual(p_mean, Fraction(1, 1) / (r * r))

        physical_norm = (
            dilation * physical_radius - physical_radius
        ) / physical_radius
        similarity_norm = (
            dilation * similarity_radius - similarity_radius
        ) / similarity_radius
        self.assertEqual(physical_norm, dilation - 1)
        self.assertEqual(similarity_norm, dilation - 1)
        self.assertEqual(physical_norm, similarity_norm)

    def test_half_power_is_the_exact_physical_reach_threshold(self):
        beta_below = Fraction(3, 8)
        beta_critical = Fraction(1, 2)
        beta_above = Fraction(5, 8)
        for k in range(1, 9):
            self.assertEqual(reach_ratio(k, beta_below), Fraction(1, 2**k))
            self.assertEqual(reach_ratio(k, beta_critical), Fraction(1, 1))
            self.assertEqual(reach_ratio(k, beta_above), Fraction(2**k, 1))

    def test_exponential_annulus_weight_dominates_one_period_mass(self):
        # Integral_0^L exp(s) ds = exp(L)-1 >= L.
        with localcontext() as context:
            context.prec = 60
            for length in map(Decimal, ("0.125", "0.5", "1", "2", "4")):
                self.assertGreaterEqual(length.exp() - 1, length)

    def test_outer_transition_radius_constant(self):
        with localcontext() as context:
            context.prec = 60
            pi = Decimal(
                "3.14159265358979323846264338327950288419716939937510"
            )
            length = Decimal("1")
            alpha = Decimal("0.2")
            energy = Decimal("3")
            coefficient = (length + Decimal("0.5")) / pi
            threshold = (
                Decimal("2") * coefficient * energy / (length * alpha)
            )
            pressure_error_floor = (
                length * alpha - coefficient * energy / threshold
            )
            self.assertLess(
                abs(pressure_error_floor - length * alpha / Decimal("2")),
                Decimal("1e-50"),
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
