#!/usr/bin/env python3
"""Exact-rational regression for the normalized superlevel probability bound.

This is a measure-theoretic implication only, not a Navier--Stokes profile
verification.
"""
from fractions import Fraction as F


def mass_lower_bound(moment_lower: F, alpha: F) -> F:
    """If 0<=X<=1 and E[X^q]>=moment_lower, bound P(X>threshold)."""
    if not F(0) <= alpha < F(1):
        raise ValueError("alpha must lie in [0, 1)")
    if not isinstance(moment_lower, F):
        moment_lower = F(moment_lower)
    return max(F(0), (moment_lower - alpha) / (1 - alpha))


def profile_moment_lower_bound(r: F, q: int) -> F:
    if type(q) is not int or q < 1:
        raise ValueError("q must be an integer >= 1")
    if not F(0) <= r <= F(1):
        raise ValueError("r must lie in [0, 1]")
    return q * r - (q - 1)


def main() -> None:
    r, eta = F(9, 10), F(1, 2)
    alpha2 = (1 - eta) ** 2
    alpha3 = (1 - eta) ** 3
    l2 = profile_moment_lower_bound(r, 2)
    l3 = profile_moment_lower_bound(r, 3)
    assert l2 == F(4, 5)
    assert l3 == F(7, 10)
    assert mass_lower_bound(l2, alpha2) == F(11, 15)
    assert mass_lower_bound(l3, alpha3) == F(23, 35)
    assert F(11, 15) > F(23, 35)
    # The q=2 bound dominates all higher integer orders in representative
    # exact-rational parameter cases (the all-real-q proof is in the audit).
    for rr in (F(1, 5), F(1, 2), F(9, 10), F(1)):
        for ee in (F(1, 4), F(1, 2), F(3, 4)):
            q2 = mass_lower_bound(profile_moment_lower_bound(rr, 2), (1-ee)**2)
            for q in range(3, 33):
                qn = mass_lower_bound(profile_moment_lower_bound(rr, q), (1-ee)**q)
                assert q2 >= qn, (rr, ee, q, q2, qn)
    # Vacuous moment lower bounds clip at zero.
    assert mass_lower_bound(F(1, 10), F(1, 4)) == 0
    # Reject the degenerate alpha=1 endpoint: eta=0 is excluded.
    try:
        mass_lower_bound(F(1), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=1 must be handled as a separate endpoint")


if __name__ == "__main__":
    main()
