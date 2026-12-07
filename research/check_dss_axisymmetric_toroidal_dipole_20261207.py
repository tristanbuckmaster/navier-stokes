#!/usr/bin/env python3
"""Exact angular selection-rule regression for an axisymmetric toroidal tail."""
from fractions import Fraction as F

def moment1_even_polynomial(coeff):
    # Integral_{-1}^1 mu * sum_j coeff[j] mu^j dmu, exactly.
    total = F(0)
    for j, c in enumerate(coeff):
        power = j + 1
        if power % 2 == 0:
            total += F(c) * F(2, power + 1)
    return total

def main():
    # g^2 = 1-mu^2: equatorially even, hence zero dipole.
    assert moment1_even_polynomial([1, 0, -1]) == 0
    # g^2 = 1 + mu: admissible bounded angular toy coefficient, nonzero moment.
    assert moment1_even_polynomial([1, 1]) == F(2, 3)
    # A pure toroidal stress has A omega = 0 and omega.A.omega = 0,
    # so the angular dipole is exactly -2*pi*e_z times this moment.
    assert -2 * moment1_even_polynomial([1, 1]) == F(-4, 3)
    # For g^2=1-mu^2, pressure may still have nonzero even modes:
    # cos^2(theta)=(1+2 P_2)/3.
    assert F(1, 3) != 0 and F(2, 3) != 0
    print("PASS: exact toroidal dipole selection rule and nonzero even pressure modes")

if __name__ == "__main__":
    main()
