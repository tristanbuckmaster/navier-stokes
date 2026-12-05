#!/usr/bin/env python3
"""Exact-rational and numerical checks for the continuous-order profile optimizer."""
from fractions import Fraction as F
from itertools import product
import math


def moment_lower_bound(a: F, b: F, p: int, delta: F) -> F:
    """p(p-1) times the integrated threshold lower bound."""
    if a <= 0 or b <= 0 or p < 2 or delta <= 0:
        raise ValueError("require a,b,delta>0 and integer p>=2")
    return p * a * delta ** (p - 1) - (p - 1) * b * delta**p


def coefficient_squared(p: int) -> F:
    """Exact C_p^2 for integer p, where C_p=4/(p+2)*(2p/(3(p+2)))^(p/2)."""
    if p < 2:
        raise ValueError("p must be >=2")
    return F(16, (p + 2) ** 2) * F(2 * p, 3 * (p + 2)) ** p


def coefficient(p: float) -> float:
    if not math.isfinite(p) or not 2.0 <= p <= 4.0:
        raise ValueError("p must be finite in [2,4]")
    return 4.0 / (p + 2.0) * (2.0 * p / (3.0 * (p + 2.0))) ** (p / 2.0)


def optimal_order(rho: float) -> float:
    if not math.isfinite(rho) or rho <= 0:
        raise ValueError("rho must be finite and positive")
    if rho <= 1.0 / math.sqrt(3.0):
        return 2.0
    if rho >= 2.0 / 3.0:
        return 4.0
    return 6.0 * rho * rho / (2.0 - 3.0 * rho * rho)


def log_ratio(p: float, rho: float) -> float:
    return p * math.log(rho) - math.log(coefficient(p))


def max_ratio(beta: float, rho: float) -> float:
    if not (math.isfinite(beta) and 0.0 < beta <= 1.0):
        raise ValueError("beta must be in (0,1]")
    if not (math.isfinite(rho) and rho > 0.0):
        raise ValueError("rho must be positive")
    if rho <= 1.0 / math.sqrt(3.0):
        return 3.0 * beta * rho * rho
    if rho <= 2.0 / 3.0:
        return beta / (2.0 - 3.0 * rho * rho)
    return (243.0 / 32.0) * beta * rho**4


def rho_limit(beta: float) -> float:
    if not (math.isfinite(beta) and 0.0 < beta <= 1.0):
        raise ValueError("beta must be in (0,1]")
    if beta <= 2.0 / 3.0:
        return (32.0 / (243.0 * beta)) ** 0.25
    return math.sqrt((2.0 - beta) / 3.0)


def main() -> None:
    # Exact pointwise strain/skew split checks. s=|S|_F^2, k=|K|_F^2.
    grid = [F(i, 7) for i in range(29)]
    pointwise_pairs = 0
    for s, k in product(grid, repeat=2):
        assert F(4, 3) * s * k <= F(1, 3) * (s + k) ** 2
        # Square both nonnegative sides for p=3.
        assert F(32, 27) * s**3 * k**2 <= F(128, 3125) * (s + k) ** 5
        assert F(8, 9) * s**2 * k <= F(32, 243) * (s + k) ** 3
        pointwise_pairs += 1

    # Exact lower-moment maximization at delta=a/b for p=2,3,4.
    for p in (2, 3, 4):
        for a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                     (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
            delta = a / b
            optimum = moment_lower_bound(a, b, p, delta)
            assert optimum == a**p / b ** (p - 1)
            for factor in (F(1, 4), F(1, 2), F(3, 4),
                           F(5, 4), F(2), F(4)):
                assert moment_lower_bound(a, b, p, delta * factor) <= optimum

        theta = F(3 * p, 2 * (p + 2))
        x_power = F(4 - p, 2)
        y_power = F(3 * p, 2)
        assert F(1, p + 2) == (1 - theta) / 2 + theta / 6
        assert x_power == (p + 2) * (1 - theta)
        assert y_power == (p + 2) * theta
    # Exact endpoint constants.
    assert coefficient_squared(2) == F(1, 9)
    assert coefficient_squared(3) == F(128, 3125)
    assert coefficient_squared(4) == F(1024, 59049)
    assert coefficient(2.0) == 1.0 / 3.0
    assert abs(coefficient(4.0) - 32.0 / 243.0) < 1e-15

    # Compare the analytic optimizer against a dense p-grid.
    for i in range(1, 601):
        rho = 0.05 + i * 0.002
        p_star = optimal_order(rho)
        assert 2.0 <= p_star <= 4.0
        best = log_ratio(p_star, rho)
        dense = max(log_ratio(2.0 + j * 2.0 / 2000.0, rho)
                    for j in range(2001))
        assert best + 2e-11 >= dense

    # Verify the closed-form maximum ratio against beta*rho^p/C_p.
    for beta in (0.05, 1.0 / 3.0, 2.0 / 3.0, 0.8, 1.0):
        for i in range(1, 501):
            rho = 0.02 + i * 0.003
            p_star = optimal_order(rho)
            direct = beta * math.exp(log_ratio(p_star, rho))
            formula = max_ratio(beta, rho)
            assert abs(direct - formula) <= 2e-10 * max(1.0, formula)

    # The explicit rho threshold is exactly the Q_max=1 boundary.
    for beta in (0.01, 0.1, 1.0 / 3.0, 0.5, 2.0 / 3.0,
                 0.8, 0.9, 1.0):
        limit = rho_limit(beta)
        assert abs(max_ratio(beta, limit) - 1.0) < 2e-12
        assert max_ratio(beta, limit * 0.999) < 1.0
        assert max_ratio(beta, limit * 1.001) > 1.0

    # Boundary continuity at rho=1/sqrt(3), rho=2/3 and beta=2/3.
    for beta in (0.1, 2.0 / 3.0, 1.0):
        left = max_ratio(beta, 1.0 / math.sqrt(3.0) * (1.0 - 1e-9))
        right = max_ratio(beta, 1.0 / math.sqrt(3.0) * (1.0 + 1e-9))
        assert abs(left - right) < 2e-8
        left = max_ratio(beta, 2.0 / 3.0 * (1.0 - 1e-9))
        right = max_ratio(beta, 2.0 / 3.0 * (1.0 + 1e-9))
        assert abs(left - right) < 2e-8

    assert abs(rho_limit(2.0 / 3.0) - 2.0 / 3.0) < 1e-14
    print("PASS: exact split/moment/interpolation checks; "
          f"{pointwise_pairs} rational pointwise pairs; "
          "continuous optimizer, max-ratio formula and threshold grid")


if __name__ == "__main__":
    main()
