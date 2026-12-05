#!/usr/bin/env python3
"""Exact algebra audit for the q=2 strain-moment constant."""
from fractions import Fraction as F


def main() -> None:
    # C_2 = 1/3, so (C_2^(-1/2))^2 = 3.
    c2_inverse_sqrt_squared = F(3)
    # C_S^(-3/2) = sqrt(3)*pi/2, so its pi-free factor squared is 3/4.
    sobolev_factor_squared = F(3, 4)
    # The product is 3*pi/2; its pi-free factor squared is exactly 9/4.
    product_squared = c2_inverse_sqrt_squared * sobolev_factor_squared
    assert product_squared == F(9, 4)
    # The previously printed 3^(5/4)*pi/2 has pi-free square 3^(5/2)/4,
    # whose ratio to the correct square is sqrt(3), not 1.
    # Compare the fourth powers to avoid floating-point radicals:
    correct_fourth = product_squared**2
    claimed_fourth = F(81, 16) * 3  # (3^(5/4)/2)^4
    assert correct_fourth == F(81, 16)
    assert claimed_fourth == F(243, 16)
    assert claimed_fourth / correct_fourth == 3
    print("PASS: q=2 coefficient is (3*pi/2); 3^(5/4)*pi/2 is an algebraic overstatement")


if __name__ == "__main__":
    main()
