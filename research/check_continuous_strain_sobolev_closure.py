#!/usr/bin/env python3
"""Exact exponent audit for the continuous strain-excess Sobolev closure."""
from fractions import Fraction as F


def exponents(m: F) -> tuple[F, F, F]:
    p = m + 2
    theta = (4 - m) / (2 * p)
    assert F(1, p) == theta / 2 + (1 - theta) / 6
    l2_power = theta * p
    l6_power = (1 - theta) * p
    assert l2_power == (4 - m) / 2
    assert l6_power == 3 * m / 2
    return theta, l2_power, l6_power


def main() -> None:
    for m in (F(2), F(5, 2), F(3), F(7, 2), F(4)):
        theta, a, b = exponents(m)
        assert theta >= 0
        assert a >= 0
        assert b > 0
    assert exponents(F(2))[1:] == (F(1), F(3))
    assert exponents(F(3))[1:] == (F(1, 2), F(9, 2))
    assert exponents(F(4))[1:] == (F(0), F(6))
    print("PASS: exact L2-L6 interpolation exponents for m=2, 5/2, 3, 7/2, 4")


if __name__ == "__main__":
    main()
