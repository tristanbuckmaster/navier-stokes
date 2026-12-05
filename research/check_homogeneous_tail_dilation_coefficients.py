#!/usr/bin/env python3
"""Exact-rational checks for homogeneous-tail localized drift coefficients."""
from fractions import Fraction as F


def coefficients(dimension: int, alpha: F) -> tuple[F, F, F]:
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    growth = F(dimension) - 2 * alpha
    if growth <= 0:
        raise ValueError("power-tail formula requires d - 2*alpha > 0")
    dilation_over_energy = -growth
    combined_drift_over_energy = (F(2 - dimension) - dilation_over_energy) / 4
    return growth, dilation_over_energy, combined_drift_over_energy


def main() -> None:
    cases = [
        (3, F(1), F(1), F(-1), F(0)),
        (2, F(1, 2), F(1), F(-1), F(1, 4)),
        (4, F(3, 2), F(1), F(-1), F(-1, 4)),
        (3, F(3, 4), F(3, 2), F(-3, 2), F(1, 8)),
        (5, F(3, 2), F(2), F(-2), F(-1, 4)),
    ]
    for d, alpha, growth_expected, dilation_expected, drift_expected in cases:
        actual = coefficients(d, alpha)
        expected = (growth_expected, dilation_expected, drift_expected)
        assert actual == expected, (d, alpha, actual, expected)
        assert actual[2] == (1 - alpha) / 2
        print(
            f"d={d}, alpha={alpha}: R^{actual[0]}, "
            f"D/E={actual[1]}, drift/E={actual[2]}"
        )

    try:
        coefficients(2, F(1))  # logarithmic endpoint: d - 2 alpha = 0
    except ValueError:
        pass
    else:
        raise AssertionError("logarithmic endpoint must be excluded")

    print("PASS: exact homogeneous-tail dilation coefficients")


if __name__ == "__main__":
    main()
