#!/usr/bin/env python3
"""Exact-rational non-axisymmetric regression for the global pressure dipole."""
from fractions import Fraction as F


def clean(p):
    return {k: F(v) for k, v in p.items() if v}


def const(c):
    return {(0, 0, 0): F(c)} if c else {}


def var(i):
    e = [0, 0, 0]
    e[i] = 1
    return {tuple(e): F(1)}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(a, c):
    return clean({k: F(c) * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for ea, va in a.items():
        for eb, vb in b.items():
            e = tuple(ea[i] + eb[i] for i in range(3))
            out[e] = out.get(e, F(0)) + va * vb
    return clean(out)


def deriv(a, i):
    out = {}
    for e, c in a.items():
        if e[i]:
            q = list(e)
            q[i] -= 1
            out[tuple(q)] = c * e[i]
    return clean(out)


def dot(a, b):
    out = {}
    for i in range(3):
        out = add(out, mul(a[i], b[i]))
    return out


def cross(a, b):
    return [
        add(mul(a[1], b[2]), scale(mul(a[2], b[1]), -1)),
        add(mul(a[2], b[0]), scale(mul(a[0], b[2]), -1)),
        add(mul(a[0], b[1]), scale(mul(a[1], b[0]), -1)),
    ]


def ddf(n):
    if n <= 0:
        return 1
    out = 1
    for k in range(n, 0, -2):
        out *= k
    return out


def sphere_average(p):
    """Return (4*pi)^-1 integral_S2 p d omega exactly."""
    out = F(0)
    for (i, j, k), c in p.items():
        if i % 2 or j % 2 or k % 2:
            continue
        numerator = ddf(i - 1) * ddf(j - 1) * ddf(k - 1)
        denominator = ddf(i + j + k + 1)
        out += c * F(numerator, denominator)
    return out


def make_profile(phi, psi, degree=2):
    omega = [var(0), var(1), var(2)]
    grad_phi = [deriv(phi, i) for i in range(3)]
    grad_psi = [deriv(psi, i) for i in range(3)]
    toroidal = cross(omega, grad_psi)
    B = [add(add(grad_phi[i], scale(mul(phi, omega[i]), -degree)),
             toroidal[i]) for i in range(3)]
    A = scale(phi, degree * (degree + 1))
    V = [add(mul(A, omega[i]), B[i]) for i in range(3)]
    return A, B, V


def verify(phi, psi, expected_d=None):
    A, B, V = make_profile(phi, psi)
    omega = [var(0), var(1), var(2)]

    # Tangency: omega dot B = degree*phi*(1-|omega|^2) on the sphere.
    radial_B = dot(omega, B)
    r2 = add(add(mul(omega[0], omega[0]), mul(omega[1], omega[1])),
             mul(omega[2], omega[2]))
    tangency_residual = add(radial_B, scale(mul(phi, add(const(1), scale(r2, -1))), -2))
    if tangency_residual:
        raise ArithmeticError("surface-gradient tangency identity failed")

    grad_A = [deriv(A, i) for i in range(3)]
    B_grad_A = {}
    for i in range(3):
        B_grad_A = add(B_grad_A, mul(B[i], grad_A[i]))
    B2 = dot(B, B)
    C_r = add(add(scale(mul(A, A), -1), B_grad_A), scale(B2, -1))
    V2 = dot(V, V)

    b, c, d_flux, d_quad = [], [], [], []
    for i in range(3):
        Y = omega[i]
        # B is tangential, so B dot grad_S omega_i = B_i.
        bi = 3 * sphere_average(mul(Y, C_r))
        ci = 3 * sphere_average(add(mul(Y, mul(A, A)), mul(A, B[i])))
        di = (bi - ci) / 3
        dqi = -sphere_average(add(mul(Y, V2), scale(mul(A, B[i]), 2)))
        if di != dqi:
            raise ArithmeticError(f"component {i}: flux {di} != quadratic {dqi}")
        b.append(bi)
        c.append(ci)
        d_flux.append(di)
        d_quad.append(dqi)

    if expected_d is not None and tuple(d_flux) != tuple(map(F, expected_d)):
        raise ArithmeticError(f"unexpected dipole {d_flux}")
    return tuple(b), tuple(c), tuple(d_flux)


def main():
    x, y, z = var(0), var(1), var(2)
    phi = mul(x, y)
    psi = mul(x, z)
    b, c, d = verify(phi, psi, (F(-2, 3), F(0), F(0)))
    if b != (F(-4, 5), F(0), F(0)):
        raise ArithmeticError(f"unexpected b={b}")
    if c != (F(6, 5), F(0), F(0)):
        raise ArithmeticError(f"unexpected c={c}")
    # Coordinate-permuted non-axisymmetric witnesses exercise all components.
    verify(mul(y, z), mul(x, y))
    verify(mul(x, z), mul(y, z))
    print("PASS: non-axisymmetric solenoidal homogeneous profile")
    print("PASS: exact vector flux/quadratic dipole identity; d=(-2/3,0,0)")
    print("PASS: coordinate-permuted polynomial witnesses")


if __name__ == "__main__":
    main()
