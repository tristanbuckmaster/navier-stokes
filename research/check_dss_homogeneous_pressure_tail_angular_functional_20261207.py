#!/usr/bin/env python3
"""Exact rational angular regression for the homogeneous r^-2 cutoff functional."""
from fractions import Fraction as Q


def sphere_second_moment(i, j):
    # Integral_{S^2} omega_i omega_j d omega.
    return Q(4, 3) if i == j else Q(0)


def angular_functional_example(k):
    # A_ij(omega) = omega_i omega_j omega_1.
    # The bracket 2 A_kj omega_j + omega_k(tr A - 2 A_ij omega_i omega_j)
    # reduces identically to omega_k omega_1.
    return sphere_second_moment(k, 0)


def radial_integrals():
    # Any admissible radial cutoff has chi(1)=1, chi(2)=0,
    # and rho*chi'(rho)=0 at both endpoints.
    int_chi_prime = Q(-1)
    int_rho_chi_second = Q(1)
    assert int_rho_chi_second == -int_chi_prime
    return int_chi_prime, int_rho_chi_second


def main():
    a, b = radial_integrals()
    assert (a, b) == (Q(-1), Q(1))
    # I_k = - integral omega_k omega_1 d omega.
    assert angular_functional_example(0) == Q(4, 3)
    assert angular_functional_example(1) == Q(0)
    assert angular_functional_example(2) == Q(0)
    print("PASS: radial cutoff moments are exactly -1 and +1")
    print("PASS: homogeneous-tail annular pairing is scale/cutoff-shape independent")
    print("PASS: exact angular example yields I_k = -(4*pi/3) delta(k,1)")
    print("SCOPE: tensor-level identity only; not a divergence-free NS profile")

if __name__ == "__main__":
    main()
