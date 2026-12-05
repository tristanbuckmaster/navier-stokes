#!/usr/bin/env python3
"""Exact-rational checks for sharpness of the strain-superlevel mass bound."""
from fractions import Fraction as F


def first_moment_mass_bound(mean: F, threshold: F, cap: F) -> F:
    if not (0 <= threshold < mean < cap):
        raise ValueError("require 0 <= threshold < mean < cap")
    return (mean - threshold) / (cap - threshold)


def q_moment_mass_bound(mean: F, threshold: F, cap: F, q: int) -> F:
    if not (0 <= threshold < mean < cap) or not isinstance(q, int) or q < 1:
        raise ValueError("invalid parameters")
    return (mean**q - threshold**q) / (cap**q - threshold**q)


def main() -> None:
    cases = [
        (F(1, 2), F(1, 5), F(1), 2),
        (F(2, 3), F(1, 4), F(5, 4), 3),
        (F(7, 8), F(1, 8), F(3, 2), 4),
        (F(3, 5), F(0), F(2), 8),
    ]
    for mean, threshold, cap, q in cases:
        p = first_moment_mass_bound(mean, threshold, cap)
        # Two-point law: X=threshold with mass 1-p, X=cap with mass p.
        assert (1 - p) * threshold + p * cap == mean
        assert p == (mean - threshold) / (cap - threshold)
        assert q_moment_mass_bound(mean, threshold, cap, q) <= p

    # Strict inequality for q>1 and an interior threshold/mean.
    assert q_moment_mass_bound(F(1, 2), F(1, 5), F(1), 2) < (
        first_moment_mass_bound(F(1, 2), F(1, 5), F(1))
    )

    # Endpoint/invalid parameter handling.
    for args in ((F(1, 2), F(1, 2), F(1)), (F(1, 2), F(0), F(1, 2))):
        try:
            first_moment_mass_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid strict-bound case accepted")

    print("PASS: first-moment superlevel bound is sharp from mean/cap data")
    print("PASS: q-moment mass estimate is no stronger for tested q=2,3,4,8")


if __name__ == "__main__":
    main()
