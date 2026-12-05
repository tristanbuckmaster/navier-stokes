#!/usr/bin/env python3
"""Exact-rational checks for the all-orders strain-excess moment hierarchy."""
from fractions import Fraction as F
from math import factorial


def optimized_lower_bound(m: int, nu_a: F, b: F) -> F:
    delta = nu_a / b
    return m * nu_a * delta ** (m - 1) - (m - 1) * b * delta ** m


def main() -> None:
    for m in range(2, 17):
        # Integral_0^y s^(m-2)(y-s) ds = y^m/[m(m-1)].
        # Dividing by Gamma(m-1) gives y^m/Gamma(m+1).
        assert F(1, (m - 1) * m * factorial(m - 2)) == F(1, factorial(m))
        nu_a = F(7, 5)
        b = F(9, 4)
        delta = nu_a / b
        value = optimized_lower_bound(m, nu_a, b)
        target = nu_a ** m / b ** (m - 1)
        assert value == target, (m, value, target)
        # The derivative changes sign at delta=nu_a/b.
        for multiple in (F(1, 2), F(3, 2), F(2)):
            d = delta * multiple
            candidate = m * nu_a * d ** (m - 1) - (m - 1) * b * d ** m
            assert candidate <= target, (m, multiple, candidate, target)
    print("PASS: all-orders threshold integral coefficients and exact optimizer, m=2..16")


if __name__ == "__main__":
    main()
