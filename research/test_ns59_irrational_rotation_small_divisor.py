#!/usr/bin/env python3
"""Regression checks for irrational rotation small divisors."""
from decimal import Decimal, localcontext
import unittest


def golden_ratio_small_divisor(m: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = 90
        rho = (Decimal(5).sqrt() - 1) / 2
        x = Decimal(m) * rho
        n = int(x.to_integral_value(rounding='ROUND_HALF_EVEN'))
        return abs(x - Decimal(n))


def verify():
    # Exact algebraic-norm nonvanishing for every integer n in [0,m].
    # The proof uses irrationality of sqrt(5) to extend this to all m.
    for m in range(1, 2000):
        for n in range(m + 1):
            assert n*n + m*n - m*m != 0

    # High-precision finite-scale checks of the golden-ratio lower bound.
    with localcontext() as ctx:
        ctx.prec = 80
        for m in range(1, 2000):
            d = golden_ratio_small_divisor(m)
            assert d >= Decimal(1) / (Decimal(3) * Decimal(m)) - Decimal('1e-75')

        # Dirichlet's finite-scale upper bound for a representative range.
        rho = (Decimal(5).sqrt() - 1) / 2
        for ell in range(1, 400):
            d = min(abs(Decimal(m)*rho - (Decimal(m)*rho).to_integral_value(rounding='ROUND_HALF_EVEN')) for m in range(1, ell+1))
            assert d <= Decimal(1) / Decimal(ell + 1) + Decimal('1e-70')

        # For badly approximable rho, the sigma=0 multiplier stays bounded.
        # For sigma=1/4, compute the actual pressure-value multiplier and
        # verify its lower growth bound from Dirichlet's D_l <= 1/(l+1).
        for ell in (20, 50, 100, 200, 300):
            d = min(golden_ratio_small_divisor(m) for m in range(1, ell+1))
            assert Decimal(1) / (Decimal(3) * Decimal(ell)) <= d + Decimal('1e-75')
            x = Decimal(ell * (ell + 1))
            a = Decimal(2 * ell + 1)
            c0 = Decimal(1) / (d * (a*a + d*d).sqrt())
            assert c0 <= Decimal('1.5')
            sigma = Decimal('0.25')
            cpos = (1 + x) ** (sigma / 2) / (d * (a*a + d*d).sqrt())
            assert cpos >= (Decimal(ell) ** sigma) / Decimal(3)

    print('PASS: exact algebraic norm is nonzero on tested integer ranges')
    print('PASS: golden-ratio small-divisor lower bound >= 1/(3m)')
    print('PASS: Dirichlet finite-scale upper bound')
    print('PASS: golden-ratio H^s->H^s multiplier remains bounded in tested degrees')
    print('PASS: positive-gain pressure-value multiplier grows at least like ell^(1/4)')
    print('Scope: analytic all-scale criterion is proved in the accompanying note')


class IrrationalRotationSmallDivisorTests(unittest.TestCase):
    def test_golden_ratio_and_dirichlet_regressions(self):
        verify()


if __name__ == '__main__':
    unittest.main()
