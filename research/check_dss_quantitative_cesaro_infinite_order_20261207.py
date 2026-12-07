#!/usr/bin/env python3
"""Exact rational regression for infinite-order SO(3) Cesaro projection."""
from fractions import Fraction as F


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def main():
    c, s = F(3, 5), F(4, 5)
    q = [[c, -s, F(0)], [s, c, F(0)], [F(0), F(0), F(1)]]
    ident = [[F(i == j) for j in range(3)] for i in range(3)]
    assert mm(q, [[q[j][i] for j in range(3)] for i in range(3)]) == ident
    pi = [[F(0), F(0), F(0)], [F(0), F(0), F(0)],
          [F(0), F(0), F(1)]]
    assert mm(q, pi) == pi and mm(pi, q) == pi

    # The transverse eigenvalue (3+4i)/5 is not an algebraic integer:
    # a rational algebraic integer is an integer, but its real/imaginary
    # coordinates are not integers. Thus it cannot be a root of unity.
    assert c.denominator == 5 and s.denominator == 5
    assert c*c + s*s == 1
    assert c not in (F(1), F(-1)) and s != 0

    qk = ident
    for n in (1, 2, 5, 10, 25, 100):
        total = [[F(0) for _ in range(3)] for _ in range(3)]
        qk = ident
        for _ in range(n):
            total = add(total, qk)
            qk = mm(qk, q)
        cn = scale(F(1, n), total)
        assert cn[2] == [F(0), F(0), F(1)]
        # On the transverse plane, squared Euclidean operator norm of
        # C_N is |sum z^k/N|^2, computed exactly via the 2x2 block.
        a, b = cn[0][0], cn[1][0]
        c2, d = cn[0][1], cn[1][1]
        norm_sq = a*a + b*b
        assert c2 == -b and d == a
        # |1-exp(i theta)| = 2/sqrt(5), hence bound sqrt(5)/N.
        assert norm_sq <= F(5, n*n)

    print("PASS: exact SO(3) rotation and fixed-axis projector")
    print("PASS: exact Cesaro transverse norm <= sqrt(5)/N for tested N")
    print("PASS: recurrence is infinite-order; no finite superperiod assumed")
    print("SCOPE: recurrence algebra only; no PDE profile is certified")


if __name__ == "__main__":
    main()
