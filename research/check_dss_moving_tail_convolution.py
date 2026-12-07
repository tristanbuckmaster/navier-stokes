[Reading 63 lines from start (total: 63 lines, 0 remaining)]

#!/usr/bin/env python3
"""Exact-rational regressions for DSS characteristic and moving-tail exponents.

These checks validate scaling algebra and finite convolution instances only;
they do not prove the weak PDE identity or the certificate.
"""
from fractions import Fraction as Q


def geometric_tail(rate: Q) -> Q:
    if not Q(0) <= rate < Q(1):
        raise ValueError("geometric rate must lie in [0,1)")
    return 1 / (1 - rate)


def l2_norm_sq(xs):
    return sum((x * x for x in xs), Q(0))


def conv_one_sided(xs, rate: Q):
    return [
        sum((rate**m * xs[n + m] for m in range(len(xs) - n)), Q(0))
        for n in range(len(xs))
    ]


def main():
    # V=R W(Rz): ||V||_p = R^(1-3/p)||W||_p.
    assert Q(1) - Q(3, 2) == Q(-1, 2)  # p=2
    assert Q(1) - Q(3, 6) == Q(1, 2)   # p=6
    assert Q(1) - Q(3, 3) == Q(0)      # p=3 is scale invariant

    # Physical u=R W(Rx) with R=tau^(-1/2):
    # ||u||_p = tau^(-1/2+3/(2p)) ||W||_p.
    assert Q(-1, 2) + Q(3, 4) == Q(1, 4)   # p=2 norm; squared gives tau^1/2
    assert Q(-1, 2) + Q(3, 6) == Q(0)      # p=3 norm invariant
    assert Q(-1, 2) + Q(3, 12) == Q(-1, 4) # gradient L2 norm exponent

    # Characteristic derivative: ||d_s V||_2=R^(-1/2)||F||_2.
    # Over each period R grows by lambda, so the norm factor is lambda^(-k/2).
    lam = Q(4)
    rate = Q(1, 2)  # lambda^(-1/2)
    assert geometric_tail(rate) == Q(2)
    assert sum((rate**k for k in range(8)), Q(0)) <= geometric_tail(rate)

    # Finite causal convolution obeys the l2 Young bound with ||h||_1.
    vectors = [
        [Q(1), Q(0), Q(0), Q(0)],
        [Q(1), Q(2), Q(-1), Q(3)],
        [Q(1, 3), Q(-2, 5), Q(7, 4), Q(0)],
    ]
    for x in vectors:
        y = conv_one_sided(x, rate)
        assert l2_norm_sq(y) <= geometric_tail(rate) ** 2 * l2_norm_sq(x)

    # L3 interpolation from L2 and L6 uses equal interpolation weights.
    assert Q(1, 3) == (Q(1, 2) + Q(1, 6)) / 2

    print("PASS: exact-rational DSS characteristic, physical scaling, and convolution regressions")


if __name__ == "__main__":
    main()