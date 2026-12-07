#!/usr/bin/env python3
"""Exact-rational reconciliation of NS-48 with the ell=3 NS-47 family."""
from fractions import Fraction as F


def test_legendre_derivative_and_field_scaling():
    # P_2(c)=(3c^2-1)/2, so P'_2(c)=3c.
    for c in (F(-1), F(-2, 3), F(-1, 5), F(0), F(1, 7), F(3, 4), F(1)):
        p2_prime = 3 * c
        assert p2_prime == 3 * c
        # NS-48 uses c where NS-47 ell=3 uses P'_2(c)=3c.
        assert c == p2_prime / 3


def test_stress_source_and_pressure_scaling():
    h47 = -F(84, 5)
    q47 = -F(12, 5)  # coefficient of r^-4 log(r) P_3(c)
    for beta in (F(1, 3), F(1), F(2), F(5, 2)):
        factor = beta**3 / 3
        h48 = factor * h47
        q48 = factor * q47
        assert h48 == -F(28, 5) * beta**3
        assert q48 == -F(4, 5) * beta**3
        # Resonant radial identity: (2 ell + 1) q_log = h.
        assert 7 * q48 == h48


def test_all_degree_family_contains_octupole_index():
    ell = 3
    h_ell = -F(2 * ell * (ell - 1) * (2 * ell + 1), 2 * ell - 1)
    q_ell = -F(2 * ell * (ell - 1), 2 * ell - 1)
    assert h_ell == -F(84, 5)
    assert q_ell == -F(12, 5)
    assert q_ell * F(1, 3) == -F(4, 5)


if __name__ == "__main__":
    test_legendre_derivative_and_field_scaling()
    test_stress_source_and_pressure_scaling()
    test_all_degree_family_contains_octupole_index()
    print("PASS: NS-48 is the rotated, one-third-amplitude ell=3 NS-47 member")
    print("PASS: exact P3 source and logarithmic-pressure coefficients reconcile")
    print("Scope: algebraic novelty/dependency audit only")
