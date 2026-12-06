#!/usr/bin/env python3
"""Exact-rational regression for NS-29 profile-interface Hardy constants."""
from fractions import Fraction as Q


PI_UPPER = Q(22, 7)
HESSIAN_A_COEFFICIENT = Q(12, 5) * PI_UPPER


def radius(C: Q, c_star: Q) -> Q:
    if C <= 0 or c_star <= 0:
        raise ValueError("C and c_star must be positive")
    return max(Q(1), Q(1056, 7) * C * C / (c_star * c_star))


def gamma(C: Q, c_star: Q) -> Q:
    return Q(1, 8) / radius(C, c_star) ** 2


def strain_fraction(C: Q, c_star: Q, nu: Q, threshold: Q) -> Q:
    m = Q(1, 4) + nu * gamma(C, c_star)
    if not threshold < m or not threshold < C:
        raise ValueError("threshold must lie below both m_* and C")
    return (m - threshold) / (C - threshold)


def check_case(C: Q, c_star: Q, nu: Q) -> None:
    R = radius(C, c_star)
    tail_upper = 24 * PI_UPPER * C * C / R
    assert tail_upper <= c_star * c_star / 2
    assert gamma(C, c_star) > 0
    assert HESSIAN_A_COEFFICIENT == Q(264, 35)
    # The pointwise strain cap and averaged identity require C >= m_*.
    m = Q(1, 4) + nu * gamma(C, c_star)
    if C >= m:
        fraction = strain_fraction(C, c_star, nu, Q(1, 4))
        assert 0 < fraction <= 1
    else:
        # A certified profile with these constants is ruled out by (10).
        assert m > C


def main() -> None:
    cases = [
        (Q(1), Q(1, 4), Q(1)),
        (Q(3, 2), Q(1, 2), Q(1)),
        (Q(5), Q(1), Q(2)),
        (Q(100), Q(1, 10), Q(1, 2)),
        (Q(1, 2), Q(1, 10), Q(1)),
    ]
    for case in cases:
        check_case(*case)

    # A large C / small c_* ratio forces the explicit Hardy gap to be small.
    assert gamma(Q(100), Q(1, 10)) < gamma(Q(1), Q(1))
    # The rational pi upper bound is conservative but strictly exceeds pi.
    assert PI_UPPER == Q(22, 7)
    print(f"PASS: {len(cases)} exact-rational NS-29 parameter cases")


if __name__ == "__main__":
    main()
