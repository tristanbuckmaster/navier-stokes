#!/usr/bin/env python3
"""Exact-rational regression checks for the sharp trace-free 3x3 bound.

The analytic inequality is proved in PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md.
This script checks the matrix decomposition identity, representative rational
cases, and the sharp equality case; finite tests are not a proof for all A.
"""
import random
from fractions import Fraction as F


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(3)), F(0))
         for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum((a[i][i] for i in range(3)), F(0))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def frobenius_sq(a):
    return sum((entry * entry for row in a for entry in row), F(0))


def scale(a, factor):
    return [[factor * value for value in row] for row in a]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(3)] for i in range(3)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def check_trace_free_matrix(a):
    if len(a) != 3 or any(len(row) != 3 for row in a):
        raise ValueError("expected a 3x3 matrix")
    if trace(a) != 0:
        raise ValueError("matrix must be trace-free")

    at = transpose(a)
    s = scale(add(a, at), F(1, 2))
    k_mat = scale(sub(a, at), F(1, 2))
    # For Kx = k cross x:
    k = (k_mat[2][1], k_mat[0][2], k_mat[1][0])

    a2 = matmul(a, a)
    cubic = sum(
        (a[i][j] * a2[i][j] for i in range(3) for j in range(3)),
        F(0),
    )
    s3 = trace(matmul(matmul(s, s), s))
    sks = dot(k, [sum((s[i][j] * k[j] for j in range(3)), F(0))
                  for i in range(3)])
    assert cubic == s3 - sks, (cubic, s3, sks)

    norm_sq = frobenius_sq(a)
    assert 6 * cubic * cubic <= norm_sq ** 3, (a, cubic, norm_sq)
    return cubic, norm_sq


def main():
    equality = [
        [F(2), F(0), F(0)],
        [F(0), F(-1), F(0)],
        [F(0), F(0), F(-1)],
    ]
    cubic, norm_sq = check_trace_free_matrix(equality)
    assert cubic == 6
    assert norm_sq == 6
    assert 6 * cubic * cubic == norm_sq ** 3

    cases = [
        [[F(0), F(1), F(2)],
         [F(-1), F(0), F(3)],
         [F(4), F(5), F(0)]],
        [[F(1), F(2), F(0)],
         [F(-3), F(-1), F(4)],
         [F(2), F(0), F(0)]],
        [[F(0), F(1), F(0)],
         [F(0), F(0), F(1)],
         [F(0), F(0), F(0)]],
        [[F(1, 2), F(2, 3), F(-1, 4)],
         [F(3, 5), F(-1, 2), F(7, 8)],
         [F(-1, 3), F(5, 6), F(0)]],
    ]
    for matrix in cases:
        check_trace_free_matrix(matrix)

    # Deterministic exact-rational stress cases; these are regression tests,
    # not a substitute for the analytic matrix proof in the accompanying note.
    rng = random.Random(20261205)
    for _ in range(256):
        matrix = [
            [F(rng.randint(-5, 5)) for _ in range(3)]
            for _ in range(3)
        ]
        matrix[2][2] = -(matrix[0][0] + matrix[1][1])
        check_trace_free_matrix(matrix)

    try:
        check_trace_free_matrix([
            [F(1), F(0), F(0)],
            [F(0), F(0), F(0)],
            [F(0), F(0), F(0)],
        ])
    except ValueError:
        pass
    else:
        raise AssertionError("non-trace-free matrix accepted")

    print("PASS: exact-rational trace-free matrix identity and bound")
    print("PASS: sharp equality case A = diag(2, -1, -1)")
    print("NOTE: finite regression cases do not replace the analytic proof")


if __name__ == "__main__":
    main()
