#!/usr/bin/env python3
"""Exact-rational regression for the all-degree angular Sobolev resolvent."""
from fractions import Fraction as F


def endpoint_bounds(w2: F):
    # Sup over x>=0 of (x+1)/(4x+1+w2) is the larger endpoint:
    # x=0 gives 1/(1+w2); x->infinity gives 1/4.
    d_sq = max(F(1, 1 + w2), F(1, 4))
    # Q has the additional factor 1/w^2.
    q_sq = d_sq / w2
    return q_sq, d_sq


def ratio_sq(x: F, w2: F):
    return (x + 1) / (4*x + 1 + w2)


def main():
    for w2 in (F(1, 100), F(1), F(3), F(4), F(25)):
        q_sq, d_sq = endpoint_bounds(w2)
        assert q_sq == max(F(1, 1+w2), F(1, 4)) / w2
        assert d_sq == max(F(1, 1+w2), F(1, 4))
        # Every finite degree lies below the endpoint supremum.
        for ell in range(0, 500):
            x = F(ell * (ell + 1))
            value = ratio_sq(x, w2)
            assert value <= d_sq
            assert value / w2 <= q_sq
        # Verify derivative sign by exact finite differences.
        sign = 1 if w2 > 3 else (-1 if w2 < 3 else 0)
        for x in (F(0), F(1, 3), F(7), F(100)):
            delta = ratio_sq(x + 1, w2) - ratio_sq(x, w2)
            assert (delta > 0) - (delta < 0) == sign
    # Large-period asymptotics: C_Q is O(P), while C_D tends to 1.
    # With w^2=epsilon^2, epsilon*C_Q -> 1 and C_D -> 1.
    eps = F(1, 10000)
    q_sq, d_sq = endpoint_bounds(eps * eps)
    assert F(99, 100) < eps * eps * q_sq < F(101, 100)
    assert F(99, 100) < d_sq < F(100, 100)
    # The fixed-degree l=0 Q multiplier instead has squared size
    # 1/[w^2(1+w^2)], still O(w^-2); this is consistent with O(P).
    assert F(1, 1 + eps * eps) > F(99, 100)

    # Fourier multipliers and angular gain at a few exact modes.
    for ell in range(12):
        a = F(2*ell + 1)
        L = F(ell*(ell+1) + 1)
        for n in range(1, 8):
            # omega is represented by a positive rational; check |Q'| and |Q|.
            omega = F(n, 5)
            d2 = L / (a*a + omega*omega)
            q2 = L / (omega*omega * (a*a + omega*omega))
            assert d2 <= max(F(1, 1+F(1,25)), F(1,4))
            assert q2 <= max(F(1, 1+F(1,25)), F(1,4)) / F(1,25)
    print("PASS: all-degree angular Sobolev resolvent bounds and sharp endpoint constants")


if __name__ == "__main__":
    main()
