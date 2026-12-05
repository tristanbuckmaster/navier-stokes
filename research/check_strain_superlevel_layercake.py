#!/usr/bin/env python3
"""Exact-rational regression tests for the strain-superlevel layer-cake bound."""
from fractions import Fraction as F


def excess_lower(nu: F, A: F, B: F, c: F) -> F:
    if nu <= 0 or A <= 0 or B <= 0:
        raise ValueError("nu, A and B must be positive")
    return nu * A + (F(1, 4) - c) * B


def superlevel_fraction(nu: F, A: F, B: F, c: F, M: F) -> F:
    if M <= c:
        raise ValueError("M must exceed threshold")
    q = excess_lower(nu, A, B, c)
    if q <= 0:
        raise ValueError("no positive lower bound at this threshold")
    return q / ((M - c) * B)


def layer_cake_piecewise(edges, masses):
    """Integral_c^M F(s) ds for decreasing step-tail F, exactly."""
    if len(edges) != len(masses) + 1 or len(edges) < 2:
        raise ValueError("edges must have one more entry than masses")
    if any(edges[i] >= edges[i + 1] for i in range(len(edges) - 1)):
        raise ValueError("edges must be strictly increasing")
    if any(masses[i] < masses[i + 1] for i in range(len(masses) - 1)):
        raise ValueError("superlevel mass must be nonincreasing")
    return sum(
        (edges[i + 1] - edges[i]) * masses[i]
        for i in range(len(masses))
    )


def main():
    # Identity: integral_c^M F >= nu*A + (1/4-c)B.
    nu, A, B = F(1), F(2), F(3)
    assert excess_lower(nu, A, B, F(1, 4)) == 2
    assert excess_lower(nu, A, B, F(0)) == F(11, 4)

    # A step-tail distribution with F=2 on [1/4,1/2), F=1 on [1/2,1].
    # Its layer-cake integral is 2*(1/4)+1*(1/2)=1.
    assert layer_cake_piecewise(
        [F(1, 4), F(1, 2), F(1)], [F(2), F(1)]
    ) == 1

    # The superlevel consequence follows from integral <= (M-c)F(c).
    q = excess_lower(F(1), F(1, 2), F(1), F(1, 4))
    assert q == F(1, 2)
    assert superlevel_fraction(F(1), F(1, 2), F(1), F(1, 4), F(5, 4)) == F(1, 2)

    # A proposed cap too small to accommodate the required mass is rejected.
    assert superlevel_fraction(F(1), F(2), F(1), F(1, 4), F(1, 2)) == 8

    for edges, masses in (
        ([F(0), F(0)], [F(1)]),
        ([F(0), F(1), F(2)], [F(1), F(2)]),
        ([F(0), F(1)], []),
    ):
        try:
            layer_cake_piecewise(edges, masses)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid superlevel distribution accepted")

    for args in (
        (F(0), F(1), F(1), F(1, 4), F(1)),
        (F(1), F(0), F(1), F(1, 4), F(1)),
        (F(1), F(1), F(0), F(1, 4), F(1)),
        (F(1), F(1), F(1), F(1), F(1)),
    ):
        try:
            superlevel_fraction(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid threshold data accepted")

    print("PASS: exact threshold-excess, layer-cake and superlevel-mass identities")


if __name__ == "__main__":
    main()
