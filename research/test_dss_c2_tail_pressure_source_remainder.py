#!/usr/bin/env python3
"""Exact-rational check of degree-one source cancellation for non-axisymmetric tails."""
from fractions import Fraction as F
from test_dss_global_pressure_dipole_nonaxisymmetric import (
    add, const, deriv, dot, make_profile, mul, scale, sphere_average, var,
)


def homogeneous_convective(A, B, V):
    """G_i for W=r^-1 V: G=-A V + B dot grad_ambient(V)."""
    G = []
    for i in range(3):
        directional = {}
        for j in range(3):
            directional = add(directional, mul(B[j], deriv(V[i], j)))
        G.append(add(scale(mul(A, V[i]), -1), directional))
    return G


def check(phi, psi):
    A, B, V = make_profile(phi, psi)
    if sphere_average(mul(A, A)) <= 0:
        raise ArithmeticError("test profile must have a nonzero radial component")
    G = homogeneous_convective(A, B, V)
    means = tuple(sphere_average(g) for g in G)
    if means != (F(0), F(0), F(0)):
        raise ArithmeticError(f"nonzero homogeneous convective mean: {means}")
    return means


def main():
    x, y, z = var(0), var(1), var(2)
    phi, psi = mul(x, y), mul(x, z)
    A, B, V = make_profile(phi, psi)
    if sphere_average(mul(A, A)) != F(12, 5):
        raise ArithmeticError("unexpected nonzero radial-component norm")
    check(phi, psi)
    check(mul(y, z), mul(x, y))
    check(mul(x, z), mul(y, z))
    print("PASS: non-axisymmetric homogeneous tails with nonzero radial component")
    print("PASS: exact spherical means of all three convective components vanish")
    print("LIMIT: regression checks explicit profiles; the annular-flux proof is general")


if __name__ == "__main__":
    main()
