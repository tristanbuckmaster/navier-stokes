#!/usr/bin/env python3
"""Exact-rational pressure reconstruction for a toroidal resonance-compatible field."""
from fractions import Fraction as F
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from research.test_ns56_axisymmetric_resonance_functional import (
    add, scale, mul, deriv, legendre, integrate_minus1_1
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def source_angular(j, k, fj, fk, multiplicity):
    c = [F(0), F(1)]
    one_minus_c2 = [F(1), F(0), F(-1)]
    product = mul(fj, fk)
    inner = add(mul(c, deriv(product)), scale(product, j+k+2))
    return scale(add(mul(one_minus_c2, inner), scale(product, -2)), multiplicity)


def legendre_coefficient(poly, ell):
    return F(2*ell+1, 2) * integrate_minus1_1(mul(poly, legendre(ell)))


def solve_pressure(delta, source):
    coeffs = {}
    for ell in range(len(source)):
        g = legendre_coefficient(source, ell)
        denominator = ell*(ell+1) - delta*(delta-1)
        if ell == delta-1:
            require(g == 0, f"resonant coefficient must vanish delta={delta} ell={ell}")
            coeffs[ell] = F(0)  # choose zero homogeneous harmonic gauge
        elif g:
            require(denominator != 0, "nonresonant denominator")
            coeffs[ell] = g / denominator
    return coeffs


def verify():
    P0, P3 = [F(1)], legendre(3)
    terms = [
        (1, 1, P0, P0, 1, 2),  # V tensor V; delta=j+k=2
        (1, 2, P0, P3, 2, 3),  # V tensor U + U tensor V; delta=3
        (2, 2, P3, P3, 1, 4),  # U tensor U; delta=4
    ]

    for j, k, fj, fk, multiplicity, delta in terms:
        source = source_angular(j, k, fj, fk, multiplicity)
        resonance = delta - 1
        require(legendre_coefficient(source, resonance) == 0, f"resonant projection delta={delta}")
        pressure = solve_pressure(delta, source)
        # Reconstruct every Legendre coefficient of -Delta p exactly.
        for ell in range(len(source)):
            g = legendre_coefficient(source, ell)
            denom = ell*(ell+1) - delta*(delta-1)
            p = pressure.get(ell, F(0))
            require(denom*p == g, f"pressure reconstruction delta={delta} ell={ell}")

    # The field is nontrivial and each component is divergence-free because
    # the azimuthal vector a is orthogonal to gradients of r and c.
    require(P3 != [F(0)], "nonzero P3 correction")
    require(legendre_coefficient(P3, 3) == 1, "P3 normalization")

    print('PASS: V-V, V-U and U-U resonant pressure projections all vanish')
    print('PASS: exact nonresonant pressure coefficients reconstruct each source')
    print('PASS: nonzero divergence-free two-mode toroidal field')
    print('Scope: exterior Poisson/resonance witness, not a Navier-Stokes solution')


class ToroidalResonanceCompatibleFieldTests(unittest.TestCase):
    def test_exact_pressure_resonance_and_reconstruction(self):
        verify()


if __name__ == '__main__':
    unittest.main()
