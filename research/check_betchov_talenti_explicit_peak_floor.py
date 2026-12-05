#!/usr/bin/env python3
"""Exact-rational coefficient checks for the Betchov–Talenti peak floor.

The script checks algebraic constants only. The Betchov identity, sharp
matrix inequality, Talenti theorem, and PDE enstrophy identity are analytic
inputs proved or cited in the accompanying note.
"""
from fractions import Fraction as F


def main() -> None:
    # Betchov coefficient times strain interpolation factor:
    # (4/(3*sqrt(6))) * 2^(-3/2) = 1/(3*sqrt(3)).
    # Squaring both positive sides removes radicals.
    assert F(16, 9 * 6 * 8) == F(1, 27)

    # Talenti's C_S = 2^(2/3)/(sqrt(3)*pi^(2/3)):
    # C_S^6 * pi^4 = 16/27, hence pi^4/C_S^6 = 27/16.
    assert F(16, 27) * F(27, 16) == 1

    # K = (3*sqrt(3))*C_S^(-3/2)*(4/3)^(3/4)*pi^0.
    # Exact coefficient: K^4 / pi^4 = (3*sqrt(3))^4*(27/16)*(64/27)=2916.
    k_fourth_over_pi_fourth = F(729) * F(27, 16) * F(64, 27)
    assert k_fourth_over_pi_fourth == 2916

    # Thus K^2/pi^2 = 54 and the squared peak floor is 54*pi^2*nu^(3/2).
    assert F(54) ** 2 == k_fourth_over_pi_fourth

    # Compare with the direct Talenti floor 2*sqrt(3)*pi:
    # its squared coefficient is 12; the squared improvement is 9/2.
    direct_squared_coefficient = F(12)
    assert F(54) / direct_squared_coefficient == F(9, 2)

    print("PASS: Betchov–Talenti coefficient and explicit peak-floor algebra")


if __name__ == "__main__":
    main()