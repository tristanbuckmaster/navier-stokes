#!/usr/bin/env python3
"""Regression checks for the Betchov strain identity and DSS peak threshold.

The analytic proof is in PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md. The finite
Fourier test below is only a regression check, not a proof of the identity.
"""
from fractions import Fraction as F
import math
import random


def trace3(a):
    return sum(a[i][j] * a[j][k] * a[k][i]
               for i in range(3) for j in range(3) for k in range(3))


def frobenius_sq(a):
    return sum(a[i][j] ** 2 for i in range(3) for j in range(3))


def test_trace_free_strain_cubic_bound():
    matrices = [
        [[F(2), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]],
        [[F(1), F(2), F(0)], [F(2), F(-2), F(1)], [F(0), F(1), F(1)]],
        [[F(0), F(1), F(2)], [F(1), F(1), F(-1)], [F(2), F(-1), F(-1)]],
    ]
    for s in matrices:
        assert sum(s[i][i] for i in range(3)) == 0
        norm_sq = frobenius_sq(s)
        cubic = trace3(s)
        assert 6 * cubic * cubic <= norm_sq ** 3
    equality = matrices[0]
    assert 6 * trace3(equality) ** 2 == frobenius_sq(equality) ** 3

    rng = random.Random(20261205)
    for _ in range(64):
        a, b, c, d, e = [F(rng.randint(-5, 5)) for _ in range(5)]
        s = [[a, b, c], [b, d, e], [c, e, -a - d]]
        norm_sq = frobenius_sq(s)
        assert 6 * trace3(s) ** 2 <= norm_sq ** 3


def test_pointwise_cubic_decomposition():
    # Exact-rational checks of C(A) = tr(S^3) - (1/4) omega.S.omega
    # for deterministic trace-free gradient matrices.
    rng = random.Random(20261205)
    for _ in range(64):
        a = [[F(rng.randint(-5, 5)) for _ in range(3)] for _ in range(3)]
        a[2][2] = -(a[0][0] + a[1][1])
        strain = [[(a[i][j] + a[j][i]) / 2
                   for j in range(3)] for i in range(3)]
        omega = [a[2][1] - a[1][2],
                 a[0][2] - a[2][0],
                 a[1][0] - a[0][1]]
        cubic = sum(a[k][j] * a[i][k] * a[i][j]
                    for i in range(3) for j in range(3) for k in range(3))
        stretch = sum(omega[i] * strain[i][j] * omega[j]
                      for i in range(3) for j in range(3))
        assert cubic == trace3(strain) - F(1, 4) * stretch


def test_periodic_betchov_regression():
    # Build a periodic divergence-free Fourier polynomial. Each amplitude
    # vector is projected perpendicular to its wave vector.
    random.seed(20261205)
    n = 12
    modes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
             (0, 1, 1), (1, 0, 1), (1, -1, 1)]
    terms = []
    for wave in modes:
        def perpendicular():
            v = [random.uniform(-1, 1) for _ in range(3)]
            dot = sum(wave[i] * v[i] for i in range(3))
            square = sum(x * x for x in wave)
            return [v[i] - dot * wave[i] / square for i in range(3)]
        terms.append((wave, perpendicular(), perpendicular(),
                      random.random() * 6.28))

    cubic_sum = stretch_sum = 0.0
    for ix in range(n):
        for iy in range(n):
            for iz in range(n):
                point = (2 * math.pi * ix / n, 2 * math.pi * iy / n,
                         2 * math.pi * iz / n)
                grad = [[0.0] * 3 for _ in range(3)]
                for wave, ca, sa, phase in terms:
                    theta = sum(wave[j] * point[j] for j in range(3)) + phase
                    sn, cs = math.sin(theta), math.cos(theta)
                    for i in range(3):
                        for j in range(3):
                            grad[i][j] += (-ca[i] * sn + sa[i] * cs) * wave[j]
                strain = [[0.5 * (grad[i][j] + grad[j][i])
                           for j in range(3)] for i in range(3)]
                omega = [grad[2][1] - grad[1][2],
                         grad[0][2] - grad[2][0],
                         grad[1][0] - grad[0][1]]
                cubic_sum += sum(strain[i][j] * strain[j][k] * strain[k][i]
                                 for i in range(3) for j in range(3)
                                 for k in range(3))
                stretch_sum += sum(omega[i] * strain[i][j] * omega[j]
                                   for i in range(3) for j in range(3))
    assert abs(cubic_sum / n**3 + 0.75 * stretch_sum / n**3) < 1e-10


def test_sharp_sobolev_threshold_algebra():
    # Aubin-Talenti sharp scalar Sobolev constant in dimension three.
    c_s = 2 ** (2 / 3) / (math.sqrt(3) * math.pi ** (2 / 3))
    c_eff = (4 / (3 * math.sqrt(6))) * c_s ** 1.5 / (2 ** 1.5)
    expected = 2 / (3 ** (9 / 4) * math.pi)
    assert math.isclose(c_eff, expected, rel_tol=2e-15)
    assert math.isclose(c_eff ** 4 * math.pi ** 4,
                        16 / (3 ** 9), rel_tol=3e-15)

    new_threshold = 3 * math.sqrt(6) * math.pi
    pointwise_threshold = 2 * math.sqrt(3) * math.pi
    earlier_threshold = math.sqrt(2) * math.pi
    assert math.isclose((new_threshold / pointwise_threshold) ** 2,
                        9 / 2, rel_tol=2e-15)
    assert math.isclose((new_threshold / earlier_threshold) ** 2,
                        27, rel_tol=2e-15)

    # The minimizing ratio is r = sqrt(3/(4 nu)).
    for nu in (0.25, 1.0, 4.0):
        r = math.sqrt(3 / (4 * nu))
        minimum = nu * math.sqrt(r) + 0.25 * r ** (-1.5)
        assert math.isclose(minimum, (4 * nu / 3) ** 0.75,
                            rel_tol=2e-15)
        assert math.isclose(minimum / c_eff,
                            new_threshold * nu ** 0.75,
                            rel_tol=4e-15)


def main():
    test_trace_free_strain_cubic_bound()
    test_pointwise_cubic_decomposition()
    test_periodic_betchov_regression()
    test_sharp_sobolev_threshold_algebra()
    print("PASS: trace-free strain inequality, Betchov regression, and sharp peak threshold")


if __name__ == "__main__":
    main()
