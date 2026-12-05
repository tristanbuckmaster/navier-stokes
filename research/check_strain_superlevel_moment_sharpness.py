#!/usr/bin/env python3
"""Exact-rational comparison of first- and higher-moment strain-tail bounds.

This is algebraic only. It does not construct or certify a Navier-Stokes profile.
"""
from fractions import Fraction as F


def _validate(r: F, eta: F) -> None:
    if not isinstance(r, F) or not isinstance(eta, F):
        raise ValueError("r and eta must be exact Fraction values")
    if not F(0) <= r <= F(1):
        raise ValueError("r must lie in [0, 1]")
    if not F(0) < eta <= F(1):
        raise ValueError("eta must lie in (0, 1]")


def first_moment_tail_bound(r: F, eta: F) -> F:
    """Sharp lower bound for P(Y > 1-eta), given 0<=Y<=1 and E[Y]>=r."""
    _validate(r, eta)
    b = 1 - eta
    return max(F(0), (r - b) / eta)


def jensen_moment_tail_bound(r: F, eta: F, q: int) -> F:
    """Tail bound from E[Y**q] >= r**q and Y in [0,1]."""
    _validate(r, eta)
    if type(q) is not int or q < 1:
        raise ValueError("q must be an integer >= 1")
    b = 1 - eta
    return max(F(0), (r**q - b**q) / (1 - b**q))


def integrated_moment_tail_bound(r: F, eta: F, q: int) -> F:
    """Tail bound from the weaker integrated estimate E[Y**q]>=q*r-(q-1)."""
    _validate(r, eta)
    if type(q) is not int or q < 2:
        raise ValueError("q must be an integer >= 2")
    b = 1 - eta
    moment_lower = q * r - (q - 1)
    return max(F(0), (moment_lower - b**q) / (1 - b**q))


def check_two_point_extremizer(r: F, eta: F) -> None:
    _validate(r, eta)
    b = 1 - eta
    p = first_moment_tail_bound(r, eta)
    if r <= b:
        mean = r
        tail_mass = F(0)
    else:
        mean = p + (1 - p) * b
        tail_mass = p
    assert mean >= r
    assert tail_mass == p


def main() -> None:
    r, eta = F(9, 10), F(1, 2)
    assert first_moment_tail_bound(r, eta) == F(4, 5)
    assert jensen_moment_tail_bound(r, eta, 2) == F(56, 75)
    assert integrated_moment_tail_bound(r, eta, 2) == F(11, 15)
    assert jensen_moment_tail_bound(r, eta, 3) == F(604, 875)
    assert integrated_moment_tail_bound(r, eta, 3) == F(23, 35)

    for rn in range(0, 21):
        rr = F(rn, 20)
        for en in range(1, 21):
            ee = F(en, 20)
            check_two_point_extremizer(rr, ee)
            first = first_moment_tail_bound(rr, ee)
            for q in range(2, 13):
                jensen = jensen_moment_tail_bound(rr, ee, q)
                integrated = integrated_moment_tail_bound(rr, ee, q)
                assert integrated <= jensen <= first

    assert first_moment_tail_bound(F(1), F(1, 3)) == 1
    assert first_moment_tail_bound(F(1, 4), F(1, 2)) == 0
    assert jensen_moment_tail_bound(F(1), F(1, 3), 7) == 1

    for bad in (
        (F(-1, 3), F(1, 2)),
        (F(4, 3), F(1, 2)),
        (F(1, 2), F(0)),
        (F(1, 2), F(3, 2)),
    ):
        try:
            first_moment_tail_bound(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")

    print("PASS: exact-rational first-moment tail bound is sharp and dominates q-moment bounds")


if __name__ == "__main__":
    main()
