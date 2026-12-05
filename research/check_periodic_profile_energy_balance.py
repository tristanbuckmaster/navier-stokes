#!/usr/bin/env python3
"""Exact-rational checks for the L2 energy drift of self-similar profiles."""
from fractions import Fraction


def averaged_energy_coefficient(dimension: int) -> Fraction:
    """Coefficient c in nu<|grad W|^2> = c<|W|^2>."""
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    return Fraction(dimension - 2, 4)


def main() -> None:
    expected = {
        1: Fraction(-1, 4),
        2: Fraction(0),
        3: Fraction(1, 4),
        4: Fraction(1, 2),
        5: Fraction(3, 4),
    }
    for dimension, coefficient in expected.items():
        actual = averaged_energy_coefficient(dimension)
        assert actual == coefficient, (dimension, actual, coefficient)
        print(f"d={dimension}: nu<|grad W|^2> = {actual} <|W|^2>")
    try:
        averaged_energy_coefficient(0)
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive dimension accepted")
    print("PASS: exact-rational periodic-profile energy balance")


if __name__ == "__main__":
    main()
