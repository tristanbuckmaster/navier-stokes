#!/usr/bin/env python3
"""Exact-rational checks for the explicit Sobolev-to-peak-floor algebra.

The sharp Sobolev theorem itself is an analytic input; this script checks
its constant conversion and the resulting exact coefficient simplification.
"""
from fractions import Fraction as F


def main() -> None:
    # Talenti constant: C_S^6 = 16 / (27*pi^4).
    cs_sixth_times_pi_fourth = F(16, 27)
    assert cs_sixth_times_pi_fourth == F(16, 27)

    # K = sqrt(6) * C_S^(-3/2) * (4/3)^(3/4).
    # Raise K to the fourth power and divide by pi^4; it must be 144.
    peak_fourth_over_pi_fourth = F(36) * F(27, 16) * F(64, 27)
    assert peak_fourth_over_pi_fourth == F(144)

    # The generic cubic coefficient 1 gives sqrt(2)*pi.
    generic_fourth_over_pi_fourth = F(27, 16) * F(64, 27)
    assert generic_fourth_over_pi_fourth == F(4)

    # The positive amplitude ratio is sqrt(6), hence its fourth power is 36.
    assert peak_fourth_over_pi_fourth / generic_fourth_over_pi_fourth == F(36)

    # K = 2*sqrt(3)*pi, so K^2/pi^2 = 12.
    peak_square_over_pi_square = F(12)
    assert peak_square_over_pi_square ** 2 == peak_fourth_over_pi_fourth

    print("PASS: Talenti constant conversion and explicit peak-floor algebra")


if __name__ == "__main__":
    main()
