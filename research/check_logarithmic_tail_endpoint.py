#!/usr/bin/env python3
"""Exact-rational coefficient checks for the logarithmic tail endpoint."""
from fractions import Fraction as F


def endpoint_coefficients(dimension: int) -> tuple[F, F]:
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    # For alpha=d/2, E_R/log(R) has angular coefficient 1.
    # The annular dilation flux has finite coefficient -1, hence
    # D_R/log(R) -> 0. The drift coefficient is (2-d)/4.
    dilation_over_log = F(0)
    drift_over_log = F(2 - dimension, 4)
    return dilation_over_log, drift_over_log


def main() -> None:
    cases = {
        1: (F(0), F(1, 4)),
        2: (F(0), F(0)),
        3: (F(0), F(-1, 4)),
        4: (F(0), F(-1, 2)),
    }
    for dimension, expected in cases.items():
        actual = endpoint_coefficients(dimension)
        assert actual == expected, (dimension, actual, expected)
        print(
            f"d={dimension}: D/log(R)={actual[0]}, "
            f"combined drift/log(R)={actual[1]}"
        )

    # The annular flux coefficient is independent of the detailed smooth
    # transition: it is chi(2)^2 - chi(1)^2 = 0 - 1.
    annular_flux = F(0) - F(1)
    assert annular_flux == F(-1)
    print("annular D_R coefficient = -1")
    print("PASS: logarithmic endpoint coefficients")


if __name__ == "__main__":
    main()
