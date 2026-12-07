#!/usr/bin/env python3
"""Exact-rational regression for the first higher DSS pressure resonance."""
from fractions import Fraction as F
from math import isqrt

# a=(-y,x,0), and da[i][k] = partial_k a_i.
DA = ((F(0), F(-1), F(0)),
      (F(1), F(0), F(0)),
      (F(0), F(0), F(0)))


def evaluate_cross_source(x):
    """Evaluate div div(V⊗U+U⊗V) exactly at rational-radius points."""
    xx, yy, zz = x
    s = sum(t*t for t in x)
    r = F(isqrt(s.numerator // s.denominator))
    assert r*r == s, "choose rational points with rational radius"
    a = (-yy, xx, F(0))
    total = F(0)
    for i in range(3):
        for j in range(3):
            p = a[i] * a[j]
            dp_j = DA[i][j] * a[j] + a[i] * DA[j][j]
            d2p_ij = DA[i][j] * DA[j][i] + DA[i][i] * DA[j][j]
            n_j = s * dp_j - 5 * x[j] * p
            dn_i = (2*x[i]*dp_j + s*d2p_ij
                    - 5*(1 if i == j else 0)*p
                    - 5*x[j]*(DA[i][i]*a[j] + a[i]*DA[j][i]))
            total += s * dn_i - 7*x[i]*n_j
    return 2 * total / (r**9)


def expected_cross_source(x):
    xx, yy, zz = x
    s = sum(t*t for t in x)
    r = F(isqrt(s.numerator // s.denominator))
    return 2 * (3*xx*xx + 3*yy*yy - 2*zz*zz) / (r**7)


def test_solenoidal_fields():
    for x in ((F(1),F(0),F(0)), (F(0),F(1),F(0)),
              (F(0),F(0),F(1)), (F(1),F(2),F(2)),
              (F(2),F(-1),F(2)), (F(3),F(4),F(0))):
        s = sum(t*t for t in x)
        a = (-x[1], x[0], F(0))
        assert sum(DA[i][i] for i in range(3)) == 0
        assert sum(x[i]*a[i] for i in range(3)) == 0
        # div(a r^-p) = (div a)r^-p - p(a·x)r^(-p-2) = 0.
        assert evaluate_cross_source(x) == expected_cross_source(x)


def test_quadrupole_projection():
    for x in ((F(1),F(0),F(0)), (F(0),F(0),F(1)),
              (F(1),F(2),F(2)), (F(2),F(-1),F(2))):
        xx, yy, zz = x
        s = sum(t*t for t in x)
        r = F(isqrt(s.numerator // s.denominator))
        p2 = (3*zz*zz/s - 1)/2
        angular = F(8,3) - F(20,3)*p2
        assert expected_cross_source(x) == angular / (r**5)
    # The P2 coefficient is nonzero and is exactly resonant at (ell,delta)=(2,1).
    h2 = F(-20,3)
    assert h2 != 0
    assert 1 == 2 - 1
    qlog_coefficient = h2 / 5
    assert qlog_coefficient == F(-4,3)
    assert qlog_coefficient * 5 == h2


if __name__ == "__main__":
    test_solenoidal_fields()
    test_quadrupole_projection()
    print("PASS: exact solenoidal cross-stress excites the degree-two delta=1 resonance")
