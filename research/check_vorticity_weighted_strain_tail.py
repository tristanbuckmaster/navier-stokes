#!/usr/bin/env python3
"""Exact-rational checks for the vorticity-weighted high-strain tail bound."""
from fractions import Fraction as F


def tail_fraction_lower_bound(mean_lower: F, upper: F, threshold: F) -> F:
    """Lower bound P[X > threshold] for 0 <= X <= upper and E[X] >= mean_lower."""
    if mean_lower <= 0 or upper <= 0:
        raise ValueError("mean lower bound and upper bound must be positive")
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")
    if mean_lower > upper:
        raise ValueError("inconsistent: mean lower bound exceeds upper bound")
    if threshold >= mean_lower:
        return F(0)
    if threshold >= upper:
        raise ValueError("threshold must be below upper bound")
    return (mean_lower - threshold) / (upper - threshold)


def main() -> None:
    # Example: a=nu*A/B=1/2, delta=M-1/4=1.
    assert tail_fraction_lower_bound(F(1, 2), F(1), F(0)) == F(1, 2)
    assert tail_fraction_lower_bound(F(1, 2), F(1), F(1, 4)) == F(1, 3)
    assert tail_fraction_lower_bound(F(1, 2), F(1), F(1, 2)) == 0
    assert tail_fraction_lower_bound(F(1, 2), F(1), F(3, 4)) == 0

    # The lower bound decreases with threshold on [0,a).
    values = [
        tail_fraction_lower_bound(F(3, 5), F(1), t)
        for t in (F(0), F(1, 10), F(1, 5), F(2, 5))
    ]
    assert all(left >= right for left, right in zip(values, values[1:]))

    # Increasing the certified mean strengthens the tail lower bound.
    assert tail_fraction_lower_bound(F(3, 5), F(1), F(1, 5)) > (
        tail_fraction_lower_bound(F(2, 5), F(1), F(1, 5))
    )

    # Scaling A and B together leaves a=nu*A/B unchanged.
    nu, A, B = F(2, 3), F(3, 4), F(5, 6)
    mean = nu * A / B
    scaled_mean = nu * (7 * A) / (7 * B)
    assert mean == scaled_mean
    assert tail_fraction_lower_bound(mean, F(1), F(1, 8)) == (
        tail_fraction_lower_bound(scaled_mean, F(1), F(1, 8))
    )

    try:
        tail_fraction_lower_bound(F(5, 4), F(1), F(0))
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent mean/upper bound accepted")

    for args in (
        (F(0), F(1), F(0)),
        (F(1), F(0), F(0)),
        (F(1, 2), F(1), F(-1, 4)),
    ):
        try:
            tail_fraction_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")

    print("PASS: exact-rational vorticity-weighted strain-tail bound")


if __name__ == "__main__":
    main()
