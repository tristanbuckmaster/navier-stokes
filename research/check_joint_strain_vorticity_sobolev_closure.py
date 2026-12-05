#!/usr/bin/env python3
"""Exact-rational checks for the joint strain-vorticity pointwise constant."""
from fractions import Fraction as F


def sharp_constant_squared(m: int) -> F:
    if type(m) is not int or m <= 0:
        raise ValueError("m must be a positive integer")
    return F(16, (m + 2) ** 2) * F(2 * m, 3 * (m + 2)) ** m


def separate_constant_squared(m: int) -> F:
    if type(m) is not int or m <= 0:
        raise ValueError("m must be a positive integer")
    return 4 * F(2, 3) ** m


def objective_squared(m: int, t: F) -> F:
    if type(m) is not int or m <= 0 or not F(0) <= t <= F(1):
        raise ValueError("require positive integer m and t in [0, 1]")
    return 4 * F(2, 3) ** m * t**m * (1 - t) ** 2


def main() -> None:
    # The exact optimizer is t = |S|^2/|G|^2 = m/(m+2).
    for m in range(2, 9):
        t_star = F(m, m + 2)
        sharp_sq = sharp_constant_squared(m)
        old_sq = separate_constant_squared(m)
        ratio_sq = F(4, (m + 2) ** 2) * F(m, m + 2) ** m
        assert objective_squared(m, t_star) == sharp_sq
        assert sharp_sq == old_sq * ratio_sq
        assert ratio_sq < 1
        # Exact rational grid checks around the analytic maximizer.
        for j in range(101):
            t = F(j, 100)
            assert objective_squared(m, t) <= sharp_sq, (m, t)

    # Explicit endpoint constants in the Sobolev closure.
    assert sharp_constant_squared(2) == F(1, 9)  # C_2 = 1/3
    assert sharp_constant_squared(4) == F(1024, 59049)  # C_4 = 32/243

    # Interpolation exponents for 2 <= m <= 4.
    for m in (2, 3, 4):
        theta = F(4 - m, 2 * (m + 2))
        assert theta / 2 + (1 - theta) / 6 == F(1, m + 2)
        assert theta * (m + 2) == F(4 - m, 2)
        assert (1 - theta) * (m + 2) == F(3 * m, 2)

    # Reject bool, zero, and negative orders.
    for bad in (True, 0, -1):
        try:
            sharp_constant_squared(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid moment order accepted")

    print("PASS: exact joint strain-vorticity constants and sharp optimizer")
    print("PASS: rational maximization samples for integer orders 2..8")
    print("PASS: Sobolev interpolation exponents and endpoint constants")


if __name__ == "__main__":
    main()
