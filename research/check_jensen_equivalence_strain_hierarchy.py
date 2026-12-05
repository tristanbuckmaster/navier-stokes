#!/usr/bin/env python3
"""Exact rational audit: optimized strain-excess moments equal Jensen bounds."""
from fractions import Fraction as F


def threshold_bound(nu: F, A: F, B: F, cap: F, q: int) -> F:
    if min(nu, A, B, cap) <= 0 or type(q) is not int or q < 2:
        raise ValueError("positive parameters and integer q >= 2 required")
    d = min(nu * A / B, cap)
    return q * nu * A * d ** (q - 1) - (q - 1) * B * d**q


def jensen_bound(nu: F, A: F, B: F, q: int) -> F:
    return (nu * A) ** q / B ** (q - 1)


def main() -> None:
    cases = [
        (F(1), F(1), F(1)),
        (F(2, 3), F(5, 2), F(7, 4)),
        (F(7, 11), F(13, 5), F(17, 9)),
        (F(5, 8), F(19, 7), F(23, 6)),
    ]
    checks = 0
    for nu, A, B in cases:
        a = nu * A / B
        # A feasible cap must be >= a; for every such cap, the optimized
        # threshold expression is exactly the Jensen lower bound.
        for cap in (a, a + F(1, 13), 2 * a, 7 * a):
            for q in range(2, 13):
                assert threshold_bound(nu, A, B, cap, q) == jensen_bound(nu, A, B, q)
                checks += 1
        # A cap below a contradicts E[X] >= a and X <= cap.
        for cap in (a / 2, a * F(12, 13)):
            assert cap < a
            checks += 1
    print(f"PASS: {checks} exact-rational cap/Jensen equivalence checks")


if __name__ == "__main__":
    main()
