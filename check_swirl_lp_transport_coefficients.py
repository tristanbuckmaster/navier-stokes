#!/usr/bin/env python3
"""Exact-rational regression for the 5D swirl L^p transport identity.

The coefficient check is supplemented by an exact polynomial integration-by-
parts witness with V(x)=x and xi(x)=(1-x^2)^2 on [-1,1].  This tests the
conservative-flux factor (p-1)/p without floating-point quadrature.
"""
from fractions import Fraction as F


def coefficients(p: int):
    if type(p) is not int or p < 2:
        raise ValueError("p must be an integer >= 2")
    time = F(1, p)
    transport = F(p - 1, p)
    div_v = F(2, 1)
    diffusion = F(4 * (p - 1), p * p)
    gronwall_norm = F(2 * (p - 1), p)
    return time, transport, div_v, diffusion, gronwall_norm


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return trim(out)


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def derivative(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def integral_minus1_1(poly):
    total = F(0)
    for degree, coefficient in enumerate(poly):
        if degree % 2 == 0:
            total += coefficient * F(2, degree + 1)
    return total


def polynomial_transport_witness(p: int):
    # xi=(1-x^2)^2 = 1 - 2x^2 + x^4; V=x; div(V)=1.
    xi = [F(1), F(0), F(-2), F(0), F(1)]
    xi_p = [F(1)]
    xi_pm1 = [F(1)]
    for _ in range(p):
        xi_p = mul(xi_p, xi)
    for _ in range(p - 1):
        xi_pm1 = mul(xi_pm1, xi)

    # div(V*xi) = xi + x*xi', since V=x.
    x_xi_prime = [F(0)] + derivative(xi)
    conservative_divergence = add(xi, x_xi_prime)
    lhs_poly = mul(xi_pm1, conservative_divergence)

    lhs = integral_minus1_1(lhs_poly)
    rhs = F(p - 1, p) * integral_minus1_1(xi_p)
    assert lhs == rhs, (p, lhs, rhs)
    return lhs, rhs



def beta_half_integer(q: int, k: int = 0):
    """Exact B(5/2+k, q+1), the radial moment on the unit 5-ball."""
    if type(q) is not int or q < 0 or type(k) is not int or k < 0:
        raise ValueError("q and k must be nonnegative integers")
    numerator = F(1)
    for j in range(1, q + 1):
        numerator *= j
    denominator = F(1)
    for j in range(q + 1):
        denominator *= F(5 + 2 * k + 2 * j, 2)
    return numerator / denominator


def five_dimensional_radial_transport_witness(p: int, m: int = 2):
    """Exact 5D ball witness for div(V)=2a and xi=(1-|X|^2)^m.

    Take V=diag(a,a,a,a,-2a)X, so div(V)=2a. Angular averaging gives
    <X.B.X> = tr(B)|X|^2/5 = 2a|X|^2/5. The radial beta moments then
    evaluate the transport integral without floating-point quadrature.
    """
    if type(p) is not int or p < 2 or type(m) is not int or m < 2:
        raise ValueError("p >= 2 and m >= 2 are required")
    delta = F(2)  # div(V) with a=1
    mass = beta_half_integer(m * p)
    radial_first_moment = beta_half_integer(m * p - 1, 1)
    # Integral xi^(p-1) div(V xi) = delta*int(xi^p)
    #   - (2m delta/5)*int(|X|^2 (1-|X|^2)^(mp-1)).
    lhs = delta * mass - F(2 * m, 5) * delta * radial_first_moment
    rhs = F(p - 1, p) * delta * mass
    assert lhs == rhs, (p, m, lhs, rhs)
    return lhs, rhs

def main():
    for p in range(2, 65):
        time, transport, div_v, diffusion, exponent = coefficients(p)
        assert p * time == 1
        assert p * transport * div_v == 2 * (p - 1)
        # The quotient equation is advective with +2a*xi on the left.
        # Since div_5(V)=2a, this is exactly the source-free conservative
        # equation. Moving the transport term to the energy identity yields
        # the signed production coefficient -2(p-1) int a |xi|^p.
        strain_coefficient = -p * transport * div_v
        assert strain_coefficient == -2 * (p - 1)
        assert diffusion * p == F(4 * (p - 1), p)
        assert exponent == F(2 * (p - 1), p)
        if p == 2:
            assert strain_coefficient == -2
            assert p * diffusion == 2
        assert exponent < 2

    for p in range(2, 18, 2):
        polynomial_transport_witness(p)

    for p in range(2, 65):
        five_dimensional_radial_transport_witness(p)

    assert coefficients(2)[-1] == 1
    assert coefficients(64)[-1] == F(63, 32)
    print("PASS: exact-rational L^p transport/diffusion coefficients for p=2..64")
    print("PASS: compact polynomial transport witness for even p=2..16")
    print("PASS: exact 5D radial-ball transport witness for p=2..64")
    print("PASS: Gronwall exponent is 2(p-1)/p and converges to 2")


if __name__ == "__main__":
    main()
