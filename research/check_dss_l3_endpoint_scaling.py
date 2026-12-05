#!/usr/bin/env python3
"""Exact scaling checks for the DSS endpoint L3 transfer argument."""

from fractions import Fraction


def main() -> None:
    # D_mu f(y) = mu^(1/2) f(sqrt(mu) y).
    # The Lp dilation exponent is 1/2 - 3/(2p); it vanishes at p=3.
    alpha_l3 = Fraction(1, 2) - Fraction(3, 6)
    alpha_l6 = Fraction(1, 2) - Fraction(3, 12)
    assert alpha_l3 == 0
    assert alpha_l6 == Fraction(1, 4)

    # On B_R, L6 -> L3 costs |B_R|^(1/6) ~ R^(3/6)=R^(1/2).
    radius_exponent = Fraction(3, 6)
    assert radius_exponent == Fraction(1, 2)

    print("L3 dilation exponent:", alpha_l3)
    print("L6 dilation exponent:", alpha_l6)
    print("L6-to-local-L3 radius exponent:", radius_exponent)


if __name__ == "__main__":
    main()
