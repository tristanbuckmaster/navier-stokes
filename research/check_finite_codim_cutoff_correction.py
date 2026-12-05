#!/usr/bin/env python3
"""Exact-rational toy checks for finite-codimensional cutoff correction.

This verifies finite-dimensional constraint cancellation and the exponent
bookkeeping. It does not verify the PDE stable manifold or its hypotheses.
"""
from fractions import Fraction as F


def mat_vec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def main() -> None:
    # Toy restriction L|_E; nonzero determinant models transversality.
    A = [[F(1), F(1, 2)], [F(1, 3), F(1)]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    assert det == F(5, 6)

    A_inv = [
        [A[1][1] / det, -A[0][1] / det],
        [-A[1][0] / det, A[0][0] / det],
    ]
    v = [F(1), F(2)]
    c_over_epsilon = [-x for x in mat_vec(A_inv, v)]
    residual = [x + y for x, y in zip(v, mat_vec(A, c_over_epsilon))]
    assert residual == [F(0), F(0)]

    # Cutoff error O(R^-1/2), finite-rank correction O(R^-1/2):
    # their sum retains the same R exponent.
    cutoff_error_power = F(-1,  2)
    correction_power = F(-1, 2)
    corrected_error_power = max(cutoff_error_power, correction_power)
    assert corrected_error_power == F(-1, 2)

    # Base kinetic energy is O(R); the squared L2 correction is O(R^-1),
    # so the corrected datum still has energy O(R).
    base_energy_power = F(1)
    correction_energy_power = F(-1)
    corrected_energy_power = max(base_energy_power, correction_energy_power)
    assert corrected_energy_power == F(1)

    # To make C R^-1/2 <= epsilon, choose R >= C^2 epsilon^-2.
    # Since energy is O(R), the energy cost is O(epsilon^-2).
    error_decay_exponent = F(1, 2)
    radius_power_in_epsilon = F(1) / error_decay_exponent
    energy_power_in_epsilon = base_energy_power * radius_power_in_epsilon
    assert radius_power_in_epsilon == F(2)
    assert energy_power_in_epsilon == F(2)

    print("det(L|E) =", det)
    print("correction coefficients / epsilon =", c_over_epsilon)
    print("corrected constraints =", residual)
    print("corrected H1 error exponent =", corrected_error_power)
    print("corrected energy exponent =", corrected_energy_power)
    print("energy cost exponent in target error =", energy_power_in_epsilon)
    print("PASS: finite-dimensional correction and energy-scaling bookkeeping")


if __name__ == "__main__":
    main()