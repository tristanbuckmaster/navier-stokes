#!/usr/bin/env python3
"""Finite-mode regression for covariant vector spherical-harmonic rotation.

Pure Python: no NumPy/SciPy dependency. Checks U_phi F = exp(-i m phi) F
for radial, spherical-gradient, and toroidal families.
"""
import cmath
import math


def assoc_legendre(l, m, x):
    if m < 0 or m > l:
        raise ValueError((l, m))
    pmm = 1.0
    if m:
        root = math.sqrt(max(0.0, 1.0 - x*x))
        fact = 1.0
        for _ in range(m):
            pmm *= -fact * root
            fact += 2.0
    if l == m:
        return pmm
    pm1 = x * (2*m + 1) * pmm
    if l == m + 1:
        return pm1
    p0, p1 = pmm, pm1
    for ell in range(m + 2, l + 1):
        p0, p1 = p1, ((2*ell-1)*x*p1 - (ell+m-1)*p0)/(ell-m)
    return p1


def d_assoc_legendre_dx(l, m, x):
    if l == m:
        # Differentiate the closed form P_m^m.
        if m == 0:
            return 0.0
        # P_m^m = c (1-x^2)^(m/2)
        p = assoc_legendre(m, m, x)
        return -m*x*p/(1.0-x*x)
    return (l*x*assoc_legendre(l, m, x)
            - (l+m)*assoc_legendre(l-1, m, x))/(x*x-1.0)


def harmonic_and_theta_derivative(l, m, theta, phi):
    if m < 0:
        y, dy = harmonic_and_theta_derivative(l, -m, theta, phi)
        sign = -1.0 if (-m) % 2 else 1.0
        return sign*y.conjugate(), sign*dy.conjugate()
    x = math.cos(theta)
    p = assoc_legendre(l, m, x)
    dp_dtheta = -math.sin(theta)*d_assoc_legendre_dx(l, m, x)
    phase = cmath.exp(1j*m*phi)
    return p*phase, dp_dtheta*phase


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c*x for x in a)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def rotate_z(alpha, v):
    c, s = math.cos(alpha), math.sin(alpha)
    return (c*v[0]-s*v[1], s*v[0]+c*v[1], v[2])


def frame(theta, phi):
    st, ct, sp, cp = math.sin(theta), math.cos(theta), math.sin(phi), math.cos(phi)
    omega = (st*cp, st*sp, ct)
    etheta = (ct*cp, ct*sp, -st)
    ephi = (-sp, cp, 0.0)
    return omega, etheta, ephi


def family(l, m, theta, phi, kind):
    y, dy = harmonic_and_theta_derivative(l, m, theta, phi)
    omega, etheta, ephi = frame(theta, phi)
    if kind == "radial":
        return scale(y, omega)
    grad = add(scale(dy, etheta), scale(1j*m*y/math.sin(theta), ephi))
    if kind == "poloidal":
        return grad
    if kind == "toroidal":
        return cross(omega, grad)
    raise ValueError(kind)


def close_vec(a, b, tol=2e-11):
    scale0 = max(1.0, *(abs(x) for x in a), *(abs(x) for x in b))
    return max(abs(x-y) for x, y in zip(a, b)) <= tol*scale0


def verify():
    points = [(0.37, 0.21), (0.81, 1.31), (1.22, 2.73), (2.04, 0.91)]
    angles = (0.19, 0.73, 1.41, 2.37)
    count = 0
    for ell in range(0, 9):
        for m in range(-ell, ell+1):
            kinds = ("radial",) if ell == 0 else ("radial", "poloidal", "toroidal")
            for theta, phi in points:
                for alpha in angles:
                    for kind in kinds:
                        # U_alpha F(omega) = R_alpha F(R_-alpha omega).
                        lhs = rotate_z(alpha, family(ell, m, theta, phi-alpha, kind))
                        rhs = scale(cmath.exp(-1j*m*alpha),
                                    family(ell, m, theta, phi, kind))
                        assert close_vec(lhs, rhs), (ell, m, kind, theta, phi, alpha, lhs, rhs)
                        count += 1
    print(f"PASS: covariant vector-harmonic rotation identities ({count} cases)")
    print("PASS: radial, poloidal and toroidal families have phase exp(-i*m*phi)")
    print("Scope: finite-mode numerical regression; analytic proof is in the research note")


if __name__ == "__main__":
    verify()
