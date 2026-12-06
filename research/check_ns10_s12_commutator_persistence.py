#!/usr/bin/env python3
"""Exact-rational checks for the NS-10-S12 Duhamel persistence criterion."""
from fractions import Fraction as Q
from math import isqrt


def sqrt_q(x: Q) -> Q:
    assert x >= 0
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    assert a * a == x.numerator and b * b == x.denominator
    return Q(a, b)


def remainder_bound(M: Q, N: Q, t: Q) -> Q:
    assert M >= 0 and N >= 0 and t >= 0
    return (M + N) * t * t / 2


def lower_bound(k0: Q, M: Q, N: Q, t: Q) -> Q:
    assert k0 >= 0
    assert (M + N) * t <= k0
    return t * k0 / 2


def check_abstract(k0: Q, M: Q, N: Q, t: Q) -> None:
    rem = remainder_bound(M, N, t)
    if (M + N) * t <= k0:
        c_lower = t * k0 - rem
        assert c_lower >= lower_bound(k0, M, N, t)
        assert c_lower == t * k0 - (M + N) * t * t / 2


def check_critical_scale(kappa: Q, eps: Q, nu: Q, factor: Q) -> None:
    assert kappa > 0 and 0 < eps <= 1 and nu > 0 and 0 <= factor <= 1
    root_eps = sqrt_q(eps)
    k0_lower = kappa / (eps**4 * root_eps)  # kappa * eps^(-9/2)
    t_diff = eps * eps / nu
    budget = nu * kappa / (eps**6 * root_eps)  # nu*kappa*eps^(-13/2)
    M_plus_N = factor * budget
    assert M_plus_N * t_diff <= k0_lower
    c_lower = lower_bound(k0_lower, M_plus_N, Q(0), t_diff)
    target = kappa / (2 * nu * eps**2 * root_eps)  # kappa/(2nu)*eps^(-5/2)
    assert c_lower == target


def main() -> None:
    abstract_cases = [
        (Q(10), Q(2), Q(3), Q(2)),
        (Q(5), Q(2), Q(1), Q(1)),
        (Q(7, 3), Q(1, 4), Q(1, 2), Q(2, 3)),
        (Q(100), Q(7), Q(11), Q(1, 4)),
        (Q(3, 2), Q(1, 5), Q(2, 5), Q(1)),
    ]
    for case in abstract_cases:
        check_abstract(*case)

    scale_cases = [
        (Q(2), Q(1, 4), Q(1), Q(1)),
        (Q(3, 2), Q(1, 9), Q(2), Q(1, 2)),
        (Q(5), Q(1, 16), Q(1, 2), Q(1, 4)),
        (Q(7, 3), Q(1, 25), Q(3, 2), Q(3, 4)),
    ]
    for case in scale_cases:
        check_critical_scale(*case)

    print(
        f"PASS: {len(abstract_cases)} abstract and {len(scale_cases)} "
        "critical-scale exact-rational cases"
    )


if __name__ == "__main__":
    main()
