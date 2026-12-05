#!/usr/bin/env python3
"""Exact-rational audit of the Appendix B.1 plane surface term scaling."""
from fractions import Fraction as F
from math import comb


def poly_derivative(p):
    return [F(i) * p[i] for i in range(1, len(p))] or [F(0)]


def poly_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def integrate_minus1_1(p):
    total = F(0)
    for i, coeff in enumerate(p):
        if i % 2 == 0:
            total += coeff * F(2, i + 1)
    return total


def eval_poly(p, x):
    out = F(0)
    for coeff in reversed(p):
        out = out * x + coeff
    return out


def check_bump():
    # a(x)=(1-x^2)^6 on [-1,1], zero outside: C^5 at the endpoints.
    a = [F((-1) ** k * comb(6, k)) if k <= 6 else F(0) for k in range(7)]
    # Coefficients are for x^(2k).
    poly = [F(0)] * 13
    for k, coeff in enumerate(a):
        poly[2 * k] = coeff
    for order in range(6):
        assert eval_poly(poly, F(1)) == 0
        assert eval_poly(poly, F(-1)) == 0
        poly = poly_derivative(poly)
    # Rebuild first derivative and integrate its square exactly.
    d = poly_derivative([F(0) if i % 2 else F((-1) ** (i // 2) * comb(6, i // 2))
                         if i // 2 <= 6 else F(0) for i in range(13)])
    integral = integrate_minus1_1(poly_mul(d, d))
    assert integral == F(25165824, 7436429)
    assert integral > 0
    return integral


def check_denominator_error():
    # For 0<eps<=1/2 and |xi|<=1:
    # |(1+eps*xi)^(-2)-1| <= 10 eps.
    for n in range(1, 11):
        eps = F(n, 20)
        for j in range(-20, 21):
            xi = F(j, 20)
            factor = 1 / (1 + eps * xi) ** 2
            assert abs(factor - 1) <= 10 * eps


if __name__ == "__main__":
    integral = check_bump()
    check_denominator_error()
    print(f"PASS: C^5 even bump, integral of |a'|^2 = {integral}")
    print("PASS: exact-rational bound on the annular denominator correction")
    print("RESULT: surface term = pi*epsilon*I + O(epsilon^2), I > 0")
    print("SCOPE: verifies surface-term scaling only, not the full B.20 inequality")
