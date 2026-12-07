#!/usr/bin/env python3
"""Exact-rational check of the l=1 inverse-square Poisson resonance."""
from fractions import Fraction as Q

def indicial(alpha, ell):
    return alpha*(alpha+1)-ell*(ell+1)

def log_mode_coefficients(alpha, ell):
    # Delta(r^alpha log r Y_l) =
    # D(alpha) r^(alpha-2) log r + D'(alpha) r^(alpha-2).
    return indicial(alpha, ell), 2*alpha+1

def radial_derivative_coefficients(alpha):
    # d_r(r^alpha log r) = r^(alpha-1)(1 + alpha log r).
    return alpha, Q(1)  # (log coefficient, nonlog coefficient)

def main():
    alpha=Q(-2)
    assert indicial(alpha,1)==0
    log_coeff, plain_coeff=log_mode_coefficients(alpha,1)
    assert log_coeff==0 and plain_coeff==-3
    # Delta(c r^-2 log r Y1)=s r^-4 Y1 iff c=-s/3.
    for s in (Q(1),Q(-1),Q(7,5),Q(0)):
        c=-s/Q(3)
        assert c*plain_coeff==s
        dlog,dplain=radial_derivative_coefficients(alpha)
        assert (c*dlog,c*dplain)==(-2*c,c)
    assert indicial(alpha,0)==2
    assert indicial(alpha,2)==-4
    print("PASS: l=1 indicial resonance, log-mode Laplacian, radial derivative, and neighboring modes")

if __name__=='__main__':
    main()
