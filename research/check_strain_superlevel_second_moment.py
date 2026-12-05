#!/usr/bin/env python3
"""Exact-rational checks for first/second-moment strain superlevel bounds."""
from fractions import Fraction as F


def support_bound(kappa: F, c: F, cap: F) -> F:
    if not (F(0) <= c < kappa <= cap):
        raise ValueError("require 0 <= c < kappa <= cap")
    return (kappa - c) / (cap - c)


def second_moment_bound(kappa: F, c: F, second_moment: F) -> F:
    if not (F(0) <= c < kappa):
        raise ValueError("require 0 <= c < kappa")
    if second_moment < kappa * kappa:
        raise ValueError("second moment contradicts E[X] >= kappa")
    return (kappa - c) ** 2 / second_moment


def shifted_moment_polynomial(kappa: F, c: F, q: F, p: F) -> F:
    """Necessary polynomial inequality for p=P(X>c), X>=0."""
    if not (F(0) <= c < kappa) or q < kappa * kappa:
        raise ValueError("incompatible moment hypotheses")
    delta = kappa - c
    return c*c*p*p + (2*c*delta - q)*p + delta*delta


def combined_bound(kappa: F, c: F, cap: F, second_moment: F) -> F:
    return max(support_bound(kappa, c, cap),
               second_moment_bound(kappa, c, second_moment))


def main() -> None:
    k, c, m, q = F(3, 4), F(1, 4), F(4), F(1)
    b1 = support_bound(k, c, m)
    b2 = second_moment_bound(k, c, q)
    assert b1 == F(2, 15)
    assert b2 == F(1, 4)
    assert combined_bound(k, c, m, q) == F(1, 4)

    # The shifted-tail argument uses X=c+Y on {X>c}, Y>0:
    # Q >= c^2 p + 2c E[Y] + E[Y^2]
    #   >= c^2 p + 2c(kappa-c) + (kappa-c)^2/p.
    # Equivalently P(p) <= 0 for the exact quadratic below.
    p_quarter, p_half = F(1, 4), F(1, 2)
    assert shifted_moment_polynomial(k, c, q, p_quarter) > 0
    assert shifted_moment_polynomial(k, c, q, p_half) < 0
    # Hence the lower root is strictly above 1/4 and below 1/2.
    # This is strictly stronger than the unshifted CS bound 1/4.
    assert shifted_moment_polynomial(k, c, q, F(1, 3)) > 0
    assert shifted_moment_polynomial(k, c, q, F(3, 8)) < 0

    # At c=0 the shifted inequality reduces exactly to delta^2/Q.
    assert shifted_moment_polynomial(k, F(0), q, F(9, 16)) == 0

    # With a smaller cap, the support estimate remains stronger.
    m2, q2 = F(5, 4), F(3, 5)
    assert support_bound(k, c, m2) == F(1, 2)
    assert second_moment_bound(k, c, q2) == F(5, 12)
    assert combined_bound(k, c, m2, q2) == F(1, 2)

    # Jensen compatibility and threshold hypotheses are enforced.
    for fn, args in (
        (second_moment_bound, (k, c, F(1, 2))),
        (second_moment_bound, (k, k, F(1))),
        (support_bound, (k, F(-1, 4), m)),
        (support_bound, (k, c, F(1, 2))),
        (shifted_moment_polynomial, (k, c, F(1, 2), F(1, 4))),
    ):
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("incompatible hypotheses were accepted")

    print("PASS: first-moment support and unshifted second-moment bounds")
    print("PASS: shifted second-moment quadratic gives a strictly stronger lower root")
    print("PASS: c=0 reduction, Jensen compatibility, and invalid hypotheses")


if __name__ == "__main__":
    main()
