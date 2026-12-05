#!/usr/bin/env python3
"""Checks for the strain-form sharpening of the profile stretching bound.

The rational matrix test is exact. The Betchov identity test is a floating
point manufactured periodic-field regression, not a proof.
"""
from fractions import Fraction as F
import math
import random


def trace_free_matrix_cubic_bound():
    samples = [
        [[F(2), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]],
        [[F(1), F(2), F(0)], [F(2), F(-2), F(1)], [F(0), F(1), F(1)]],
        [[F(0), F(1), F(2)], [F(1), F(1), F(-1)], [F(2), F(-1), F(-1)]],
    ]
    for matrix in samples:
        trace = sum(matrix[i][i] for i in range(3))
        assert trace == 0
        norm_sq = sum(matrix[i][j] ** 2 for i in range(3) for j in range(3))
        cubic = sum(matrix[i][j] * matrix[j][k] * matrix[k][i]
                    for i in range(3) for j in range(3) for k in range(3))
        assert 6 * cubic * cubic <= norm_sq ** 3
    equality = samples[0]
    norm_sq = sum(equality[i][j] ** 2 for i in range(3) for j in range(3))
    cubic = sum(equality[i][j] * equality[j][k] * equality[k][i]
                for i in range(3) for j in range(3) for k in range(3))
    assert 6 * cubic * cubic == norm_sq ** 3


def betchov_periodic_regression():
    random.seed(20261205)
    n = 12
    modes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
             (0, 1, 1), (1, 0, 1), (1, -1, 1)]
    terms = []
    for wave in modes:
        def perpendicular():
            vector = [random.uniform(-1, 1) for _ in range(3)]
            dot = sum(wave[i] * vector[i] for i in range(3))
            square = sum(value * value for value in wave)
            return [vector[i] - dot * wave[i] / square for i in range(3)]
        terms.append((wave, perpendicular(), perpendicular(), random.random() * 6.28))

    sum_strain_cubic = 0.0
    sum_vorticity_stretch = 0.0
    for ix in range(n):
        for iy in range(n):
            for iz in range(n):
                point = (2 * math.pi * ix / n, 2 * math.pi * iy / n,
                         2 * math.pi * iz / n)
                gradient = [[0.0] * 3 for _ in range(3)]
                for wave, cosine_amp, sine_amp, phase in terms:
                    theta = sum(wave[j] * point[j] for j in range(3)) + phase
                    sn, cs = math.sin(theta), math.cos(theta)
                    for i in range(3):
                        for j in range(3):
                            gradient[i][j] += (-cosine_amp[i] * sn
                                               + sine_amp[i] * cs) * wave[j]
                strain = [[0.5 * (gradient[i][j] + gradient[j][i])
                           for j in range(3)] for i in range(3)]
                omega = [gradient[2][1] - gradient[1][2],
                         gradient[0][2] - gradient[2][0],
                         gradient[1][0] - gradient[0][1]]
                cubic = sum(strain[i][j] * strain[j][k] * strain[k][i]
                            for i in range(3) for j in range(3) for k in range(3))
                stretching = sum(omega[i] * strain[i][j] * omega[j]
                                 for i in range(3) for j in range(3))
                sum_strain_cubic += cubic
                sum_vorticity_stretch += stretching
    lhs = sum_strain_cubic / n**3
    rhs = -0.75 * sum_vorticity_stretch / n**3
    assert abs(lhs - rhs) < 1e-10, (lhs, rhs)


def main():
    trace_free_matrix_cubic_bound()
    betchov_periodic_regression()
    # 4/(3 sqrt(6)) * 2^(-3/2) = 1/(3 sqrt(3)).
    assert math.isclose(4 / (3 * math.sqrt(6) * 2 ** 1.5),
                        1 / (3 * math.sqrt(3)), rel_tol=1e-15)
    print("PASS: exact strain matrix bound, Betchov regression, and sharp coefficient")


if __name__ == "__main__":
    main()
