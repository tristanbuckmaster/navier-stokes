#!/usr/bin/env python3
"""Exact-rational regression for phase-average cancellation versus L2 size."""
from fractions import Fraction as Q


def frobenius_sq(a):
    return sum(a[i][j] * a[i][j] for i in range(3) for j in range(3))


def main():
    S = [[Q(2), Q(1, 3), Q(0)],
         [Q(1, 3), Q(-1), Q(2, 5)],
         [Q(0), Q(2, 5), Q(-1)]]
    assert S == [list(row) for row in zip(*S)]
    assert sum(S[i][i] for i in range(3)) == 0
    norm2 = frobenius_sq(S)
    assert norm2 > 0

    # Equal-duration phases S and -S have zero signed mean but positive
    # integrated squared Frobenius norm.
    P = Q(6, 1)
    mean = [[(P/2)*S[i][j] + (P/2)*(-S[i][j]) for j in range(3)]
            for i in range(3)]
    assert all(mean[i][j] == 0 for i in range(3) for j in range(3))
    phase_energy = (P/2)*norm2 + (P/2)*frobenius_sq(
        [[-S[i][j] for j in range(3)] for i in range(3)])
    assert phase_energy == P*norm2
    assert phase_energy > 0

    # Orthogonal conjugation preserves the Frobenius norm. Use a rational
    # 90-degree rotation in the xy-plane.
    Qrot = [[Q(0), Q(-1), Q(0)],
            [Q(1), Q(0), Q(0)],
            [Q(0), Q(0), Q(1)]]
    QS = [[sum(Qrot[i][k]*S[k][j] for k in range(3))
           for j in range(3)] for i in range(3)]
    QSt = [[sum(QS[i][k]*Qrot[j][k] for k in range(3))
            for j in range(3)] for i in range(3)]
    assert frobenius_sq(QSt) == norm2
    assert sum(QSt[i][i] for i in range(3)) == 0

    print("PASS: zero signed phase mean can coexist with positive L2 moment")
    print("PASS: orthogonal twisted monodromy preserves STF phase energy")
    print("SCOPE: exact algebra only; no profile or blow-up claim")


if __name__ == "__main__":
    main()
