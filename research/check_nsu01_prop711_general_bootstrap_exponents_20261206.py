#!/usr/bin/env python3
"""Exact-rational audit of the Proposition 7.11 two-step smoothing exponents.

Checks Young relations, heat/Stokes scaling exponents, time-integrability,
the general r>6 family, and the balanced r=9 choice. This is algebraic
regression only; it does not prove the mild identity or PDE regularity.
"""

from fractions import Fraction as F


def parameters(r: F):
    if r <= 6:
        raise ValueError("the two-step bootstrap requires finite r > 6")
    a1 = 3 * r / (2 * r + 3)
    a2 = r / (r - 2)
    beta1 = 2 - 3 / (2 * a1)
    beta2 = 2 - 3 / (2 * a2)
    alpha1 = F(3, 2) * (F(1, 6) - 1 / r)
    alpha2 = F(3, 2) / r
    b = F(1, 2) - F(3, 2) / r
    c1 = 1 / (1 - beta1)
    c2 = 1 / (1 - beta2)
    return a1, a2, beta1, beta2, alpha1, alpha2, b, c1, c2


def check_young_and_scaling(r: F) -> None:
    a1, a2, beta1, beta2, alpha1, alpha2, b, c1, c2 = parameters(r)

    # Young convolution relations for L^3 * L^a1 -> L^r
    # and L^(r/2) * L^a2 -> L^infinity.
    assert 1 / r == F(1, 3) + 1 / a1 - 1
    assert F(0) == 2 / r + 1 / a2 - 1

    # Stokes kernel time singularities and heat semigroup exponents.
    assert beta1 == 1 - F(3, 2) / r
    assert beta2 == F(1, 2) + 3 / r
    assert alpha1 == F(1, 4) - F(3, 2) / r
    assert alpha2 == F(3, 2) / r
    assert 0 < beta1 < 1
    assert 0 < beta2 < 1
    assert b > 0

    # Both contributions in the first step give the same L^r time exponent.
    assert alpha1 + F(1, 4) == b
    assert F(1, 2) - (1 - beta1) == b

    # Both contributions in the second step give the L-infinity exponent 1/2.
    assert alpha2 + b == F(1, 2)
    assert 2 * b - (1 - beta2) == F(1, 2)

    # Exact time-integral coefficients.
    assert c1 == F(2, 3) * r
    assert c2 == 2 * r / (r - 6)


def check_balanced_r9() -> None:
    a1, a2, beta1, beta2, alpha1, alpha2, b, c1, c2 = parameters(F(9))
    assert a1 == F(9, 7)
    assert a2 == F(9, 7)
    assert beta1 == F(5, 6)
    assert beta2 == F(5, 6)
    assert alpha1 == F(1, 12)
    assert alpha2 == F(1, 6)
    assert b == F(1, 3)
    assert c1 == 6
    assert c2 == 6


def check_paper_r12() -> None:
    a1, a2, beta1, beta2, alpha1, alpha2, b, c1, c2 = parameters(F(12))
    assert a1 == F(4, 3)
    assert a2 == F(6, 5)
    assert beta1 == F(7, 8)
    assert beta2 == F(3, 4)
    assert b == F(3, 8)
    assert c1 == 8
    assert c2 == 4


def check_balancing_optimum_on_rational_grid() -> None:
    r9 = F(9)
    _, _, b1_9, b2_9, _, _, _, c1_9, c2_9 = parameters(r9)
    worst_beta_9 = max(b1_9, b2_9)
    worst_coefficient_9 = max(c1_9, c2_9)

    for r in (F(7), F(8), F(12), F(24), F(100)):
        _, _, beta1, beta2, _, _, _, c1, c2 = parameters(r)
        assert max(beta1, beta2) >= worst_beta_9
        assert max(c1, c2) >= worst_coefficient_9


def check_endpoints() -> None:
    # Direct L^6 -> L^infinity uses L^3 * L^(3/2) -> L^infinity,
    # whose Stokes kernel time exponent is exactly one.
    direct_beta = 2 - F(3, 2) / F(3, 2)
    assert direct_beta == 1

    # The L^1 Stokes-kernel bound has exponent 1/2 and is time-integrable,
    # as needed to pass from the mild formula to bounded mild regularity.
    beta_l1 = 2 - F(3, 2)
    assert beta_l1 == F(1, 2)
    assert beta_l1 < 1

    # At r=6 the second step hits the nonintegrable endpoint.
    a2_at_6 = F(6, 4)
    beta2_at_6 = 2 - F(3, 2) / a2_at_6
    assert beta2_at_6 == 1

    # As r tends to infinity, beta1 tends to the nonintegrable endpoint one.
    assert 1 - F(3, 2) / F(10**9) < 1


def main() -> None:
    for r in (F(7), F(8), F(9), F(12), F(24), F(100)):
        check_young_and_scaling(r)
    check_balanced_r9()
    check_paper_r12()
    check_balancing_optimum_on_rational_grid()
    check_endpoints()
    print(
        "PASS: general r>6 Young pairs, heat/Stokes exponents, "
        "time integrability, balanced r=9, and paper r=12"
    )


if __name__ == "__main__":
    main()
