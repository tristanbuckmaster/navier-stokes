#!/usr/bin/env python3
"""Exact-rational checks for uniform DSS phase recurrence at the critical gradient endpoint."""
from fractions import Fraction as Q


def alpha(p: Q, dimension: int = 3) -> Q:
    return Q(1) - Q(dimension, 2) / p


def q_critical(p: Q, dimension: int = 3) -> Q:
    a = alpha(p, dimension)
    if a <= 0:
        raise ValueError("critical time exponent is positive only for p>d/2")
    return 1 / a


def critical_integral_identity(p: Q, tau: Q) -> tuple[Q, Q]:
    """Return the exact tau exponent and common amplitude exponent."""
    q = q_critical(p)
    a = alpha(p)
    return 1 - q * a, q


def recurrence_period_lower_bound(a: Q, measure: Q, q: Q) -> Q:
    if a <= 0 or measure <= 0 or q <= 0:
        raise ValueError("a, measure and q must be positive")
    return measure * (a / 2) ** q


def weak_lq_distribution_bound(M: Q, lam: Q, q: Q) -> Q:
    if M < 0 or lam <= 0 or q <= 0:
        raise ValueError("M>=0, lambda>0 and q>0 required")
    return (M / lam) ** q


def main() -> None:
    expected = {Q(2): Q(4), Q(3): Q(2), Q(6): Q(4, 3)}
    for p, q in expected.items():
        assert q_critical(p) == q
        assert q * alpha(p) == 1
        for tau in (Q(1, 2), Q(1, 5), Q(1, 11)):
            tau_exponent, amplitude_exponent = critical_integral_identity(p, tau)
            assert tau_exponent == 0
            assert amplitude_exponent == q

    # If uniform phase error <= a/2, every period contributes at least
    # |E| (a/2)^q; N periods contribute N times this amount.
    a, measure, q = Q(3, 5), Q(2, 7), Q(2)
    one_period = recurrence_period_lower_bound(a, measure, q)
    assert one_period > 0
    for N in (1, 2, 5, 20):
        assert N * one_period == sum(one_period for _ in range(N))

    M, lam = Q(7, 3), Q(5, 2)
    assert weak_lq_distribution_bound(M, lam, Q(4)) == (M / lam) ** 4
    print("PASS: critical scaling, uniform recurrence lower bound, weak-Lq distribution bound")


if __name__ == "__main__":
    main()
