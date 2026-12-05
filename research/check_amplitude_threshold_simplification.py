#!/usr/bin/env python3
"""Exact-rational minimizer check for the sharpened periodic-profile threshold.

The sharp matrix factor and explicit Sobolev reduction are checked by the
companion trace-free matrix and explicit Sobolev scripts.
"""
from fractions import Fraction


def check_at_x(x: Fraction) -> None:
    if x <= 0:
        raise ValueError("x must be positive")
    # x = sqrt(r), and the stationary relation is nu = 3/(4*x**4).
    nu = Fraction(3, 4) / x**4
    r = x**2
    derivative = nu / (2 * x) - Fraction(3, 8) / x**5
    second_derivative = -nu / (4 * x**3) + Fraction(15, 16) / x**7
    objective = nu * x + Fraction(1, 4) / x**3
    assert derivative == 0
    assert second_derivative > 0
    assert objective == 1 / x**3
    # Avoid irrational powers: equality of positive fourth powers is exact.
    assert objective**4 == (Fraction(4, 3) * nu) ** 3


def main() -> None:
    for x in (Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(7, 4), Fraction(5)):
        check_at_x(x)
    for invalid in (Fraction(0), Fraction(-1)):
        try:
            check_at_x(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("nonpositive x accepted")
    print("PASS: exact-rational simplified amplitude threshold")


if __name__ == "__main__":
    main()
