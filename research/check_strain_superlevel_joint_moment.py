#!/usr/bin/env python3
"""Exact-rational sharp joint support/second-moment tail bound.

Given 0 <= c < kappa <= M, X in [0,M], E[X] >= kappa and
E[X^2] <= Q, this checks the optimal universal lower bound for
p = P(X > c):
  p >= max((kappa-c)/(M-c),
           (kappa-c)^2/(Q-kappa^2+(kappa-c)^2)).
The extremal two-point law puts mass 1-p at c and p at
c+(kappa-c)/p. This is an abstract moment result, not a PDE estimate.
"""
from fractions import Fraction as F


def joint_tail_lower_bound(c, kappa, cap, second_moment):
    if not (F(0) <= c < kappa <= cap):
        raise ValueError("require 0 <= c < kappa <= cap")
    if second_moment < kappa * kappa:
        raise ValueError("second moment is infeasible: Q < kappa^2")
    gap = kappa - c
    support_bound = gap / (cap - c)
    moment_bound = gap * gap / (second_moment - kappa * kappa + gap * gap)
    return max(support_bound, moment_bound), support_bound, moment_bound


def witness(c, kappa, p):
    gap = kappa - c
    high = c + gap / p
    mean = (1 - p) * c + p * high
    second = (1 - p) * c * c + p * high * high
    return high, mean, second


def check_cases():
    cases = [
        (F(1, 4), F(1), F(4), F(3)),
        (F(1, 2), F(2), F(5), F(5)),
        (F(1), F(3), F(7), F(10)),
        (F(0), F(2), F(6), F(8)),
        (F(2, 3), F(5, 3), F(3), F(25, 9)),
        (F(3, 4), F(5, 4), F(9, 4), F(25, 16)),
        (F(1), F(2), F(2), F(4)),
    ]
    for c, kappa, cap, Q in cases:
        p, p_cap, p_moment = joint_tail_lower_bound(c, kappa, cap, Q)
        assert p >= p_cap and p >= p_moment
        high, mean, second = witness(c, kappa, p)
        assert c < high <= cap
        assert mean == kappa
        assert second <= Q
        old_cs = (kappa - c) ** 2 / Q
        assert p >= old_cs
        if c > 0:
            assert p_moment > old_cs

    c, kappa, cap, Q = F(1, 2), F(2), F(5), F(5)
    p, p_cap, p_moment = joint_tail_lower_bound(c, kappa, cap, Q)
    assert p == p_moment
    _, mean, second = witness(c, kappa, p)
    assert mean == kappa and second == Q

    c, kappa, cap, Q = F(0), F(2), F(6), F(8)
    _, _, p_moment = joint_tail_lower_bound(c, kappa, cap, Q)
    assert p_moment == kappa * kappa / Q

    c, kappa, cap, Q = F(1), F(3), F(4), F(100)
    p, p_cap, p_moment = joint_tail_lower_bound(c, kappa, cap, Q)
    assert p == p_cap


if __name__ == "__main__":
    check_cases()
    print("PASS: exact-rational joint support/second-moment tail bound")
    print("PASS: extremal two-point witnesses satisfy all constraints")
    print("PASS: strictly improves the standalone Cauchy bound for c>0")
    print("SCOPE: abstract moment inequality only; no Navier-Stokes Q estimate")
