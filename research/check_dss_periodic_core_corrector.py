#!/usr/bin/env python3
"""Exact Fourier-mode checks for periodic DSS degree -4 correctors."""
from fractions import Fraction as F

def solve_mode(lam: F, n: F):
    # z' - lam*z = -cos(n s), z=A cos(ns)+B sin(ns).
    den = lam*lam + n*n
    return lam/den, -n/den

def check_mode(lam: F, n: F):
    A, B = solve_mode(lam, n)
    # Coefficients of z' - lam*z must be (-1, 0).
    cosine = n*B - lam*A
    sine = -n*A - lam*B
    assert cosine == -1
    assert sine == 0
    # A periodic homogeneous solution would be C exp(lam*s);
    # for lam>0 it cannot be periodic unless C=0.
    assert lam > 0

def check_angular_solenoidality():
    # For every l=2 scalar Q, P3=-3 omega Q + grad_S Q.
    # div_S(grad_S Q)=-6Q, while omega.P3=-3Q.
    # The constant factor 2/3 is immaterial to zero divergence.
    for Q in (F(-7), F(0), F(1, 3), F(11, 5)):
        radial_P3 = -3*Q
        tangential_div_P3 = -6*Q
        # div(r^-4 P3)=r^-5[-2 radial_P3+div_S(P3_T)].
        assert -2*radial_P3 + tangential_div_P3 == 0

def main():
    lam = F(3, 2)
    for n in (F(1), F(2), F(3), F(5, 2), F(7)):
        check_mode(lam, n)
    check_angular_solenoidality()
    print("PASS: exact periodic Fourier resolvent for lambda=3/2")
    print("PASS: no nonzero periodic homogeneous mode")
    print("PASS: each l=2 pressure-multipole source is solenoidal")
    print("LIMIT: Fourier/algebraic regression only; no profile or blow-up theorem")

if __name__ == "__main__":
    main()
