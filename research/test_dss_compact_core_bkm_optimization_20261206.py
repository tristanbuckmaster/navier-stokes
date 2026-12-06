#!/usr/bin/env python3
"""Exact-rational regression for the optimized compact-core BKM constant.

This checks algebraic identities and optimizer formulas only. It does not
verify the Navier-Stokes profile, decay hypotheses, H1 tracking, or blow-up.
"""
from fractions import Fraction as F


def tail_integral(radius: F) -> F:
    return (
        1 / (1 + radius)
        - 1 / (1 + radius) ** 2
        + 1 / (3 * (1 + radius) ** 3)
    )


def tail_closed(radius: F) -> F:
    return (1 - (radius / (1 + radius)) ** 3) / 3


def objective(beta: F, r: F) -> F:
    return (1 - beta + beta * r**3) * (1 - r) ** 3 / r**3


def derivative_sign_numerator(beta: F, r: F) -> F:
    return beta - 1 - beta * r**4


def old_radius(beta: F) -> F:
    return max(F(1), 12 * beta)


def old_objective(beta: F) -> F:
    radius = old_radius(beta)
    return F(3, 4) / radius**3


def main() -> None:
    checks = 0

    # Exact radial integral identity and strict I(R) < 1/R.
    for radius in [F(1), F(3, 2), F(2), F(5), F(20), F(100)]:
        exact = tail_integral(radius)
        assert exact == tail_closed(radius)
        assert 0 < exact < 1 / radius
        checks += 2

    # Low-beta branch: R=1 is the maximizer because the derivative is
    # nonpositive for every r >= 1/2.
    low_betas = [F(1, 100), F(1, 12), F(1, 5), F(1, 2), F(1), F(16, 15)]
    r_samples = [F(1, 2), F(3, 5), F(2, 3), F(3, 4), F(9, 10), F(19, 20)]
    for beta in low_betas:
        assert beta <= F(16, 15)
        assert objective(beta, F(1, 2)) == 1 - F(7, 8) * beta
        for r in r_samples:
            assert derivative_sign_numerator(beta, r) <= 0
            assert objective(beta, F(1, 2)) >= objective(beta, r)
            checks += 2
        checks += 2

    # High-beta branch: choose rational r_* and define beta exactly by
    # beta = 1/(1-r_*^4), making the critical-point identity exact.
    rational_optima = [
        F(1, 2), F(3, 5), F(2, 3), F(3, 4),
        F(4, 5), F(9, 10), F(19, 20),
    ]
    for r_star in rational_optima:
        beta = 1 / (1 - r_star**4)
        assert beta >= F(16, 15)
        assert derivative_sign_numerator(beta, r_star) == 0
        a = 1 - beta + beta * r_star**3
        assert a > 0
        f_direct = objective(beta, r_star)
        f_closed = (1 - r_star)**3 / (
            1 + r_star + r_star**2 + r_star**3
        )
        assert f_direct == f_closed
        below = (r_star + F(1, 2)) / 2
        above = (r_star + 1) / 2
        if below < r_star:
            assert derivative_sign_numerator(beta, below) > 0
        if above > r_star:
            assert derivative_sign_numerator(beta, above) < 0
        # The squared improvement over the old fixed-radius bound is
        # 2304 / (1+r+r^2+r^3)^4 and is strictly greater than 9.
        gain = f_closed / old_objective(beta)
        gain_formula = F(2304) / (
            1 + r_star + r_star**2 + r_star**3
        )**4
        assert gain == gain_formula
        assert gain > 9
        checks += 8

    # The exact objective at the old radius strictly beats the old
    # conservative 3/4-core objective for all tested beta.
    betas = [
        F(1, 100), F(1, 12), F(1, 8), F(1, 2),
        F(1), F(16, 15), F(2), F(5), F(10), F(100),
    ]
    for beta in betas:
        radius = old_radius(beta)
        r_old = radius / (1 + radius)
        exact_at_old_radius = objective(beta, r_old)
        assert exact_at_old_radius > old_objective(beta)
        checks += 1

    print(f"PASS: {checks} exact-rational optimization checks")
    print("Scope: radial-tail and BKM-coefficient algebra only.")


if __name__ == "__main__":
    main()
