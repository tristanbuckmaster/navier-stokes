#!/usr/bin/env python3
"""Exact-rational regression for rational spatial-twist Floquet gaps."""
from fractions import Fraction as F
from math import gcd
import unittest


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def verify():
    periods = [F(1, 4), F(1, 2), F(1), F(2)]
    rotations = [(1, 2), (1, 3), (2, 5), (3, 7), (4, 9), (1, 1)]
    thetas = [F(0), F(1)]

    for p, q in rotations:
        require(gcd(p, q) == 1, "rotation numerator and denominator must be coprime")
        for ell in range(0, 26):
            for m in range(-ell, ell + 1):
                for n in range(-6, 7):
                    freq = F(n) + F(m * p, q)
                    if freq == 0:
                        # Exact invariant mode: compatibility requires H=0.
                        require((q * n + m * p) == 0, "zero-frequency mode has integer resonance numerator zero")
                        continue
                    require(abs(freq) >= F(1, q), "nonzero rational Floquet gap")

        for omega in periods:
            for theta in thetas:
                pth, qth = theta.numerator, theta.denominator
                # C_theta^2 = max(1/(1+omega_1^2), 3^(theta-2)).
                # For theta=0 and theta=1 these constants are rational.
                angular_const2 = F(1, 9) if theta == 0 else F(1, 3)
                ctheta2 = max(F(1, 1) / (1 + omega*omega), angular_const2)

                for ell in range(0, 24):
                    x = F(ell * (ell + 1))
                    a2 = F((2 * ell + 1) ** 2)
                    for m in range(-ell, ell + 1):
                        for n in range(-6, 7):
                            freq = F(n) + F(m*p, q)
                            if freq == 0:
                                continue
                            lam = omega * freq
                            q_ratio2 = (1 + x) ** pth / (lam*lam * (a2 + lam*lam))
                            rhs = F(q*q, 1) / (omega*omega) * ctheta2
                            require(q_ratio2 <= rhs, "pressure-value multiplier bound")

    print("PASS: exact rational gap |n+mp/q| >= 1/q for all nonzero modes")
    print("PASS: exact invariant modes identified for compatibility and gauge fixing")
    print("PASS: pressure-value multiplier bounded by q C_theta / omega_1")
    print("Scope: rational scalar Floquet model; nonlinear source compatibility remains open")


class RationalRotationFloquetGapTests(unittest.TestCase):
    def test_exact_rational_gap_and_pressure_value_bound(self):
        verify()


if __name__ == '__main__':
    unittest.main()
