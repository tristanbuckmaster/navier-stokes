#!/usr/bin/env python3
"""Exact-rational regression for the leading profile energy/dilation cancellation.

The cutoff is one on rho <= 1, follows a polynomial in z=rho-1 on
[1,2], and vanishes for rho >= 2.  We verify
  I = integral_0^infinity chi(rho)^2 d rho,
  J = integral_0^infinity rho (chi(rho)^2)' d rho = -I,
so the leading R coefficients of E_R and D_R cancel exactly.
"""
from fractions import Fraction as Q


def trim(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += Q(x) * Q(y)
    return trim(out)


def deriv(poly):
    return trim([Q(i) * Q(poly[i]) for i in range(1, len(poly))] or [Q(0)])


def integrate_0_1(poly):
    return sum((Q(c) / Q(i + 1) for i, c in enumerate(poly)), Q(0))


def check(name, transition):
    chi_sq = mul(transition, transition)
    i_chi = Q(1) + integrate_0_1(chi_sq)
    rho_times_derivative = mul([Q(1), Q(1)], deriv(chi_sq))
    j_chi = integrate_0_1(rho_times_derivative)
    assert i_chi + j_chi == 0, (name, i_chi, j_chi)

    # Check the combined leading coefficient for exact rational R and mass.
    radius = Q(7, 3)
    angular_mass = Q(11, 5)
    e_lead = radius * i_chi * angular_mass
    d_lead = radius * j_chi * angular_mass
    assert e_lead + d_lead == 0
    return name, i_chi, j_chi, e_lead + d_lead


def main():
    cubic = [Q(1), Q(0), Q(-3), Q(2)]
    quintic = [Q(1), Q(0), Q(0), Q(-10), Q(15), Q(-6)]
    results = [
        check("cubic", cubic),
        check("quintic", quintic),
    ]
    for name, i_chi, j_chi, residual in results:
        print(f"{name}: I={i_chi}, J={j_chi}, combined={residual}")
    assert results[1][1] == Q(643, 462)
    assert results[1][2] == Q(-643, 462)
    print("PASS: exact rational leading energy/dilation cancellation")


if __name__ == "__main__":
    main()
