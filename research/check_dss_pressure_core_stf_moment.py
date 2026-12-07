#!/usr/bin/env python3
"""Exact algebraic regression for the DSS pressure core STF moment.

Checks tensor identities only. Analytic singular-integral estimates and
profile hypotheses are handled separately in the accompanying note.
"""
from fractions import Fraction as Q


def contract(a, b):
    return sum(a[i][j] * b[i][j] for i in range(3) for j in range(3))


def kernel_numerator(x):
    r2 = sum(v * v for v in x)
    return [[3 * x[i] * x[j] - (r2 if i == j else 0)
             for j in range(3)] for i in range(3)]


def main():
    xs = [(1, 0, 0), (1, 2, 2), (-2, 1, 3), (3, -2, 1)]
    M = [[Q(2), Q(1, 3), Q(-2, 5)],
         [Q(1, 3), Q(-4), Q(7, 6)],
         [Q(-2, 5), Q(7, 6), Q(5)]]
    trace = sum(M[i][i] for i in range(3))
    M0 = [[M[i][j] - (trace / 3 if i == j else 0)
           for j in range(3)] for i in range(3)]
    assert sum(M0[i][i] for i in range(3)) == 0

    for x in xs:
        A = kernel_numerator(x)
        assert A == [list(row) for row in zip(*A)]
        assert sum(A[i][i] for i in range(3)) == 0
        assert contract(A, M) == contract(A, M0)
        for c in (Q(-7, 3), Q(0), Q(11, 5)):
            I = [[c if i == j else Q(0) for j in range(3)]
                 for i in range(3)]
            assert contract(A, I) == 0

    # K(x) is proportional to A(x)/|x|^5. Under x -> 2x,
    # A scales by 2^2 and |x|^5 by 2^5, hence K scales by 2^-3.
    x = (1, 2, -1)
    A, A2 = kernel_numerator(x), kernel_numerator(tuple(2*v for v in x))
    assert all(A2[i][j] == 4*A[i][j]
               for i in range(3) for j in range(3))
    r2 = sum(v*v for v in x)
    r22 = sum((2*v)*(2*v) for v in x)
    assert r22 == 4*r2
    assert Q(4, 32) == Q(1, 8)

    print("PASS: kernel numerator is symmetric and trace-free")
    print("PASS: isotropic moments vanish under kernel contraction")
    print("PASS: STF projection preserves the pressure multipole")
    print("PASS: degree -3 kernel homogeneity under dyadic dilation")
    print("SCOPE: algebraic regression only; no profile or blow-up claim")


if __name__ == "__main__":
    main()
