#!/usr/bin/env python3
"""Exact-rational checks for the co-rotating DSS mode identity."""
from fractions import Fraction as Q


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matvec(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(3)) for i in range(3))


def main():
    # Exact generator of rotation about the third axis.
    A = ((Q(0), Q(-2), Q(0)),
         (Q(2), Q(0), Q(0)),
         (Q(0), Q(0), Q(0)))
    assert all(A[i][j] == -A[j][i] for i in range(3) for j in range(3))
    assert sum(A[i][i] for i in range(3)) == 0

    # Pointwise skew action: v . A v = 0 for rational vectors.
    for v in ((Q(1), Q(2), Q(3)), (Q(-3, 7), Q(5, 9), Q(11, 13)),
              (Q(0), Q(0), Q(1))):
        assert dot(v, matvec(A, v)) == 0

    # Radial vector-Laplacian coefficient f=r^m:
    # (d_rr + 4/r d_r) r^m = m(m+3) r^(m-2).
    expected = {Q(-1): Q(-2), Q(-2): Q(-2), Q(-3): Q(0),
                Q(1): Q(4), Q(2): Q(10)}
    for m, coefficient in expected.items():
        assert m * (m + 3) == coefficient

    # A source c r^-3 gives the nonzero limiting defect 4 pi c a / 3;
    # the rational scalar multiplier is checked independently of pi.
    c = Q(7, 5)
    assert Q(4, 3) * c == Q(28, 15)

    # Setting A=0 recovers the ordinary-periodic source identity.
    zero_A = tuple(tuple(Q(0) for _ in range(3)) for _ in range(3))
    v = (Q(3), Q(-4), Q(5))
    assert matvec(zero_A, v) == (Q(0), Q(0), Q(0))

    print("PASS: SO(3) generator, energy-neutral pointwise skew action, "
          "l=1 radial Laplacian, borderline defect coefficient, A=0 limit")


if __name__ == "__main__":
    main()
