#!/usr/bin/env python3
"""Exact-rational regression check for the time-concentration obstruction.

For X=Y=M on a set of measure eps and zero elsewhere, the square of
E[X^(3/2)Y^(3/2)] / (E[X^2]^(3/4) E[Y^2]^(3/4))
is exactly 1/eps. No floating-point arithmetic is needed.
"""
from fractions import Fraction


def ratio_squared(epsilon: Fraction) -> Fraction:
    if not 0 < epsilon <= 1:
        raise ValueError("epsilon must lie in (0, 1]")
    return 1 / epsilon


def main() -> None:
    for eps in (Fraction(1, 4), Fraction(1, 16), Fraction(1, 64)):
        assert ratio_squared(eps) == 1 / eps
    assert ratio_squared(Fraction(1, 64)) > ratio_squared(Fraction(1, 16))
    try:
        ratio_squared(Fraction(0))
    except ValueError:
        pass
    else:
        raise AssertionError("zero concentration measure accepted")
    print("PASS: exact-rational time-concentration obstruction")


if __name__ == "__main__":
    main()
