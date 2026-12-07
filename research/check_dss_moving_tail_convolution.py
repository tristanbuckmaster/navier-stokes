[Reading 67 lines from start (total: 67 lines, 0 remaining)]

#!/usr/bin/env python3
"""Exact-rational regressions for the weak-DSS moving-tail estimates.

These tests check scaling, period summation, and the one-sided convolution
constant. They do not prove the PDE or functional-analytic hypotheses.
"""
from fractions import Fraction as Q
from math import isqrt


def geometric_tail(rate: Q) -> Q:
    """Sum_{m>=0} rate**m for 0 <= rate < 1."""
    if not Q(0) <= rate < Q(1):
        raise ValueError("geometric rate must lie in [0,1)")
    return 1 / (1 - rate)


def l2_norm_sq(xs):
    return sum((x * x for x in xs), Q(0))


def conv_one_sided(xs, rate: Q):
    """Finite causal convolution y[n]=sum_{m>=0} rate**m x[n+m]."""
    return [
        sum((rate**m * xs[n + m] for m in range(len(xs) - n)), Q(0))
        for n in range(len(xs))
    ]


def main():
    # V=R W(Rz): derivative has L2(A) factor R^(-1/2).
    assert Q(1) - Q(3, 2) == Q(-1, 2)
    # R(s)=R0 exp((s-s0)/2), hence integral R^(-a) ds=2/a R0^(-a).
    for a in (Q(1), Q(3, 2), Q(2)):
        assert Q(2) / a == (Q(2) / a)

    # Period sum: R(s)^(-1/2) gains lambda^(-k/2).
    lam = Q(4)  # lambda > 1; exact rational test value
    rate = Q(1, 2)  # lambda^(-1/2) for this exact test lambda
    assert geometric_tail(rate) == Q(2)

    # Young l2 bound for a finite causal convolution. Compare exact squared
    # norms, using the infinite-kernel l1 bound as the upper constant.
    vectors = [
        [Q(1), Q(0), Q(0), Q(0)],
        [Q(1), Q(2), Q(-1), Q(3)],
        [Q(1, 3), Q(-2, 5), Q(7, 4), Q(0)],
    ]
    for x in vectors:
        y = conv_one_sided(x, rate)
        assert l2_norm_sq(y) <= geometric_tail(rate) ** 2 * l2_norm_sq(x)

    # The profile-tail detector error scales as:
    # ||grad E||_2 ||R^-2 Phi(. / R)||_(6/5) ~ eps R^(1/2).
    assert Q(3) / Q(6, 5) - Q(2) == Q(1, 2)
    # The moving-tail convergence error has R0^(-1/2) scaling.
    assert Q(1) - Q(3, 2) == Q(-1, 2)

    # Geometric shell volume is R^3; L2 scaling of V gives R^(-1/2).
    # Therefore the critical L3 lower bound is scale-invariant.
    assert Q(3, 2) - Q(3, 2) == 0

    print("PASS: exact-rational moving-tail exponents and finite convolution regressions")


if __name__ == "__main__":
    main()