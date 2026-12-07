#!/usr/bin/env python3
"""Exact-rational tests separating shared and shell-dependent profiles."""
from fractions import Fraction as F
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from research.test_ns56_axisymmetric_resonance_functional import legendre, integrate_minus1_1, mul


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def coefficient(L, polynomial):
    return F(2*L+1, 2) * integrate_minus1_1(mul(polynomial, legendre(L)))


def resonance(L, poly):
    f_l = coefficient(L, poly)
    f_lm2 = coefficient(L-2, poly)
    return F(2*L*(L-1), 2*L-1) * (f_l - F(2*L+1, 2*L-3)*f_lm2)


def verify():
    for L in range(2, 80):
        # Independent shell profile: an unconstrained Legendre degree is free.
        witness1 = legendre(L+1)
        require(resonance(L, witness1) == 0, "P_(L+1) is a nonzero shellwise kernel witness")

        # Explicit two-mode witness satisfying the exact coefficient relation.
        witness2 = [F(0)] * (L+1)
        p_lm2 = legendre(L-2)
        p_l = legendre(L)
        size = max(len(p_lm2), len(p_l))
        witness2 = (p_lm2 + [F(0)]*(size-len(p_lm2)))
        ratio = F(2*L+1, 2*L-3)
        if len(witness2) < len(p_l):
            witness2 += [F(0)]*(len(p_l)-len(witness2))
        for i, value in enumerate(p_l):
            witness2[i] += ratio*value
        require(resonance(L, witness2) == 0, "two-mode shellwise cancellation witness")
        require(any(witness2), "shellwise witness is nonzero")

    # Shared profile recurrence f_L=(2L+1)/(2L-3) f_(L-2) has growing
    # coefficients (2L+1)f0 and (2L+1)f1/3, hence divergent Parseval sums.
    even = sum((2*F(2*L+1) for L in range(0, 100, 2)), F(0))
    odd = sum((2*F(2*L+1, 9) for L in range(1, 100, 2)), F(0))
    require(even > 0 and odd > 0, "shared-profile Parseval partial sums diverge")
    require(even > 1000 and odd > 100, "shared-profile Parseval growth is unbounded")

    print('PASS: nonzero smooth shellwise profiles satisfy each fixed-L resonance constraint')
    print('PASS: the fixed-L kernel has free Legendre coefficients')
    print('PASS: shared-profile recurrence still has divergent Parseval partial sums')
    print('Scope: NS-61 no-go is restricted to a shared angular profile across radial indices')


class RadialProfileResonanceScopeTests(unittest.TestCase):
    def test_shellwise_kernel_and_shared_profile_obstruction(self):
        verify()


if __name__ == '__main__':
    unittest.main()
