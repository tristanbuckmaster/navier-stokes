#!/usr/bin/env python3
"""Exact-rational regression for the universal homogeneous-tail dipole."""
from fractions import Fraction as F

def deriv(c):
    return [F(i) * c[i] for i in range(1, len(c))]

def integ01(c):
    return sum((a / F(i + 1) for i, a in enumerate(c)), F(0))

def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0)) +
            (b[i] if i < len(b) else F(0)) for i in range(n)]

def mul_x_plus_one(c):
    out = [F(0)] * (len(c) + 1)
    for i, a in enumerate(c):
        out[i] += a
        out[i + 1] += a
    return out

def radial_moments(chi):
    d1 = deriv(chi)
    d2 = deriv(d1)
    # t=r-1 on [0,1], so integral r*chi'' dr = integral (1+t)*chi'' dt.
    return integ01(d1), integ01(mul_x_plus_one(d2))

def check_profile(chi):
    value_at_one = sum(chi, F(0))
    derivative_at_zero = chi[1] if len(chi) > 1 else F(0)
    derivative_at_one = sum((F(i) * a for i, a in enumerate(chi)), F(0))
    assert chi[0] == 1 and value_at_one == 0
    assert derivative_at_zero == 0 and derivative_at_one == 0
    m1, m2 = radial_moments(chi)
    assert m1 == -1
    assert m2 == 1
    return m1, m2

def pointwise_identity(A, n, k, m1, m2):
    tr = sum(A[i][i] for i in range(3))
    An = [sum(A[i][j] * n[j] for j in range(3)) for i in range(3)]
    Ann = sum(n[i] * An[i] for i in range(3))
    lhs = 2*m1*An[k] + m2*n[k]*Ann + m1*n[k]*(tr-Ann)
    rhs = -2*An[k] + 2*n[k]*Ann - n[k]*tr
    assert lhs == rhs

def main():
    # Quintic and septic smoothstep cutoffs, expressed in t=r-1.
    quintic = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    septic = [F(1), F(0), F(0), F(0), F(-35), F(84), F(-70), F(20)]
    moments = [check_profile(c) for c in (quintic, septic)]
    assert moments[0] == moments[1] == (F(-1), F(1))

    A = [[F(2), F(1,3), F(-1,5)],
         [F(1,3), F(-1), F(2,7)],
         [F(-1,5), F(2,7), F(3,2)]]
    n = [F(2,3), F(-1,3), F(2,3)]  # unit vector
    assert sum(x*x for x in n) == 1
    for k in range(3):
        for m1, m2 in moments:
            pointwise_identity(A, n, k, m1, m2)
    print("PASS: two distinct smooth radial cutoffs give identical angular dipole functional")

if __name__ == "__main__":
    main()
