"""Exact regression for partial-order Arb balls and interval-product hulls.

The partial-order model uses Arb's definite comparison convention: a < b
only when every point in a is below every point in b. It is not a full Arb
implementation; the endpoint/hull calculation is checked by the repository's
exact-rational reference adapter.
"""
from fractions import Fraction
import random
import unittest

from exact_rational_interval import RationalInterval, arb_interval_product_hull


class DyadicEndpoint:
    def __init__(self, mantissa: int, exponent: int):
        self.mantissa = mantissa
        self.exponent = exponent

    def is_exact(self):
        return True

    def man_exp(self):
        return self.mantissa, self.exponent


class ArbEndpointBall:
    def __init__(self, lower: DyadicEndpoint, upper: DyadicEndpoint):
        self._lower = lower
        self._upper = upper

    def lower(self):
        return self._lower

    def upper(self):
        return self._upper


def _dyadic_endpoint(value: Fraction) -> DyadicEndpoint:
    denominator = value.denominator
    if denominator & (denominator - 1):
        raise ValueError("test endpoints must be dyadic")
    exponent = -(denominator.bit_length() - 1)
    return DyadicEndpoint(value.numerator, exponent)


def _arb_endpoint_ball(lower: Fraction, upper: Fraction) -> ArbEndpointBall:
    if lower > upper:
        raise ValueError("reversed test interval")
    return ArbEndpointBall(_dyadic_endpoint(lower), _dyadic_endpoint(upper))


def _endpoint_value(endpoint: DyadicEndpoint) -> Fraction:
    mantissa, exponent = endpoint.man_exp()
    if exponent >= 0:
        return Fraction(mantissa * (1 << exponent), 1)
    return Fraction(mantissa, 1 << -exponent)


class PartialOrderBall:
    """Small exact model of Arb's definite (not total) interval ordering."""

    def __init__(self, lower: Fraction, upper: Fraction):
        if lower > upper:
            raise ValueError("reversed interval")
        self.lo = Fraction(lower)
        self.hi = Fraction(upper)

    def __lt__(self, other):
        return self.hi < other.lo

    def __gt__(self, other):
        return self.lo > other.hi

    def __mul__(self, other):
        candidates = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return PartialOrderBall(min(candidates), max(candidates))


def _as_partial_order_ball(ball: ArbEndpointBall) -> PartialOrderBall:
    return PartialOrderBall(
        _endpoint_value(ball.lower()),
        _endpoint_value(ball.upper()),
    )


class ArbPartialOrderHullRegressionTests(unittest.TestCase):
    def test_overlapping_product_balls_break_python_min_max(self):
        # These four endpoint balls define A=[-9/8,-5/8] and
        # B=[7/8,11/8]. Their endpoint products are all overlapping.
        a_lo = _arb_endpoint_ball(Fraction(-9, 8), Fraction(-7, 8))
        a_hi = _arb_endpoint_ball(Fraction(-7, 8), Fraction(-5, 8))
        b_lo = _arb_endpoint_ball(Fraction(7, 8), Fraction(9, 8))
        b_hi = _arb_endpoint_ball(Fraction(9, 8), Fraction(11, 8))

        al, ah = _as_partial_order_ball(a_lo), _as_partial_order_ball(a_hi)
        bl, bh = _as_partial_order_ball(b_lo), _as_partial_order_ball(b_hi)
        products = [al * bl, al * bh, ah * bl, ah * bh]

        # Every candidate overlaps the first one, so definite comparisons
        # cannot order them. Python min/max consequently retain the first.
        for candidate in products[1:]:
            self.assertFalse(candidate < products[0])
            self.assertFalse(candidate > products[0])
        naive_lower = min(products)
        naive_upper = max(products)
        self.assertIs(naive_lower, products[0])
        self.assertIs(naive_upper, products[0])
        self.assertEqual(naive_lower.lo, Fraction(-81, 64))
        self.assertEqual(naive_upper.hi, Fraction(-49, 64))

        # The safe reference path converts outward endpoint bounds to exact
        # rationals before taking the product hull.
        safe = arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)
        self.assertEqual((safe.lo, safe.hi), (Fraction(-99, 64), Fraction(-35, 64)))
        self.assertLess(safe.lo, naive_lower.lo)
        self.assertGreater(safe.hi, naive_upper.hi)

    def test_exact_reference_hull_matches_random_dyadic_interval_products(self):
        rng = random.Random(20261206)
        epsilon = Fraction(1, 32)
        for _ in range(250):
            a0, a1 = sorted((Fraction(rng.randint(-32, 32), 8),
                             Fraction(rng.randint(-32, 32), 8)))
            b0, b1 = sorted((Fraction(rng.randint(-32, 32), 8),
                             Fraction(rng.randint(-32, 32), 8)))
            a_lo = _arb_endpoint_ball(a0 - epsilon, a0 + epsilon)
            a_hi = _arb_endpoint_ball(a1 - epsilon, a1 + epsilon)
            b_lo = _arb_endpoint_ball(b0 - epsilon, b0 + epsilon)
            b_hi = _arb_endpoint_ball(b1 - epsilon, b1 + epsilon)

            a = RationalInterval(a0 - epsilon, a1 + epsilon)
            b = RationalInterval(b0 - epsilon, b1 + epsilon)
            expected = a * b
            actual = arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)
            self.assertEqual((actual.lo, actual.hi), (expected.lo, expected.hi))


if __name__ == "__main__":
    unittest.main(verbosity=2)
