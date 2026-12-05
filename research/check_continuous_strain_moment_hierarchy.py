#!/usr/bin/env python3
"""Exact-rational checks for p=2,3,4 strain-excess inequalities."""
from fractions import Fraction as F


def moment_lower_bound(a: F, b: F, p: int, delta: F) -> F:
    """p(p-1) times the integrated threshold lower bound."""
    if a <= 0 or b <= 0 or p < 2 or delta <= 0:
        raise ValueError("require a,b,delta>0 and integer p>=2")
    return p * a * delta ** (p - 1) - (p - 1) * b * delta**p


def pointwise_coefficient_squared(p: int) -> F:
    """Exact square of C_p = 4/(p+2) * (2p/(3(p+2)))^(p/2)."""
    if p < 2:
        raise ValueError("p must be >=2")
    return F(16, (p + 2) ** 2) * F(2 * p, 3 * (p + 2)) ** p


def main() -> None:
    for p in (2, 3, 4):
        for a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                     (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
            delta = a / b
            optimum = moment_lower_bound(a, b, p, delta)
            assert optimum == a**p / b ** (p - 1)
            for factor in (F(1, 4), F(1, 2), F(3, 4),
                           F(5, 4), F(2), F(4)):
                assert moment_lower_bound(a, b, p, delta * factor) <= optimum

        theta = F(3 * p, 2 * (p + 2))
        x_power = F(4 - p, 2)
        y_power = F(3 * p, 2)
        assert F(1, p + 2) == (1 - theta) / 2 + theta / 6
        assert x_power + y_power == p + 2
        assert x_power == (p + 2) * (1 - theta)
        assert y_power == (p + 2) * theta

    assert pointwise_coefficient_squared(2) == F(1, 9)
    assert pointwise_coefficient_squared(3) == F(128, 3125)
    assert pointwise_coefficient_squared(4) == F(1024, 59049)
    # C_4 = 32/243, so C_4^2 = 1024/59049.
    print("PASS: moment optimization, Sobolev interpolation, and sharp split coefficient")


if __name__ == "__main__":
    main()
