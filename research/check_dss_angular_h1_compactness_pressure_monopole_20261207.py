#!/usr/bin/env python3
"""Exact finite-mode regression for the DSS angular H1 compactness lemma."""
from fractions import Fraction as Q


def l2_sq(coeff):
    return sum((v * v for v in coeff.values()), Q(0))


def h1_sq(coeff):
    return sum(((1 + ell * (ell + 1)) * v * v
                for ell, v in coeff.items()), Q(0))


def tail_sq(coeff, cutoff):
    return sum((v * v for ell, v in coeff.items() if ell > cutoff), Q(0))


def low_difference_sq(left, right, cutoff):
    keys = {ell for ell in left.keys() | right.keys() if ell <= cutoff}
    return sum(((left.get(ell, Q(0)) - right.get(ell, Q(0))) ** 2
                for ell in keys), Q(0))


def main():
    cases = [
        ({0: Q(1, 3), 1: Q(2, 5), 4: Q(3, 7), 8: Q(1, 11)},
         {0: Q(1, 3), 1: Q(2, 5), 4: Q(2, 7), 8: Q(1, 13)}, 2),
        ({2: Q(3, 8), 3: Q(1, 9), 7: Q(2, 13)},
         {2: Q(1, 4), 3: Q(1, 9), 7: Q(1, 13)}, 3),
        ({1: Q(2, 3), 5: Q(1, 17)}, {1: Q(2, 3), 5: Q(1, 19)}, 1),
    ]
    checks = 0
    for an, a, cutoff in cases:
        # The exact spectral tail estimate for each field.
        threshold = 1 + (cutoff + 1) * (cutoff + 2)
        assert tail_sq(an, cutoff) <= h1_sq(an) / threshold
        assert tail_sq(a, cutoff) <= h1_sq(a) / threshold
        checks += 2
        # Exact tail-difference Cauchy bound, followed by the L2 split.
        diff = {ell: an.get(ell, Q(0)) - a.get(ell, Q(0))
                for ell in an.keys() | a.keys()}
        lhs_sq = l2_sq(diff)
        low_sq = low_difference_sq(an, a, cutoff)
        tail_diff_sq = tail_sq(diff, cutoff)
        tail_n_sq = tail_sq(an, cutoff)
        tail_a_sq = tail_sq(a, cutoff)
        assert tail_diff_sq <= 2 * (tail_n_sq + tail_a_sq)
        assert lhs_sq == low_sq + tail_diff_sq
        checks += 2
        # Squared quadratic-map continuity, with no floating-point square roots.
        lhs = abs(l2_sq(an) - l2_sq(a))
        # Replace the square-root expression by a rational Cauchy upper bound.
        rhs_sq = lhs_sq * 2 * (l2_sq(an) + l2_sq(a))
        assert lhs * lhs <= rhs_sq
        checks += 1
    print(f"PASS: {checks} exact rational finite-mode checks")


if __name__ == "__main__":
    main()
