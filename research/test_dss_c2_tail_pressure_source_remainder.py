#!/usr/bin/env python3
"""Exact-rational check of degree-one source cancellation for non-axisymmetric tails."""
from fractions import Fraction as F
from test_dss_global_pressure_dipole_nonaxisymmetric import (
    add, const, cross, deriv, dot, make_profile, mul, scale, sphere_average, var,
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



def directional(U, X):
    """Angular directional derivative U dot grad_S X for tangent U."""
    out = []
    for component in X:
        value = {}
        for j in range(3):
            value = add(value, mul(U[j], deriv(component, j)))
        out.append(value)
    return out


def surface_divergence(X, omega):
    """div_S of the tangential projection of a polynomial vector field."""
    radial = dot(omega, X)
    tangent = [add(X[i], scale(mul(radial, omega[i]), -1))
               for i in range(3)]
    value = {}
    for i in range(3):
        value = add(value, deriv(tangent[i], i))
        for j in range(3):
            value = add(value, scale(
                mul(mul(omega[i], omega[j]), deriv(tangent[i], j)), -1))
    return value


def check_sharp_remainder_order():
    """A solenoidal r^-2 toroidal remainder produces a nonzero r^-5 dipole."""
    x, y, z = var(0), var(1), var(2)
    omega = [x, y, z]
    A, B, V = make_profile(mul(x, y), mul(x, z))
    chi = mul(y, z)
    T = cross(omega, [deriv(chi, i) for i in range(3)])

    # R=r^-2 T(omega) is divergence-free because T is tangential and
    # has zero surface divergence (a toroidal spherical field).
    if dot(omega, T):
        raise ArithmeticError("remainder angular field is not tangential")
    if surface_divergence(T, omega):
        raise ArithmeticError("remainder angular field is not surface-solenoidal")

    # The coefficient of r^-4 in the cross part of N(W0+R)-N(W0) is
    # C=-2 A T + B.grad_S T + T.grad_S V. Its divergence is r^-5
    # times (-2 C_r + div_S C_tan).
    BT = directional(B, T)
    TV = directional(T, V)
    C = [add(add(scale(mul(A, T[i]), -2), BT[i]), TV[i])
         for i in range(3)]
    C_radial = dot(omega, C)
    source = add(scale(C_radial, -2), surface_divergence(C, omega))
    dipole = tuple(3 * sphere_average(mul(omega[i], source))
                   for i in range(3))
    if dipole != (F(0), F(-2), F(0)):
        raise ArithmeticError(f"unexpected sharp remainder dipole: {dipole}")
    return dipole


def main():
    x, y, z = var(0), var(1), var(2)
    phi, psi = mul(x, y), mul(x, z)
    A, B, V = make_profile(phi, psi)
    if sphere_average(mul(A, A)) != F(12, 5):
        raise ArithmeticError("unexpected nonzero radial-component norm")
    check(phi, psi)
    check(mul(y, z), mul(x, y))
    check(mul(x, z), mul(y, z))
    sharp = check_sharp_remainder_order()
    if sharp != (F(0), F(-2), F(0)):
        raise ArithmeticError(f"unexpected sharp remainder coefficient: {sharp}")
    print("PASS: non-axisymmetric homogeneous tails with nonzero radial component")
    print("PASS: exact spherical means of all three convective components vanish")
    print("PASS: divergence-free toroidal r^-2 remainder has exact nonzero r^-5 dipole coefficient (0,-2,0)")
    print("LIMIT: regression checks explicit profiles; the annular-flux proof is general")


if __name__ == "__main__":
    main()
