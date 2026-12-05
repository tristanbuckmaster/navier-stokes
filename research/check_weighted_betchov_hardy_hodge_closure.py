#!/usr/bin/env python3
"""Exact-rational checks for the weighted Betchov Hardy-Hodge closure."""

from fractions import Fraction as F


def hardy_hodge_constant(alpha: F) -> F:
    denominator = 1 - 6 * alpha - 3 * alpha**2
    if not F(0) < alpha <= F(1, 20) or denominator <= 0:
        raise ValueError("alpha must lie in (0, 1/20] for this checker")
    return F(4) / denominator


def choose_alpha(tail_ratio: F) -> F:
    if tail_ratio < 0:
        raise ValueError("tail ratio must be nonnegative")
    if tail_ratio == 0:
        return F(1, 20)
    return min(F(1, 20), F(1, 20) / tail_ratio)


def gamma_lower_bound(alpha: F, tail_ratio: F) -> F:
    denominator = 1 - 6 * alpha - 3 * alpha**2
    if denominator <= 0:
        raise ValueError("Hardy-Hodge denominator must be positive")
    tail_penalty = max(F(0), tail_ratio - (1 - alpha))
    return (
        F(3, 4)
        - 6 * alpha * tail_ratio / denominator
        - F(3, 2) * alpha * tail_penalty / (1 - alpha) ** 2
    )


def main() -> None:
    alpha = F(1, 20)
    denominator = 1 - 6 * alpha - 3 * alpha**2
    assert denominator == F(277, 400)
    assert hardy_hodge_constant(alpha) == F(1600, 277)
    assert F(3, 4) - F(120, 277) - F(30, 361) == F(93471, 399988)
    assert F(93471, 399988) > F(1, 5)

    # Fixed small-tail specialization.
    assert F(3, 4) - 6 * alpha * F(19, 20) / denominator == F(375, 1108)
    assert F(3, 4) - 6 * alpha * F(19, 20) / denominator > F(1, 5)
    assert F(3, 16) * (1 + alpha) == F(63, 320)
    assert F(3, 8) * alpha == F(3, 160)

    # The selected alpha gives a uniform positive coefficient for arbitrary
    # finite C_W/nu. These are exact rational stress cases, not PDE tests.
    ratios = (
        F(0),
        F(1, 100),
        F(1, 20),
        F(19, 20),
        F(1),
        F(2),
        F(10),
        F(100),
        F(10**6),
    )
    for ratio in ratios:
        selected = choose_alpha(ratio)
        assert F(0) < selected <= F(1, 20)
        assert selected * ratio <= F(1, 20)
        assert 1 - 6 * selected - 3 * selected**2 >= F(277, 400)
        assert hardy_hodge_constant(selected) > 0
        assert gamma_lower_bound(selected, ratio) >= F(93471, 399988)
        assert gamma_lower_bound(selected, ratio) > F(1, 5)

    print(
        "PASS: exact-rational Hardy-Hodge coefficient, tail-dependent "
        "weight selection, and closed cubic-strain coercivity constants"
    )


if __name__ == "__main__":
    main()
