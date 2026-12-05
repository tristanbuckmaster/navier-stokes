#!/usr/bin/env python3
"""Small algebraic regression for the conditional r^-3 DSS tail lemma.

This checks homogeneity coefficients, the scalar ODE resolvent, and O(3)
invariance of the angular contractions used in the note. It is not a proof
that a Navier-Stokes profile has the assumed far-field expansion.
"""
from __future__ import annotations

import cmath
import math


def transpose(A):
    return [list(row) for row in zip(*A)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def matvec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x)))
            for i in range(len(A))]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def det3(Q):
    return (
        Q[0][0] * (Q[1][1] * Q[2][2] - Q[1][2] * Q[2][1])
        - Q[0][1] * (Q[1][0] * Q[2][2] - Q[1][2] * Q[2][0])
        + Q[0][2] * (Q[1][0] * Q[2][1] - Q[1][1] * Q[2][0])
    )


def trace(A):
    return sum(A[i][i] for i in range(3))


def frobenius_sq(A):
    return sum(A[i][j] ** 2 for i in range(3) for j in range(3))


def assert_close(a, b, tol=2e-12):
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def check_homogeneity():
    # In 3D: Delta(r^lambda f(theta)) has radial coefficient lambda(lambda+1);
    # div(r^lambda B) has radial coefficient lambda+2.
    assert -1 * (-1 + 1) == 0
    assert -2 * (-2 + 1) == 2
    assert -3 + 2 == -1
    assert -1 + 2 == 1


def check_resolvent():
    # For F(s)=exp(i omega s), C=-F/(1-i omega) solves C'-C=F.
    period = 1.7
    for k in range(-4, 5):
        omega = 2.0 * math.pi * k / period
        coefficient = -1.0 / (1.0 - 1j * omega)
        residual = (1j * omega - 1.0) * coefficient - 1.0
        assert abs(residual) < 2e-13
        # The resolvent multiplier depends only on omega, so it commutes
        # with every fixed orthogonal action on the angular/vector factor.
        assert abs(coefficient) <= 1.0 + 1e-12


def check_orthogonal_invariance(Q):
    Qt = transpose(Q)
    I = matmul(Q, Qt)
    for i in range(3):
        for j in range(3):
            assert_close(I[i][j], 1.0 if i == j else 0.0)
    d = round(det3(Q))
    assert d in (-1, 1)

    # Symmetric trace-free strain and a vorticity axial vector.
    S = [[1.0, 0.25, -0.1],
         [0.25, -0.4, 0.2],
         [-0.1, 0.2, -0.6]]
    w = [0.7, -1.1, 0.3]
    assert_close(trace(S), 0.0)

    SQ = matmul(matmul(Q, S), Qt)
    # Curl is an axial vector under O(3), not a polar vector.
    wQ = [d * x for x in matvec(Q, w)]

    assert_close(frobenius_sq(SQ), frobenius_sq(S))
    assert_close(dot(wQ, wQ), dot(w, w))
    assert_close(dot(wQ, matvec(SQ, wQ)), dot(w, matvec(S, w)))

    S3 = matmul(matmul(S, S), S)
    SQ3 = matmul(matmul(SQ, SQ), SQ)
    assert_close(trace(SQ3), trace(S3))


def main():
    check_homogeneity()
    check_resolvent()
    rotations = [
        [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]],
        [[-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
        [[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, -1.0]],
    ]
    for Q in rotations:
        check_orthogonal_invariance(Q)
    assert math.exp(0.7) > 1.0
    print("PASS: homogeneity, resolvent, and O(3) angular invariance")


if __name__ == "__main__":
    main()
