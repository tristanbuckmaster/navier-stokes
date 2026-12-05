#!/usr/bin/env python3
"""Exact-rational checks for homogeneous-tail cutoff drift cancellation.

Checks the radial integration-by-parts coefficient and the combined
similarity-drift coefficient for d-2*alpha > 0.
"""
from fractions import Fraction as F


def coefficients(dimension: int, alpha: F) -> tuple[F, F, F]:
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    beta = F(dimension) - 2 * alpha
    if beta <= 0:
        raise ValueError("power-tail formula requires d - 2*alpha > 0")
    # D_R/E_R -> -beta; the cutoff-energy drift is ((2-d)E_R-D_R)/4.
    dilation_ratio = -beta
    combined = (F(2 - dimension) - dilation_ratio) / 4
    return beta, dilation_ratio, combined


def main() -> None:
    cases = [
        (3, F(1), F(1), F(-1), F(0)),
        (2, F(1, 2), F(1), F(-1), F(1, 4)),
        (4, F(3, 2), F(1), F(-1), F(-1, 4)),
        (3, F(3, 4), F(3, 2), F(-3, 2), F(1, 8)),
        (5, F(3, 2), F(2), F(-2), F(-1, 4)),
    ]
    for d, alpha, beta_expected, dilation_expected, combined_expected in cases:
        beta, dilation, combined = coefficients(d, alpha)
        assert (beta, dilation, combined) == (beta_expected, dilation_expected, combined_expected)
        print(f"d={d}, alpha={alpha}: beta={beta}, D/E={dilation}, drift={combined}")
    try:
        coefficients(2, F(1))  # logarithmic endpoint beta=0
    except ValueError:
        pass
    else:
        raise AssertionError("logarithmic endpoint must be excluded")
    print("PASS: exact-rational homogeneous-tail drift identities")


if __name__ == "__main__":
    main()
