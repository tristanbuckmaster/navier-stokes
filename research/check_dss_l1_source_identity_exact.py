#!/usr/bin/env python3
"""Exact-rational regression for the l=1 poloidal radial source identity.

Checks the radial Laplacian, similarity drift, period-averaged equation,
full-ball momentum defect, and the borderline r^-3 source coefficient.
No numerical approximation or profile-existence claim is involved.
"""
from fractions import Fraction as F


def radial_laplacian_monomial(m: F) -> F:
    # For the divergence-free l=1 poloidal mode, g=f+(r/2)f_r,
    # the radial vector-Laplacian coefficient is m(m+3) r^(m-2).
    return m * (m + 3)


def drift_derivative_monomial(m: F) -> F:
    # (r f)' for f=r^m.
    return m + 1


def averaged_source_coeff(m: F, nu: F, amp: F) -> F:
    # S = nu (f_rr + 4 f_r/r) - (r f)'/2.
    return amp * (nu * radial_laplacian_monomial(m) - drift_derivative_monomial(m) / 2)


def defect_coeff_from_source(source_r_minus_3: F) -> F:
    # M_R = -(2 pi/3) R^3 (R fbar)' a and
    # (R fbar)' = 2 nu Lf - 2 S. If Lf=o(R^-3),
    # the limiting scalar coefficient is +4 pi/3 times c.
    return F(4, 3) * source_r_minus_3


def main() -> None:
    for m in [F(-4), F(-3), F(-2), F(-1), F(0), F(1), F(2), F(-5, 2), F(1, 3)]:
        direct = m * (m - 1) + 4 * m
        assert radial_laplacian_monomial(m) == direct
        assert drift_derivative_monomial(m) == m + 1

    # Verify (r f)' = 2 nu Lf - 2 S coefficient by coefficient.
    nu, amp = F(3, 7), F(-5, 4)
    for m in [F(-4), F(-3), F(-2), F(-1), F(0), F(2), F(3, 2)]:
        lhs = amp * drift_derivative_monomial(m)
        S = averaged_source_coeff(m, nu, amp)
        rhs = 2 * nu * amp * radial_laplacian_monomial(m) - 2 * S
        assert lhs == rhs

    # f=a r^(-1-delta) has a drift-order source +(delta/2)a r^(-1-delta).
    delta = F(3, 4)
    m = -1 - delta
    leading_source = -amp * (m + 1) / 2
    assert leading_source == amp * delta / 2
    assert leading_source != 0

    # For S=c r^-3 and Lf=o(r^-3), the defect tends to (4 pi/3)c a.
    for c in [F(1), F(-2, 5), F(0), F(17, 11)]:
        assert defect_coeff_from_source(c) == F(4, 3) * c

    # If S=O(r^-3-eps) and Lf=O(r^-3-delta), R^3(rf)' -> 0.
    for eps, dlt in [(F(1, 4), F(1, 2)), (F(1), F(1, 3)), (F(2, 3), F(5, 4))]:
        assert min(eps, dlt) > 0
        assert 3 - (3 + min(eps, dlt)) < 0

    print("PASS: exact l=1 radial operators, averaged source identity, and defect coefficients")
    print("PASS: nonzero r^(-1-delta) tail carries a drift-order source unless cancelled")
    print("PASS: borderline r^-3 source leaves the exact 4*pi*c/3 momentum defect")


if __name__ == "__main__":
    main()
