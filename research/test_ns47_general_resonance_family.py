#!/usr/bin/env python3
"""Exact-rational checks for the all-degree solenoidal pressure-resonance family."""
from fractions import Fraction as F


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else F(0)) +
                 (b[i] if i < len(b) else F(0)) for i in range(n)])


def scale(a, q):
    return trim([F(q)*v for v in a])


def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def deriv(a):
    return trim([F(i)*a[i] for i in range(1, len(a))] or [F(0)])


def legendre(n):
    if n == 0:
        return [F(1)]
    if n == 1:
        return [F(0), F(1)]
    p0, p1 = [F(1)], [F(0), F(1)]
    for k in range(1, n):
        # (k+1)P_(k+1)=(2k+1)cP_k-kP_(k-1)
        cp = [F(0)] + p1
        p2 = scale(add(scale(cp, 2*k+1), scale(p0, -k)), F(1, k+1))
        p0, p1 = p1, p2
    return p1


def integrate_minus1_1(p):
    total = F(0)
    for k, a in enumerate(p):
        if k % 2 == 0:
            total += a*F(2, k+1)
    return total


def test_family_identity_and_resonant_coefficient():
    one = [F(1)]
    c = [F(0), F(1)]
    c2 = [F(0), F(0), F(1)]
    one_minus_c2 = add(one, scale(c2, -1))
    for ell in range(2, 15):
        p_lm1 = legendre(ell-1)
        p_lm2 = legendre(ell-2)
        p_l = legendre(ell)
        Fp = deriv(p_lm1)
        Fpp = deriv(Fp)
        # G=2[(1-c^2)(c F' +(ell+3)F)-2F].
        inner = add(mul(c, Fpp), scale(Fp, ell+3))
        G = scale(add(mul(one_minus_c2, inner), scale(Fp, -2)), 2)
        # Closed form: 2(ell-1)[(ell+1)P_(ell-2)-(2ell+1)cP_(ell-1)].
        closed = scale(add(scale(p_lm2, ell+1),
                           scale(mul(c, p_lm1), -(2*ell+1))), 2*(ell-1))
        assert G == closed, (ell, G, closed)
        # Equivalent two-Legendre-mode decomposition.
        decomposed = add(
            scale(p_l, F(-2*ell*(ell-1)*(2*ell+1), 2*ell-1)),
            scale(p_lm2, F(4*ell*(ell-1), 2*ell-1)),
        )
        assert G == decomposed, (ell, G, decomposed)
        # Orthogonality extracts the exact degree-ell coefficient.
        h = F(2*ell+1, 2) * integrate_minus1_1(mul(G, p_l))
        expected = F(-2*ell*(ell-1)*(2*ell+1), 2*ell-1)
        assert h == expected and h != 0, (ell, h, expected)
        qlog = h/F(2*ell+1)
        assert qlog == F(-2*ell*(ell-1), 2*ell-1)
        assert qlog*(2*ell+1) == h


if __name__ == "__main__":
    test_family_identity_and_resonant_coefficient()
    print("PASS: every tested higher solenoidal tail excites its DSS pressure resonance")
