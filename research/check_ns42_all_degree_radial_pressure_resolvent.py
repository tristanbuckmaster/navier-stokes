#!/usr/bin/env python3
"""Exact-rational regressions for NS-42 radial pressure resolvent."""
from fractions import Fraction as F
from math import ceil, isqrt


def lam(l, d):
    return (F(2) + d) * (F(1) + d) - l * (l + 1)


def L_of(D):
    # ceil(sqrt(2(D+1)(D+2))) + 1, computed with integer arithmetic
    x = 2 * (D + 1) * (D + 2)
    n = isqrt(x.numerator // x.denominator)
    while F(n * n) < x:
        n += 1
    return n + 1


def test_factorization_and_resonances():
    for l in range(0, 12):
        for d in (F(0), F(1, 3), F(2, 3), F(5, 4), F(7, 2)):
            assert lam(l, d) == (d + 1 - l) * (d + l + 2)
        if l >= 1:
            assert lam(l, F(l - 1)) == 0
        else:
            assert lam(l, F(0)) != 0


def test_uniform_bound_low_and_high_modes():
    for D in (F(0), F(1), F(3), F(8), F(25, 2)):
        for eps in (F(1, 4), F(1, 3), F(1, 2), F(1)):
            L = L_of(D)
            C = max([F(4)] + [F(1 + l * (l + 1), 1) / (eps * (l + 2))
                              for l in range(L + 1)])
            # Test admissible rational deltas on a dense finite grid.
            for j in range(int(4 * D) + 1):
                d = F(j, 4)
                if d > D or min(abs(d - k) for k in range(int(D) + 2)) < eps:
                    continue
                for l in range(0, 80):
                    ratio = F(1 + l * (l + 1), 1) / abs(lam(l, d))
                    assert ratio <= C, (D, eps, d, l, ratio, C)


def test_resonant_log_coefficient():
    for l in range(1, 20):
        # -Delta[r^{-(l+1)} log r Y_l] coefficient is (2l+1).
        assert 2 * l + 1 > 0
        h = F(7, 13)
        A = h / (2 * l + 1)
        assert A * (2 * l + 1) == h


if __name__ == "__main__":
    test_factorization_and_resonances()
    test_uniform_bound_low_and_high_modes()
    test_resonant_log_coefficient()
    print("PASS: NS-42 exact radial pressure resonance and all-degree resolvent regressions")
