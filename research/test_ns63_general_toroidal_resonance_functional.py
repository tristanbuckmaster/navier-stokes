#!/usr/bin/env python3
"""Exact-rational verification of the general toroidal resonance functional."""
from fractions import Fraction as F
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from research.test_ns56_axisymmetric_resonance_functional import (
    add, scale, mul, deriv, legendre, integrate_minus1_1, h_direct, h_formula
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def cross_source(j, k, fj, fk):
    c = [F(0), F(1)]
    one_minus_c2 = [F(1), F(0), F(-1)]
    product = mul(fj, fk)
    inner = add(mul(c, deriv(product)), scale(product, j+k+2))
    return scale(add(mul(one_minus_c2, inner), scale(product, -2)), 2)


def project(L, polynomial):
    return F(2*L+1, 2) * integrate_minus1_1(mul(polynomial, legendre(L)))


def coefficient(L, product):
    s_l = project(L, product)
    s_lm2 = project(L-2, product)
    return F(2*L*(L-1), 2*L-1) * (s_l - F(2*L+1, 2*L-3)*s_lm2)


def verify():
    # Deterministic mixed-parity rational polynomial profiles across j,k.
    profiles = [
        [F(1)],
        [F(0), F(1)],
        [F(1, 2), F(-2, 3), F(3, 5)],
        [F(-1, 4), F(0), F(2, 7), F(1, 3)],
    ]
    for j in range(1, 8):
        for k in range(1, 8):
            L = j+k-1
            if L < 2:
                continue
            for fj in profiles:
                for fk in profiles:
                    direct = project(L, cross_source(j, k, fj, fk))
                    closed = coefficient(L, mul(fj, fk))
                    require(direct == closed, f"two-coefficient identity j={j} k={k}")

    # NS-56 recovery: j=1,F_j=1 and k=ell,F_k=P_ell.
    for ell in range(2, 30):
        direct = project(ell, cross_source(1, ell, [F(1)], legendre(ell)))
        require(direct == h_formula(ell, legendre(ell)), "NS-56 formula recovery")
        require(direct == h_direct(ell, legendre(ell)), "NS-56 direct projection recovery")

    # NS-62 parity cancellation for parity-matched Legendre profiles.
    for j in range(2, 16):
        for k in range(2, 16):
            L = j+k-1
            direct = project(L, cross_source(j, k, legendre(j), legendre(k)))
            require(direct == 0, "parity-matched correction resonance vanishes")

    # A mixed-parity witness can activate the resonance (j=k=2,
    # F_j=P_2, F_k=P_1), demonstrating why the parity hypothesis matters.
    witness = project(3, cross_source(2, 2, legendre(2), legendre(1)))
    require(witness != 0, "mixed-parity resonant witness")
    require(witness == coefficient(3, mul(legendre(2), legendre(1))), "mixed-parity closed form")

    print('PASS: exact two-coefficient formula for rational polynomial profiles')
    print('PASS: NS-56 background/correction functional recovered')
    print('PASS: NS-62 parity-matched correction resonance cancellation recovered')
    print('PASS: mixed-parity resonant witness is nonzero')
    print('Scope: axisymmetric toroidal cross-stress only')


class GeneralToroidalResonanceFunctionalTests(unittest.TestCase):
    def test_exact_rational_general_functional(self):
        verify()


if __name__ == '__main__':
    unittest.main()
