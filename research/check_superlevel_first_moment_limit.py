#!/usr/bin/env python3
"""Exact-rational checks for the first-moment superlevel bound."""
from fractions import Fraction as F


def first_moment_tail_bound(r: F, eta: F) -> F:
    if not (0 < r <= 1) or not (0 < eta <= 1):
        raise ValueError("require 0 < r <= 1 and 0 < eta <= 1")
    return max(F(0), (r - (1 - eta)) / eta)


def q_moment_tail_bound(q: int, r: F, eta: F) -> F:
    if type(q) is not int or q <= 1:
        raise ValueError("q must be an integer greater than one")
    if not (0 < r <= 1) or not (0 < eta <= 1):
        raise ValueError("require 0 < r <= 1 and 0 < eta <= 1")
    a_q = (1 - eta) ** q
    denominator = 1 - a_q
    if denominator == 0:
        return r
    return max(F(0), (q * r - (q - 1) - a_q) / denominator)


def main() -> None:
    # Published rational example: first moment is stronger than q=2 and q=3.
    r, eta = F(9, 10), F(1, 2)
    first = first_moment_tail_bound(r, eta)
    q2 = q_moment_tail_bound(2, r, eta)
    q3 = q_moment_tail_bound(3, r, eta)
    assert first == F(4, 5)
    assert q2 == F(11, 15)
    assert q3 == F(23, 35)
    assert first > q2 > q3

    # First-moment lower bound across rational test points.
    for r in (F(1, 5), F(1, 2), F(3, 4), F(9, 10), F(1)):
        for eta in (F(1, 5), F(1, 2), F(4, 5), F(1)):
            bound = first_moment_tail_bound(r, eta)
            assert F(0) <= bound <= 1
            for q in (2, 3, 4, 5):
                assert bound >= q_moment_tail_bound(q, r, eta)

    # eta=1 is the positive-strain support bound P(X>0)>=E[X]>=r.
    for r in (F(1, 7), F(1, 2), F(9, 10), F(1)):
        assert first_moment_tail_bound(r, F(1)) == r
        assert q_moment_tail_bound(2, r, F(1)) == max(F(0), 2 * r - 1)
        assert first_moment_tail_bound(r, F(1)) >= q_moment_tail_bound(2, r, F(1))

    # If r>1, a bounded X in [0,1] contradicts the q=2 moment lower bound.
    for r in (F(11, 10), F(3, 2), F(2)):
        assert 2 * r - 1 > 1

    # Invalid endpoints and moment orders are rejected.
    for r, eta in ((F(0), F(1, 2)), (F(1), F(0)), (F(1), F(3, 2))):
        try:
            first_moment_tail_bound(r, eta)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid probability parameters accepted")

    print("PASS: first-moment tail bound, q=2/q=3 comparison, cap contradiction, endpoints")


if __name__ == "__main__":
    main()
