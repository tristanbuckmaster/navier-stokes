#!/usr/bin/env python3
"""Exact-rational audit of the NS-47/NS-48 solenoidal resonance cancellation."""
from fractions import Fraction as F


def trim(poly):
    out = list(poly)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def add(a, b):
    n = max(len(a), len(b))
    return trim([
        (a[i] if i < len(a) else F(0))
        + (b[i] if i < len(b) else F(0))
        for i in range(n)
    ])


def scale(poly, q):
    return trim([F(q) * value for value in poly])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def deriv(poly):
    return trim([F(i) * poly[i] for i in range(1, len(poly))] or [F(0)])


def legendre(n):
    if n == 0:
        return [F(1)]
    if n == 1:
        return [F(0), F(1)]
    p0, p1 = [F(1)], [F(0), F(1)]
    for k in range(1, n):
        # (k+1) P_(k+1) = (2k+1)c P_k - k P_(k-1).
        cp = [F(0)] + p1
        p2 = scale(add(scale(cp, 2 * k + 1), scale(p0, -k)), F(1, k + 1))
        p0, p1 = p1, p2
    return p1


def integrate_minus1_1(poly):
    return sum(
        (coefficient * F(2, power + 1)
         for power, coefficient in enumerate(poly) if power % 2 == 0),
        F(0),
    )


def project(poly, degree):
    return F(2 * degree + 1, 2) * integrate_minus1_1(
        mul(poly, legendre(degree))
    )


def source_general(ell, f):
    """Angular part of the double divergence for U=r^(-ell-1)f(c)A."""
    c = [F(0), F(1)]
    one_minus_c2 = [F(1), F(0), F(-1)]
    fp = deriv(f)
    inner = add(mul(c, fp), scale(f, ell + 3))
    return scale(add(mul(one_minus_c2, inner), scale(f, -2)), 2)


def expected_47(ell):
    return add(
        scale(legendre(ell), F(-2 * ell * (ell - 1) * (2 * ell + 1), 2 * ell - 1)),
        scale(legendre(ell - 2), F(4 * ell * (ell - 1), 2 * ell - 1)),
    )


def expected_48(ell):
    return add(
        add(
            scale(legendre(ell + 2), F(-2 * (ell + 1) * (ell + 2), 2 * ell + 1)),
            scale(legendre(ell), F(2 * ell * (ell - 1), 2 * ell - 1)),
        ),
        scale(legendre(ell - 2), F(-4 * ell * (ell - 1), (2 * ell - 1) * (2 * ell + 1))),
    )


def expected_combination(ell, alpha, beta):
    return add(
        add(
            scale(
                legendre(ell + 2),
                F(-2 * (ell + 1) * (ell + 2), 2 * ell + 1) * beta,
            ),
            scale(
                legendre(ell),
                F(2 * ell * (ell - 1), 2 * ell - 1)
                * (beta - (2 * ell + 1) * alpha),
            ),
        ),
        scale(
            legendre(ell - 2),
            F(4 * ell * (ell - 1), 2 * ell - 1)
            * (alpha - beta / (2 * ell + 1)),
        ),
    )


def test_exact_two_family_cancellation():
    for ell in range(2, 33):
        p_lm1 = legendre(ell - 1)
        p_l = legendre(ell)
        p_lp1 = legendre(ell + 1)
        g47 = source_general(ell, deriv(p_lm1))
        g48 = source_general(ell, p_l)
        assert g47 == expected_47(ell), ("NS-47 identity", ell)
        assert g48 == expected_48(ell), ("NS-48 identity", ell)

        # General amplitudes, computed directly from the combined angular field.
        alpha, beta = F(3, 7), F(-5, 11)
        f = add(scale(deriv(p_lm1), alpha), scale(p_l, beta))
        direct = source_general(ell, f)
        expected = expected_combination(ell, alpha, beta)
        assert direct == expected, ("general combination", ell)
        assert direct == add(scale(g47, alpha), scale(g48, beta)), (
            "cross-stress linearity", ell
        )
        assert project(direct, ell + 2) == (
            F(-2 * (ell + 1) * (ell + 2), 2 * ell + 1) * beta
        )
        assert project(direct, ell) == (
            F(2 * ell * (ell - 1), 2 * ell - 1)
            * (beta - (2 * ell + 1) * alpha)
        )
        assert project(direct, ell - 2) == (
            F(4 * ell * (ell - 1), 2 * ell - 1)
            * (alpha - beta / (2 * ell + 1))
        )
        log_pressure_coefficient = project(direct, ell) / (2 * ell + 1)
        expected_log_coefficient = (
            F(2 * ell * (ell - 1), (2 * ell - 1) * (2 * ell + 1))
            * (beta - (2 * ell + 1) * alpha)
        )
        assert log_pressure_coefficient == expected_log_coefficient

        # Legendre derivative identity identifies the unique cancellation field.
        derivative_identity = add(deriv(p_lm1), scale(p_l, 2 * ell + 1))
        assert derivative_identity == deriv(p_lp1), ("derivative identity", ell)

        f_cancel = deriv(p_lp1)
        cancelled = source_general(ell, f_cancel)
        pure_top = scale(legendre(ell + 2), -2 * (ell + 1) * (ell + 2))
        assert cancelled == pure_top, ("pure upper mode", ell)
        assert project(cancelled, ell) == 0, ("resonant mode", ell)
        assert project(cancelled, ell - 2) == 0, ("lower mode", ell - 2)
        assert project(cancelled, ell + 2) == -2 * (ell + 1) * (ell + 2)

        # -Delta(C r^(-ell-1) P_(ell+2)) matches the pure upper-mode source.
        pressure_coefficient = F(-(ell + 1) * (ell + 2), 2 * ell + 3)
        radial_laplacian_factor = 2 * (2 * ell + 3)
        assert pressure_coefficient * radial_laplacian_factor == (
            -2 * (ell + 1) * (ell + 2)
        )


if __name__ == "__main__":
    test_exact_two_family_cancellation()
    print(
        "PASS: derivative-Legendre tail cancels P_ell and P_(ell-2), "
        "leaving only P_(ell+2), for ell=2..32"
    )
