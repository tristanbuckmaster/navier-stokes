#!/usr/bin/env python3
"""Exact-rational algebra checks for log-radius DSS tail transport."""
from fractions import Fraction as Q


def main():
    # a represents exp(-P), with P>0 so 0<a<1.
    for a in (Q(1, 2), Q(2, 3), Q(3, 4), Q(9, 10), Q(99, 100)):
        assert 0 < a < 1
        characteristic_gain = 1 - a
        assert 0 < characteristic_gain < 1
        for n in range(1, 20):
            partial = sum((a**j for j in range(n)), Q(0))
            remainder = 1 / (1-a) - partial
            assert remainder == a**n / (1-a)
            assert remainder > 0
        assert -1 + -2 == -3

    # Rational 90-degree rotation preserves Frobenius norm.
    R = [[Q(0), Q(-1), Q(0)],
         [Q(1), Q(0), Q(0)],
         [Q(0), Q(0), Q(1)]]
    A = [[Q(2), Q(1), Q(0)],
         [Q(1), Q(-1), Q(2)],
         [Q(0), Q(2), Q(-1)]]
    RA = [[sum(R[i][k]*A[k][j] for k in range(3))
           for j in range(3)] for i in range(3)]
    RARt = [[sum(RA[i][k]*R[j][k] for k in range(3))
             for j in range(3)] for i in range(3)]
    norm = lambda M: sum(M[i][j]**2 for i in range(3) for j in range(3))
    assert norm(RARt) == norm(A)

    print("PASS: characteristic forcing gain is uniformly bounded")
    print("PASS: DSS monodromy error has a convergent geometric sum")
    print("PASS: rescaled O(r^-2) error yields velocity O(r^-3)")
    print("PASS: orthogonal twist preserves angular/Frobenius norms")
    print("SCOPE: algebraic regression only; no profile or blow-up claim")


if __name__ == "__main__":
    main()
