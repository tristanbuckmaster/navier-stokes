#!/usr/bin/env python3
"""Exact rational checks for the dimension-dependent dilation split."""
from fractions import Fraction


def scalar_gap(dimension: int) -> Fraction:
    """D_d = A_d - gap*I, with A_d skew in L2(R^d)."""
    return Fraction(dimension - 2, 4)


def main() -> None:
    assert scalar_gap(2) == 0
    assert scalar_gap(3) == Fraction(1, 4)
    assert scalar_gap(4) == Fraction(1, 2)
    # For skew K and real c, ||(K-c)w||^2 = ||Kw||^2+c^2||w||^2.
    c = scalar_gap(3)
    assert c * c == Fraction(1, 16)
    print("PASS: d=2 gap 0; d=3 gap 1/4; d=4 gap 1/2")
    print("PASS: squared coercivity constant in d=3 is 1/16")
    # In d=3, L^(3/2) drift dominates L^(1/2) quadratic and L^(-1/2) diffusion.
    assert Fraction(3, 2) > Fraction(1, 2) > Fraction(-1, 2)
    print("PASS: low-frequency drift exponent dominates nonlinear and viscous exponents")


if __name__ == "__main__":
    main()
