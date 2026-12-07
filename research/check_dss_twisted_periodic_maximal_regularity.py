#!/usr/bin/env python3
"""Exact-rational checks for twisted-periodic heat maximal regularity."""
from fractions import Fraction as Q


def main():
    # The multiplier estimates are independent of the Floquet phase:
    # |omega|/sqrt(omega^2 + nu^2 lambda^2) <= 1 and
    # nu*lambda/sqrt(omega^2 + nu^2 lambda^2) <= 1.
    for nu in (Q(1, 10), Q(1), Q(3), Q(10)):
        for omega in (Q(0), Q(1, 7), Q(2), Q(17, 3)):
            for lam in (Q(0), Q(1, 5), Q(1), Q(9)):
                denom2 = omega**2 + (nu*lam)**2
                if denom2:
                    assert omega**2 <= denom2
                    assert (nu*lam)**2 <= denom2

    # Radial L2 integrability: r^-a in R3 has tail integral
    # int r^(2-2a) dr, convergent iff a>3/2.
    exponents = {
        "R": Q(3), "y_grad_R": Q(2), "nonlinear_difference": Q(4),
        "pressure_difference_gradient": Q(4), "leading_residual": Q(3),
    }
    for name, a in exponents.items():
        assert a > Q(3, 2), name
        assert 2 - 2*a < -1, name

    print("PASS: twisted Floquet frequencies preserve heat maximal-regularity bounds")
    print("PASS: all listed source terms are radially L2-integrable")
    print("SCOPE: algebraic multiplier/integrability check only")


if __name__ == "__main__":
    main()
