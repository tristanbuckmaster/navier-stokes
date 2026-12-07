#!/usr/bin/env python3
"""Exact-rational regression for finite-cycle relative-periodic DSS averaging."""
from fractions import Fraction as F


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def frob2(a):
    return sum(x * x for row in a for x in row)


def main():
    q = [[F(3, 5), F(-4, 5), F(0)],
         [F(4, 5), F(3, 5), F(0)],
         [F(0), F(0), F(1)]]
    ident = [[F(i == j) for j in range(3)] for i in range(3)]
    # Exact orthogonality.
    qt = [list(row) for row in zip(*q)]
    assert mm(qt, q) == ident
    # Fixed-axis projection and Q-invariance.
    proj = [[F(0), F(0), F(0)],
            [F(0), F(0), F(0)],
            [F(0), F(0), F(1)]]
    assert mm(q, proj) == proj == mm(proj, q)
    power = ident
    for n in range(1, 101):
        power = mm(power, q)
        # A_N = (I + Q + ... + Q^(N-1))/N.
        # Maintain the sum using the just-computed Q^n.
        if n == 1:
            total = ident
        else:
            total = add(total, mm_power_prev)
        mm_power_prev = power
        a = scale(F(1, n), total)
        err = [[a[i][j] - proj[i][j] for j in range(3)] for i in range(3)]
        # Frobenius^2 <= 10/N^2, an exact rational consequence
        # of ||A_N-Pi||op <= sqrt(5)/N in the 2D transverse plane.
        assert n * n * frob2(err) <= F(10), (n, frob2(err))
        # Axial component is retained exactly; transverse component
        # is annihilated in the limit, not at a finite N.
        assert all(err[2][j] == 0 for j in range(3))
    # A half-turn has transverse eigenvalue -1 and exact O(1/N) decay.
    q2 = [[F(-1), F(0), F(0)],
          [F(0), F(-1), F(0)],
          [F(0), F(0), F(1)]]
    assert mm(q2, q2) == ident
    print("PASS: exact orthogonality and invariant-axis projector")
    print("PASS: N^2 ||A_N-Pi||_F^2 <= 10 for N=1..100")
    print("PASS: finite-cycle axial component retained exactly")


if __name__ == "__main__":
    main()
