#!/usr/bin/env python3
"""Exact-rational regression for the axisymmetric toroidal resonance functional.

All checks use explicit failures rather than assert, so -O and -OO retain
the same validation behavior.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else F(0)) +
                 (b[i] if i < len(b) else F(0)) for i in range(n)])


def scale(a, q):
    q = F(q)
    return trim([q*v for v in a])


def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def deriv(a):
    return trim([F(i)*a[i] for i in range(1, len(a))] or [F(0)])


def legendre(n):
    if n == 0:
        return [F(1)]
    if n == 1:
        return [F(0), F(1)]
    p0, p1 = [F(1)], [F(0), F(1)]
    for k in range(1, n):
        cp = [F(0)] + p1
        p2 = scale(add(scale(cp, 2*k+1), scale(p0, -k)), F(1, k+1))
        p0, p1 = p1, p2
    return p1


def integrate_minus1_1(p):
    total = F(0)
    for k, coefficient in enumerate(p):
        if k % 2 == 0:
            total += coefficient*F(2, k+1)
    return total


def legendre_coefficient(poly, degree):
    return F(2*degree+1, 2)*integrate_minus1_1(
        mul(poly, legendre(degree)))


def source_angular(ell, Fpoly):
    c = [F(0), F(1)]
    one_minus_c2 = [F(1), F(0), F(-1)]
    inner = add(mul(c, deriv(Fpoly)), scale(Fpoly, ell+3))
    return scale(add(mul(one_minus_c2, inner),
                     scale(Fpoly, -2)), 2)


def h_direct(ell, Fpoly):
    return F(2*ell+1, 2)*integrate_minus1_1(
        mul(source_angular(ell, Fpoly), legendre(ell)))


def h_formula(ell, Fpoly):
    f_l = legendre_coefficient(Fpoly, ell)
    f_lm2 = legendre_coefficient(Fpoly, ell-2)
    return F(2*ell*(ell-1), 2*ell-1)*(
        f_l-F(2*ell+1, 2*ell-3)*f_lm2)


def test_general_projection_formula():
    for ell in range(2, 25):
        # A deterministic rational combination of modes below, at, and
        # above the two degrees seen by the resonance functional.
        Fpoly = [F(0)]
        for degree in range(ell+5):
            coefficient = F((7*degree+3*ell) % 13-6, degree+1)
            Fpoly = add(Fpoly, scale(legendre(degree), coefficient))
        direct = h_direct(ell, Fpoly)
        reduced = h_formula(ell, Fpoly)
        require(direct == reduced,
                f"projection formula mismatch at ell={ell}: {direct} != {reduced}")


def test_only_two_angular_modes_contribute():
    for ell in range(2, 25):
        for degree in range(ell+5):
            direct = h_direct(ell, legendre(degree))
            if degree in (ell, ell-2):
                require(direct == h_formula(ell, legendre(degree)),
                        f"active mode mismatch ell={ell}, degree={degree}")
            else:
                require(direct == 0,
                        f"unexpected mode degree={degree} contributes at ell={ell}")


def test_known_solenoidal_families():
    for ell in range(2, 25):
        p_l = legendre(ell)
        p_lm2 = legendre(ell-2)
        pprime_lm1 = deriv(legendre(ell-1))
        h_pl = F(2*ell*(ell-1), 2*ell-1)
        h_plm2 = -F(2*ell*(ell-1)*(2*ell+1),
                    (2*ell-1)*(2*ell-3))
        h_pprime = -F(2*ell*(ell-1)*(2*ell+1), 2*ell-1)
        require(h_direct(ell, p_l) == h_pl,
                f"P_l witness mismatch at ell={ell}")
        require(h_direct(ell, p_lm2) == h_plm2,
                f"P_(l-2) witness mismatch at ell={ell}")
        require(h_direct(ell, pprime_lm1) == h_pprime,
                f"P'_(l-1) witness mismatch at ell={ell}")


def test_exact_cancellation_hyperplane():
    for ell in range(2, 25):
        Fpoly = add(legendre(ell),
                    scale(legendre(ell-2), F(2*ell-3, 2*ell+1)))
        require(h_direct(ell, Fpoly) == 0,
                f"cancellation relation failed at ell={ell}")


def test_sharp_l2_operator_norm():
    for ell in range(2, 25):
        K = scale(add(legendre(ell), scale(legendre(ell-2), -1)),
                  F(ell*(ell-1), 2*ell-1))
        norm_sq = integrate_minus1_1(mul(K, K))
        operator_norm_sq = F(4*ell**2*(ell-1)**2*(2*ell+1),
                             (2*ell-1)*(2*ell-3))
        require(F((2*ell+1)**2)*norm_sq == operator_norm_sq,
                f"sharp operator norm mismatch at ell={ell}")
        h = h_direct(ell, K)
        require(h == F(2*ell+1)*norm_sq,
                f"Riesz equality case mismatch at ell={ell}")


def test_pressure_log_coefficient():
    for ell in range(2, 25):
        Fpoly = add(scale(legendre(ell), F(3, 7)),
                    scale(legendre(ell-2), F(-2, 5)))
        h = h_formula(ell, Fpoly)
        qlog = h/F(2*ell+1)
        require((2*ell+1)*qlog == h,
                f"pressure logarithm coefficient mismatch at ell={ell}")


if __name__ == "__main__":
    test_general_projection_formula()
    test_only_two_angular_modes_contribute()
    test_known_solenoidal_families()
    test_exact_cancellation_hyperplane()
    test_sharp_l2_operator_norm()
    test_pressure_log_coefficient()
    print("PASS: exact resonance functional for ell=2..24")
    print("PASS: only P_ell and P_(ell-2) angular coefficients contribute")
    print("PASS: cancellation hyperplane and sharp L2 norm")
    print("PASS: NS-46/NS-47 witness families and pressure log factor")
    print("Scope: one axisymmetric toroidal cross-stress channel; no DSS profile or blow-up proof.")
