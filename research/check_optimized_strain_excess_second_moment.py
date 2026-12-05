#!/usr/bin/env python3
"""Exact-rational regression tests for the optimized strain-excess bound."""
from fractions import Fraction as F


def integrated_bound(nu: F, a: F, b: F, delta: F) -> F:
    if min(nu, a, b, delta) <= 0:
        raise ValueError("nu, A, B, delta must be positive")
    return 2 * nu * a * delta - b * delta * delta


def optimized_bound(nu: F, a: F, b: F, cap: F) -> F:
    """Best lower bound using thresholds c in [1/4, 1/4+cap]."""
    if min(nu, a, b, cap) <= 0:
        raise ValueError("nu, A, B, cap must be positive")
    delta = min(nu * a / b, cap)
    return integrated_bound(nu, a, b, delta)


def main() -> None:
    # If the cap reaches the optimizer, the maximum is (nu*A)^2/B.
    nu, a, b = F(2), F(3), F(4)
    optimum = nu * a / b
    assert optimum == F(3, 2)
    assert optimized_bound(nu, a, b, F(2)) == (nu * a) ** 2 / b
    assert optimized_bound(nu, a, b, optimum) == F(9)

    # If the cap is below the optimizer, the cap itself is optimal.
    cap = F(1, 2)
    assert optimized_bound(nu, a, b, cap) == integrated_bound(nu, a, b, cap)
    assert optimized_bound(nu, a, b, cap) == F(5)

    # The objective is increasing up to nu*A/B and decreasing afterwards.
    eps = F(1, 10)
    assert integrated_bound(nu, a, b, optimum - eps) < F(9)
    assert integrated_bound(nu, a, b, optimum + eps) < F(9)

    for args in (
        (F(0), F(1), F(1), F(1)),
        (F(1), F(0), F(1), F(1)),
        (F(1), F(1), F(0), F(1)),
        (F(1), F(1), F(1), F(0)),
    ):
        try:
            optimized_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact optimized strain-excess second-moment bound")


if __name__ == "__main__":
    main()
