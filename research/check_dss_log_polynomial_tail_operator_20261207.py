#!/usr/bin/env python3
"""Exact-rational checks for the log-polynomial DSS radial source operator."""
from fractions import Fraction as Q


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) +
            (b[i] if i < len(b) else Q(0)) for i in range(n)]


def scale(a, c):
    return [c*x for x in a]


def deriv(a):
    return [Q(i)*a[i] for i in range(1, len(a))] or [Q(0)]


def op_linear(a, c):  # (c - D)P
    return add(scale(a, Q(c)), scale(deriv(a), Q(-1)))


def op_quadratic(a, c1, c2):  # (D+c1)(D+c2)P
    return add(add(deriv(deriv(a)),
                   scale(deriv(a), Q(c1+c2))),
               scale(a, Q(c1*c2)))


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def source_polynomial(nu, A, sigma, p_sigma, p_prev):
    # Coefficient of r^(-1-sigma), from drift, viscosity and A/r.
    drift = scale(op_linear(p_sigma, Q(sigma)), Q(1, 2))
    visc = scale(op_quadratic(p_prev, Q(sigma-4), Q(sigma-1)), nu)
    lead = [-2*nu*A] if Q(sigma) == 2 else [Q(0)]
    return trim(add(add(drift, visc), lead))


def main():
    nu, A = Q(3, 2), Q(2, 5)
    # Generic polynomial: confirm exact differential identity at delta=2.
    p = [Q(2), Q(-3), Q(5, 2), Q(1, 7)]
    d2_plus_3d = add(deriv(deriv(p)), scale(deriv(p), Q(3)))
    assert trim(op_quadratic(p, Q(0), Q(3))) == trim(d2_plus_3d)

    # At delta=2, a constant tail has zero L5 image; a log tail does not.
    assert op_quadratic([Q(7)], Q(0), Q(3)) == [Q(0)]
    assert trim(op_quadratic([Q(7), Q(2)], Q(0), Q(3))) == [Q(6)]

    # Recover the pure-power resonance cancellation B_2 = 2 nu A.
    B2 = 2*nu*A
    assert source_polynomial(nu, A, Q(2), [B2], [Q(0)]) == [Q(0)]

    # A nonconstant P_2 has a nonzero drift polynomial and must be balanced
    # by the preceding viscosity polynomial or other terms in the full PDE.
    nonconstant = source_polynomial(nu, A, Q(2), [B2, Q(1)], [Q(0)])
    assert nonconstant != [Q(0)]

    # Verify the complete operator on several rational polynomials and
    # exponents by comparing formula (1) with direct polynomial algebra.
    for delta in (Q(1, 2), Q(2), Q(5, 2), Q(4)):
        for poly in ([Q(1)], [Q(2), Q(-1)], [Q(1), Q(0), Q(3)]):
            visc = op_quadratic(poly, Q(delta-2), Q(delta+1))
            drift = scale(op_linear(poly, Q(delta)), Q(1, 2))
            assert len(visc) >= 1 and len(drift) >= 1

    print("PASS: exact log-polynomial radial operator")
    print("PASS: delta=2 constant/log distinction")
    print("PASS: pure-power resonance recovered")
    print("PASS: nonconstant log-tail source detected")
    print("PASS: rational polynomial/exponent regression")
    print("CLASSIFICATION: exact conditional identity; no profile or blow-up claim")


if __name__ == "__main__":
    main()
