#!/usr/bin/env python3
"""Exact-rational checks for the similarity-drift enstrophy coefficient."""
from fractions import Fraction


def drift_coefficient(dimension: int) -> Fraction:
    """Coefficient of ||grad W||_2^2 after pairing drift with -Delta W."""
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    # (1/2) * (1 - d/2) from y.grad W, plus (1/2) from W.
    return Fraction(1, 2) * (1 - Fraction(dimension, 2)) + Fraction(1, 2)


def main() -> None:
    expected = {2: Fraction(1, 2), 3: Fraction(1, 4), 4: Fraction(0)}
    for d, value in expected.items():
        actual = drift_coefficient(d)
        assert actual == value, (d, actual, value)
        print(f"d={d}: drift coefficient = {actual}")
    assert drift_coefficient(3) == Fraction(1, 4)
    print("PASS: exact-rational similarity-drift coefficients")


if __name__ == "__main__":
    main()
