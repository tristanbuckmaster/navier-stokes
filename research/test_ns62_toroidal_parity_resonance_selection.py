#!/usr/bin/env python3
"""Exact-rational polynomial regression for toroidal parity selection."""
from fractions import Fraction as F
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from research.test_ns56_axisymmetric_resonance_functional import (
    add, scale, mul, deriv, legendre, integrate_minus1_1, h_direct, h_formula
)


def cross_source(j, k, fj, fk):
    c = [F(0), F(1)]
    one_minus_c2 = [F(1), F(0), F(-1)]
    product = mul(fj, fk)
    inner = add(mul(c, deriv(product)), scale(product, j+k+2))
    return scale(add(mul(one_minus_c2, inner), scale(product, -2)), 2)


def project(L, source):
    return F(2*L+1, 2) * integrate_minus1_1(mul(source, legendre(L)))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def verify():
    for j in range(2, 18):
        for k in range(2, 18):
            fj, fk = legendre(j), legendre(k)
            source = cross_source(j, k, fj, fk)
            L = j+k-1
            require(project(L, source) == 0, "correction-correction resonant projection")
            # The complete source polynomial has the expected parity.
            for power, coeff in enumerate(source):
                if coeff:
                    require(power % 2 == (j+k) % 2, "source polynomial parity")

    # The degree -1 background has angular factor 1 (even), not P_1
    # (odd), and the NS-56 cross-stress resonance is generally nonzero.
    for ell in range(2, 25):
        source = cross_source(1, ell, [F(1)], legendre(ell))
        resonant = project(ell, source)
        require(resonant == h_formula(ell, legendre(ell)), "base/correction matches NS-56 functional")
        require(resonant != 0, "degree -1 base/correction resonance is nonzero")
        require(resonant == h_direct(ell, legendre(ell)), "base/correction direct projection")

    print('PASS: correction-correction resonant projections vanish by exact parity')
    print('PASS: source polynomial parity is (-1)^(j+k)')
    print('PASS: degree -1 background/correction resonance remains nonzero (NS-56)')
    print('Scope: parity-matched axisymmetric toroidal channels only')


class ToroidalParitySelectionTests(unittest.TestCase):
    def test_exact_rational_parity_selection(self):
        verify()


if __name__ == '__main__':
    unittest.main()
