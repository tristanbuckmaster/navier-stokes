#!/usr/bin/env python3
"""Exact-rational spot checks for the homogeneous angular pressure formula."""
from fractions import Fraction as Q


def source_constant_tensor(F, omega):
    # For constant F: S_F = 8 omega^T F omega - 2 tr(F).
    tr = sum(F[i][i] for i in range(3))
    quad = sum(omega[i] * F[i][j] * omega[j]
               for i in range(3) for j in range(3))
    return 8 * quad - 2 * tr


def direct_cartesian_constant_tensor(F, x):
    # r^4 * d_i d_j (r^-2 F_ij) = -2 tr(F) + 8 x^T F x / r^2.
    r2 = sum(v * v for v in x)
    tr = sum(F[i][i] for i in range(3))
    quad = sum(x[i] * F[i][j] * x[j]
               for i in range(3) for j in range(3))
    return -2 * tr + 8 * quad / r2


def main():
    F = [[Q(1), Q(0), Q(0)],
         [Q(0), Q(2), Q(0)],
         [Q(0), Q(0), Q(3)]]
    samples = [
        ((Q(1), Q(0), Q(0)), Q(-4)),
        ((Q(0), Q(1), Q(0)), Q(4)),
        ((Q(0), Q(0), Q(1)), Q(12)),
        ((Q(1), Q(1), Q(0)), Q(0)),
    ]
    for x, expected in samples:
        r2 = sum(v * v for v in x)
        omega = x if r2 == 1 else None
        # Use the scale-invariant Cartesian formula for non-unit samples.
        direct = direct_cartesian_constant_tensor(F, x)
        assert direct == expected
        if omega is not None:
            assert source_constant_tensor(F, omega) == expected

    # Antipodal parity of the constant-tensor angular source.
    for x, _ in samples:
        omega = x if sum(v * v for v in x) == 1 else None
        if omega is not None:
            minus = tuple(-v for v in omega)
            assert source_constant_tensor(F, omega) == source_constant_tensor(F, minus)

    print("PASS: exact-rational constant-tensor angular formula")
    print("SCOPE: algebraic spot checks; no candidate profile data or quadrature")


if __name__ == "__main__":
    main()
