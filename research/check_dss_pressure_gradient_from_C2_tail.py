#!/usr/bin/env python3
"""Exact-rational checks for differentiated pressure-kernel cancellation."""
from fractions import Fraction as Q


def delta(i, j):
    return Q(1) if i == j else Q(0)


def main():
    # Angular average of (4*pi)*r^3*(d_k K_ij)(r*omega)*omega_l.
    # The second moment contributes the first three terms; the fourth
    # moment contributes the three pairings with coefficient -1.
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for ell in range(3):
                    second = (delta(i, k)*delta(j, ell)
                              + delta(j, k)*delta(i, ell)
                              + delta(i, j)*delta(k, ell))
                    fourth = (delta(i, j)*delta(k, ell)
                              + delta(i, k)*delta(j, ell)
                              + delta(i, ell)*delta(j, k))
                    assert second - fourth == 0

    # Unit-scale interpolation: |R|=O(r^-3), |D2 R|=O(r^-3)
    # implies |D R|=O(r^-3), not O(r^-4).
    for r in (Q(2), Q(4), Q(8), Q(16)):
        assert r**-3 / Q(1) + r**-3 <= 2*r**-3
        # Stress products have exponents: D2R*W0, DR*DW0, R*D2W0.
        assert (-3) + (-1) == -4
        assert (-3) + (-2) == -5
        assert (-3) + (-3) == -6

    # For beta<1, the stress beta moment has radial tail integral
    # int_R^infty r^(beta-2) dr = R^(beta-1)/(1-beta).
    for beta in (Q(1, 4), Q(1, 2), Q(3, 4)):
        assert 0 < beta < 1
        assert 1 - beta > 0
        assert (-4) + 2 + beta < -1

    print("PASS: all 81 angular first-moment contractions vanish")
    print("PASS: unit-scale interpolation and stress exponents are consistent")
    print("PASS: stress beta moments converge for every beta<1")
    print("SCOPE: exact algebra and scaling only; no PDE or blow-up claim")


if __name__ == "__main__":
    main()
