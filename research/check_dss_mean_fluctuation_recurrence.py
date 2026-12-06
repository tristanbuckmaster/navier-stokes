#!/usr/bin/env python3
"""Exact-rational regression checks; not a PDE or blow-up proof."""
from fractions import Fraction as Q


def mean_defect(T: Q) -> Q:
    assert T > 0
    return T / (T + 2)


def fluctuation_defect(T: Q, kappa: Q) -> Q:
    assert T > 0 and kappa > 0
    return 1 - 1 / ((1 + T / 2) * (1 + kappa * T / (T + 1)))


def main() -> None:
    periods = (Q(1, 1000), Q(1, 100), Q(1, 4), Q(1), Q(3), Q(10))
    kappas = (Q(1, 10000), Q(1, 100), Q(1, 2), Q(1), Q(10), Q(100))
    for T in periods:
        a = mean_defect(T)
        for k in kappas:
            b = fluctuation_defect(T, k)
            assert 0 < a < b < 1
            for m2, v2 in ((Q(0), Q(1)), (Q(1), Q(0)), (Q(1, 7), Q(11, 13))):
                assert a*a*m2 + b*b*v2 >= a*a*(m2 + v2)
    for T in (Q(1, 100), Q(1, 4), Q(1), Q(10)):
        assert 1 - 1/(1 + T/2) == mean_defect(T)
    for a in (Q(1, 2), Q(2, 3), Q(9, 10)):
        assert 1 + a*a > (1-a)**2  # exact quarter-turn mean witness
    print("PASS: componentwise rational recurrence bounds")
    print("PASS: zero-gap limit and rotation-sensitive mean witness")
    print("SCOPE: smooth fixed-cell periodic pullback only")
    print("LIMIT: no R3 bridge, profile existence, or blow-up theorem")


if __name__ == "__main__":
    main()
