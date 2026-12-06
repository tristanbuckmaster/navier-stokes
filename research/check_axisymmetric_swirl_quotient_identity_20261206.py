#!/usr/bin/env python3
"""Exact-rational regression for the axisymmetric 5D swirl quotient identity.

Checks the product-rule coefficients in
  d/dt ||xi||_p^p + 4 nu (p-1)/p ||grad |xi|^(p/2)||_2^2
      = -2(p-1) int a |xi|^p.
This is coefficient bookkeeping, not a PDE solver or proof.
"""
from fractions import Fraction

def check(p: int) -> None:
    assert p >= 2
    div_v = Fraction(2)  # div_5 V = 2 a
    transport_coefficient = Fraction(p - 1, p) * div_v
    conservative_balance_rhs = -p * transport_coefficient
    expected_rhs = -2 * (p - 1)
    assert conservative_balance_rhs == expected_rhs

    diffusion_from_chain_rule = Fraction(4 * (p - 1), p * p)
    diffusion_after_multiply_by_p = p * diffusion_from_chain_rule
    expected_diffusion = Fraction(4 * (p - 1), p)
    assert diffusion_after_multiply_by_p == expected_diffusion

    gronwall_exponent = Fraction(1, p) * 2 * (p - 1)
    assert gronwall_exponent == Fraction(2 * (p - 1), p)

    # A spurious +2 a xi source in the conservative equation would
    # produce a different coefficient, namely +2, not -2(p-1).
    spurious_rhs = Fraction(2)
    assert spurious_rhs != expected_rhs

def main() -> None:
    for p in (2, 3, 4, 5, 8, 16, 32, 64):
        check(p)
    print("PASS: exact-rational 5D swirl quotient coefficients for p=2,3,4,5,8,16,32,64")

if __name__ == "__main__":
    main()
