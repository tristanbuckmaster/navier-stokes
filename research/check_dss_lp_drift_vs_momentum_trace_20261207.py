#!/usr/bin/env python3
"""Exact-rational checks for DSS Lp drift and momentum trace thresholds."""
from fractions import Fraction as Q


def drift_threshold(d: int, p: Q) -> Q:
    if d < 3 or p < 1:
        raise ValueError("require d >= 3 and finite p >= 1")
    return Q(d, 1) / p - 1


def momentum_threshold(d: int) -> Q:
    if d < 3:
        raise ValueError("require d >= 3")
    return Q(d - 1)


def radial_integrand_exponent(d: int, p: Q, delta: Q) -> Q:
    return Q(d - 1) - p * (1 + delta)


def trace_exponent(d: int, delta: Q) -> Q:
    return Q(d - 1) - delta


def check(d: int, p: Q) -> None:
    lp, trace = drift_threshold(d, p), momentum_threshold(d)
    assert radial_integrand_exponent(d, p, lp) == -1
    assert radial_integrand_exponent(d, p, lp + Q(1, 100)) < -1
    assert radial_integrand_exponent(d, p, lp - Q(1, 100)) > -1
    assert trace_exponent(d, trace) == 0
    assert trace_exponent(d, trace + Q(1, 100)) < 0
    assert trace_exponent(d, trace - Q(1, 100)) > 0
    if p == 1:
        assert lp == trace
    else:
        assert lp < trace
        delta = max(Q(1, 100), (max(Q(0), lp) + trace) / 2)
        assert delta <= trace
        assert radial_integrand_exponent(d, p, delta) < -1
        assert trace_exponent(d, delta) >= 0


def main() -> None:
    ps = (Q(1), Q(3, 2), Q(2), Q(3), Q(6))
    for d in range(3, 13):
        for p in ps:
            check(d, p)
        print(f"PASS d={d}: L1 threshold={drift_threshold(d, Q(1))}; trace threshold={momentum_threshold(d)}")
    print("PASS: L1 threshold coincides with trace; all tested p>1 have a strict gap")


if __name__ == "__main__":
    main()
