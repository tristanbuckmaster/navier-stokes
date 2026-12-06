#!/usr/bin/env python3
"""Exact-rational checks for the NS-07-S21 asymptotic BKM coefficient.

Checks algebraic identities and constant ratios only. It does not verify the
DSS profile, same-trajectory H1 tracking, the PDE rescaling, or blow-up.
Checks use explicit exceptions rather than assert, so they remain active under
python -O and python -OO.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def objective(beta: F, r: F) -> F:
    return (1 - beta + beta * r**3) * (1 - r) ** 3 / r**3


def old_radius(beta: F) -> F:
    return max(F(1), 12 * beta)


def old_objective(beta: F) -> F:
    return F(3, 4) / old_radius(beta) ** 3


def optimized_high_beta_closed_form(r_star: F) -> tuple[F, F, F]:
    beta = 1 / (1 - r_star**4)
    direct = objective(beta, r_star)
    geometric = (1 - r_star) ** 3 / (
        1 + r_star + r_star**2 + r_star**3
    )
    beta_form = beta * (1 - r_star) ** 4
    return direct, geometric, beta_form


def main() -> None:
    checks = 0

    # The low-beta branch is maximized at R=1, r=1/2.
    for beta in [F(1, 100), F(1, 12), F(1, 5), F(1, 2), F(1), F(16, 15)]:
        require(beta <= F(16, 15), "low-beta test point outside branch")
        f = objective(beta, F(1, 2))
        require(f == 1 - F(7, 8) * beta, "low-beta closed form mismatch")
        require(f > 0, "low-beta optimized value must be positive")
        checks += 2

    # On the high-beta branch, beta=1/(1-r_*^4). The three closed forms agree.
    rational_optima = [
        F(1, 2), F(3, 5), F(2, 3), F(3, 4),
        F(4, 5), F(9, 10), F(19, 20), F(99, 100),
    ]
    gains = []
    for r_star in rational_optima:
        beta = 1 / (1 - r_star**4)
        require(beta >= F(16, 15), "high-beta test point outside branch")
        direct, geometric, beta_form = optimized_high_beta_closed_form(r_star)
        require(direct == geometric, "geometric closed form mismatch")
        require(direct == beta_form, "beta*(1-r)^4 closed form mismatch")
        require(direct > 0, "optimized objective must be positive")
        gain = direct / old_objective(beta)
        require(gain > 9, "high-beta S20 gain should exceed nine")
        sharp_over_old_squared = 4 * gain
        require(sharp_over_old_squared > 36,
                "sharp-tracking squared gain should exceed 36")
        gains.append(gain)
        checks += 6

    # Strong H1 convergence gives any loss theta>0 eventually. Relative to
    # the S20 half-loss coefficient, the squared constant ratio is
    # 4*(1-theta)^2 and tends monotonically to 4 as theta decreases to zero.
    losses = [F(1, 2), F(1, 3), F(1, 4), F(1, 10), F(1, 100), F(1, 1000)]
    ratios = []
    for theta in losses:
        require(0 < theta < 1, "tracking loss must lie in (0,1)")
        ratio = 4 * (1 - theta) ** 2
        require(ratio == (1 - theta) ** 2 / F(1, 4),
                "ratio to S20 half-loss coefficient mismatch")
        require(ratio < 4, "finite tracking loss must remain below limit")
        if theta < F(1, 2):
            require(ratio > 1, "improved coefficient should beat S20")
        ratios.append(ratio)
        checks += 4
    for left, right in zip(ratios, ratios[1:]):
        require(right > left, "ratio must increase as loss decreases")
        checks += 1

    # The high-beta comparison tends to 36 in squared constants (factor 6
    # in the coefficient), from above. This is asymptotic, not uniform in beta.
    high_beta_ratios = []
    for n in [4, 8, 16, 32, 64, 128]:
        r_star = F(n - 1, n)
        beta = 1 / (1 - r_star**4)
        f = objective(beta, r_star)
        ratio = 4 * f / old_objective(beta)
        require(ratio > 36, "high-beta ratio must exceed its limit")
        high_beta_ratios.append(ratio)
        checks += 1
    for left, right in zip(high_beta_ratios, high_beta_ratios[1:]):
        require(right < left, "high-beta ratio must decrease to 36")
        checks += 1

    print(f"PASS: {checks} explicit exact-rational checks")
    print("Scope: optimizer algebra and asymptotic tracking-loss constants only.")


if __name__ == "__main__":
    main()
