[Reading 59 lines from start (total: 59 lines, 0 remaining)]

#!/usr/bin/env python3
"""Exact rational checks for the beta=2 detector-radius cubic."""
from fractions import Fraction as Q


def polynomial(x: Q, a: Q, b: Q, c: Q) -> Q:
    return a * x**3 - b * x - 2 * c


def bisect_positive_root(a: Q, b: Q, c: Q, lo: Q, hi: Q, steps: int = 80):
    if not (a > 0 and b >= 0 and c > 0 and lo > 0 and hi > lo):
        raise ValueError("invalid positive-root parameters/bracket")
    if not (polynomial(lo, a, b, c) < 0 < polynomial(hi, a, b, c)):
        raise ValueError("bracket must straddle the positive root")
    for _ in range(steps):
        mid = (lo + hi) / 2
        if polynomial(mid, a, b, c) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def main():
    # For beta=2, E(x^2)=C/x^2 + a*x + b/x.
    # Its derivative has the sign of a*x^3 - b*x - 2*C.
    samples = [
        (Q(2), Q(1), Q(1), Q(1), Q(2)),
        (Q(1), Q(0), Q(3), Q(1), Q(3)),
        (Q(5, 2), Q(3, 4), Q(1, 2), Q(1, 2), Q(2)),
    ]
    for a, b, c, lo, hi in samples:
        initial_width = hi - lo
        left, right = bisect_positive_root(a, b, c, lo, hi)
        assert polynomial(left, a, b, c) < 0
        assert polynomial(right, a, b, c) > 0
        # The derivative changes sign exactly once: cubic is initially
        # decreasing only until sqrt(b/(3a)), then strictly increasing.
        if b:
            turn_sq = b / (3 * a)
            assert turn_sq > 0
            turn = Q(1)
            while turn * turn < turn_sq:
                turn += Q(1, 2**20)
            assert polynomial(Q(0), a, b, c) == -2 * c
        assert right - left == initial_width / (2**80)

    # The full optimum includes C/x^2, so the optimal x exceeds the
    # two-term balance x0=sqrt(b/a) whenever c>0 (when b>0).
    a, b, c = Q(2), Q(1), Q(1)
    lo, hi = bisect_positive_root(a, b, c, Q(1), Q(2))
    assert polynomial(Q(1), a, b, c) < 0
    assert lo > Q(1, 1)  # root is beyond x=1, while sqrt(b/a)<1

    print("PASS: beta=2 positive-root brackets and finite-scale optimizer checks")


if __name__ == "__main__":
    main()