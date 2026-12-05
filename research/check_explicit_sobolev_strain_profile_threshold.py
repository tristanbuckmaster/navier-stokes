#!/usr/bin/env python3
"""Exact-rational regression checks for the explicit strain-profile threshold.

This checks finite-dimensional algebra and coefficient reductions. It does not
prove the Sobolev inequality, the PDE integrations by parts, or profile existence.
Only the Python standard library is required.
"""
from fractions import Fraction as F
from itertools import product


def transpose(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(3)] for i in range(3)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def scale(c, a):
    return [[c * a[i][j] for j in range(3)] for i in range(3)]


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum(a[i][i] for i in range(3))


def frobenius_sq(a):
    return sum(x * x for row in a for x in row)


def inner(a, b):
    return sum(a[i][j] * b[i][j] for i in range(3) for j in range(3))


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def outer(a, b):
    return [[a[i] * b[j] for j in range(3)] for i in range(3)]


def strain(a):
    return scale(F(1, 2), add(a, transpose(a)))


def vorticity(a):
    return (
        a[2][1] - a[1][2],
        a[0][2] - a[2][0],
        a[1][0] - a[0][1],
    )


def cubic_contraction(a):
    # Sum_ij (A^2)_ij A_ij = tr(A^T A^2).
    return inner(matmul(a, a), a)


def cubic_strain_decomposition(a):
    s = strain(a)
    omega = vorticity(a)
    s3 = trace(matmul(matmul(s, s), s))
    omega_s_omega = sum(
        omega[i] * s[i][j] * omega[j]
        for i in range(3) for j in range(3)
    )
    return s3 - F(1, 4) * omega_s_omega


def check_matrix_algebra():
    checked = 0
    for values in product((-1, 0, 1), repeat=8):
        a = [
            [F(values[0]), F(values[1]), F(values[2])],
            [F(values[3]), F(values[4]), F(values[5])],
            [F(values[6]), F(values[7]), -F(values[0] + values[4])],
        ]
        assert trace(a) == 0
        assert cubic_contraction(a) == cubic_strain_decomposition(a)

        s = strain(a)
        s2 = frobenius_sq(s)
        s3 = trace(matmul(matmul(s, s), s))
        assert 6 * s3 * s3 <= s2 ** 3
        checked += 1

    # Equality in the trace-free symmetric cubic bound: eigenvalues (2,-1,-1).
    s = [[F(2), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]]
    s2 = frobenius_sq(s)
    s3 = trace(matmul(matmul(s, s), s))
    assert s2 == 6 and s3 == 6 and 6 * s3 * s3 == s2 ** 3
    return checked


def check_symmetric_gradient_symbols():
    checked = 0
    for xi in product(range(-2, 3), repeat=3):
        if xi == (0, 0, 0):
            continue
        xi2 = dot(xi, xi)
        for v in product(range(-2, 3), repeat=3):
            if dot(xi, v) != 0 or v == (0, 0, 0):
                continue
            a = outer(v, xi)
            s = strain(a)
            # For a transverse Fourier mode, |sym(v tensor xi)|^2
            # equals one half of |v tensor xi|^2.
            assert 2 * frobenius_sq(s) == frobenius_sq(a)
            # Likewise ||grad S||^2 has symbol one half of ||Delta W||^2.
            assert 2 * xi2 * frobenius_sq(s) == xi2 ** 2 * dot(v, v)
            checked += 1
    return checked
def check_scalar_coefficient_algebra():
    # Weighted AM-GM: 27 (x + 1/4)^4 >= 64 x^3, with equality at x=3/4.
    tested = 0
    for numerator in range(1, 25):
        for denominator in range(1, 25):
            x = F(numerator, denominator)
            assert 27 * (x + F(1, 4)) ** 4 >= 64 * x ** 3
            tested += 1
    x = F(3, 4)
    assert 27 * (x + F(1, 4)) ** 4 == 64 * x ** 3

    # Aubin-Talenti extremizer f=(1+|x|^2)^(-1/2):
    # integral f^6 = (pi^2)/4; integral |grad f|^2 = 3(pi^2)/4.
    # Therefore C_S^6 = 16/(27 pi^4).
    assert F(1, 4) / (F(3, 4) ** 3) == F(16, 27)

    # C_0^2 = 4/(81 sqrt(3) pi^2), and
    # (4/3)^(3/2) / C_0^2 = 54 pi^2.
    # The sqrt(3) and pi^2 factors cancel; this checks the exact rational part.
    assert F(8, 3) / F(4, 81) == 54
    return tested


def main():
    matrices = check_matrix_algebra()
    modes = check_symmetric_gradient_symbols()
    young = check_scalar_coefficient_algebra()
    print(f"PASS: {matrices} exact trace-free matrix fixtures")
    print(f"PASS: {modes} exact transverse Fourier-symbol fixtures")
    print(f"PASS: {young} exact rational weighted-AM-GM fixtures")
    print("PASS: sharp trace-free cubic equality and Sobolev coefficient reductions")


if __name__ == "__main__":
    main()
