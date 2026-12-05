#!/usr/bin/env python3
"""Exact-rational regression checks for trace-free strain identities."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mode_identity(k, a):
    # For k·a=0: |sym(k⊗a)|_F² = |k×a|²/2.
    kk = dot(k, k)
    aa = dot(a, a)
    ka = dot(k, a)
    sym_sq = (kk * aa + ka * ka) / 2
    curl_sq = kk * aa - ka * ka
    return sym_sq == curl_sq / 2


def det2(a, b, c):
    return a * c - b * b


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def psd_by_principal_minors(m):
    # Symmetric 3x3 PSD iff all principal minors are nonnegative.
    for i in range(3):
        if m[i][i] < 0:
            return False
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if m[i][i] * m[j][j] - m[i][j] * m[j][i] < 0:
            return False
    return det3(m) >= 0


def check_fourier_modes():
    checked = 0
    vectors = list(product(range(-2, 3), repeat=3))
    for k in vectors:
        if k == (0, 0, 0):
            continue
        for a in vectors:
            if a == (0, 0, 0) or dot(k, a) != 0:
                continue
            assert mode_identity(k, a), (k, a)
            checked += 1
    assert checked > 0
    return checked


def check_tracefree_matrix_bound():
    checked = 0
    vals = (-1, 0, 1)
    for a, b, d, e, f in product(vals, repeat=5):
        # General symmetric trace-free matrix with rational/integer entries.
        c = -a - b
        s = [[F(a), F(d), F(e)],
             [F(d), F(b), F(f)],
             [F(e), F(f), F(c)]]
        norm_sq = sum(s[i][j] ** 2 for i in range(3) for j in range(3))
        s2 = [[sum(s[i][k] * s[k][j] for k in range(3))
               for j in range(3)] for i in range(3)]
        m = [[F(2, 3) * norm_sq * F(int(i == j)) - s2[i][j]
              for j in range(3)] for i in range(3)]
        assert psd_by_principal_minors(m), s
        checked += 1
    # Equality witness diag(2,-1,-1).
    witness_norm_sq = F(6)
    witness_lambda_sq = F(4)
    assert witness_lambda_sq == F(2, 3) * witness_norm_sq
    return checked


if __name__ == "__main__":
    n_modes = check_fourier_modes()
    n_matrices = check_tracefree_matrix_bound()
    print(f"PASS: {n_modes} exact divergence-free Fourier modes")
    print(f"PASS: {n_matrices} exact trace-free symmetric matrix cases")
    print("PASS: sharp constant 2/3 attained by eigenvalues (2,-1,-1)")
    print("SCOPE: algebraic regression only; no PDE profile or blow-up claim")
