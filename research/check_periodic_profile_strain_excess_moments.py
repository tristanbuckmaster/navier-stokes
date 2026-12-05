#!/usr/bin/env python3
"""Exact-rational checks for the strain-excess moment hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(nu: F, enstrophy: F, vorticity: F,
                       delta: F, q: int) -> F:
    """Supporting-line lower bound for avg int (lambda-1/4)_+**q |Omega|**2."""
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0 or delta <= 0:
        raise ValueError("nu, A, B, and delta must be positive")
    if type(q) is not int or q < 1:
        raise ValueError("q must be an integer >= 1 for this exact test")
    return q * nu * enstrophy * delta ** (q - 1) - (
        q - 1
    ) * vorticity * delta ** q


def optimized_moment_lower_bound(nu: F, enstrophy: F,
                                 vorticity: F, q: int) -> F:
    """Optimized bound nu**q * A**q / B**(q-1), for integer q >= 1."""
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0:
        raise ValueError("nu, A, and B must be positive")
    if type(q) is not int or q < 1:
        raise ValueError("q must be an integer >= 1 for this exact test")
    return nu ** q * enstrophy ** q / vorticity ** (q - 1)


def main() -> None:
    # Regression values for q=2,3 at a fixed positive delta.
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 2) == F(3, 16)
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 3) == F(1, 16)

    # The supporting line is sharp at delta = nu*A/B for every tested q.
    for q in range(1, 13):
        nu, A, B = F(2, 3), F(5, 7), F(11, 13)
        delta_star = nu * A / B
        assert moment_lower_bound(nu, A, B, delta_star, q) == (
            optimized_moment_lower_bound(nu, A, B, q)
        )
        # Concavity of the scalar lower-bound function: samples either side
        # of its unique maximizer cannot improve the optimized value.
        assert moment_lower_bound(nu, A, B, delta_star / 2, q) <= optimized_moment_lower_bound(nu, A, B, q)
        assert moment_lower_bound(nu, A, B, delta_star * 2, q) <= optimized_moment_lower_bound(nu, A, B, q)

    # Homogeneity: scaling both averaged enstrophy quantities by c scales
    # every moment lower bound by c.
    base = optimized_moment_lower_bound(F(2), F(3), F(4), 4)
    scaled = optimized_moment_lower_bound(F(2), F(15), F(20), 4)
    assert scaled == 5 * base

    for args in (
        (F(0), F(1), F(1), F(1, 4), 2),
        (F(1), F(0), F(1), F(1, 4), 2),
        (F(1), F(1), F(0), F(1, 4), 2),
        (F(1), F(1), F(1), F(0), 2),
        (F(1), F(1), F(1), F(1, 4), 0),
    ):
        try:
            moment_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")

    for function, args in (
        (moment_lower_bound, (F(1), F(1), F(1), F(1, 4), True)),
        (optimized_moment_lower_bound, (F(1), F(1), F(1), True)),
    ):
        try:
            function(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("boolean moment order accepted as an integer")

    print("PASS: exact-rational strain-excess moment hierarchy (q=1..12)")


if __name__ == "__main__":
    main()
