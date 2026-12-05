#!/usr/bin/env python3
"""Exact-rational regression for the second-moment tail refinement."""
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
    assert q < (k - c) * (m - c)  # strict improvement regime

    # With a smaller cap, the first-moment/support estimate is stronger.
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
    ):
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("incompatible hypotheses were accepted")

    print("PASS: second-moment and support tail bounds")
    print(f"improved case: support={b1}, second_moment={b2}")
    print("PASS: hypotheses, Jensen compatibility, and weaker-bound case")


if __name__ == "__main__":
    main()
