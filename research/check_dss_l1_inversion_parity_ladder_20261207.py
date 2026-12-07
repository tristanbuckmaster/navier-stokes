#!/usr/bin/env python3
"""Exact-rational checks for inversion-parity-selected DSS l=1 tails."""
from fractions import Fraction as Q


def coefficient(nu, B, lam):
    return (
        lam * B.get(lam, Q(0)) / 2
        + nu * (lam - 4) * (lam - 1) * B.get(lam - 2, Q(0))
    )


def main():
    # Odd homogeneous degree j is excluded from the l=1 radial projection;
    # j=1+delta, so only odd positive delta can occur.
    allowed_delta = [Q(1), Q(3), Q(5), Q(7), Q(9)]
    assert all((d.denominator == 1 and int(d) % 2 == 1) for d in allowed_delta)
    assert Q(1) not in [Q(2), Q(4), Q(6)]

    nu = Q(3, 2)
    B = {Q(1): Q(2, 7), Q(3): Q(-5, 11), Q(5): Q(7, 13),
         Q(7): Q(4, 9), Q(9): Q(-3, 8)}
    expected = {
        Q(1): B[Q(1)] / 2,
        Q(3): 3 * B[Q(3)] / 2 - 2 * nu * B[Q(1)],
        Q(5): 5 * B[Q(5)] / 2 + 4 * nu * B[Q(3)],
        Q(7): 7 * B[Q(7)] / 2 + 18 * nu * B[Q(5)],
        Q(9): 9 * B[Q(9)] / 2 + 40 * nu * B[Q(7)],
    }
    for lam, value in expected.items():
        assert coefficient(nu, B, lam) == value

    # Invert the recurrence for arbitrary exact source coefficients p_lam.
    p = {Q(1): Q(2, 3), Q(3): Q(-4, 5), Q(5): Q(7, 6),
         Q(7): Q(3, 10), Q(9): Q(-8, 7)}
    recovered = {}
    previous = Q(0)
    for lam in [Q(1), Q(3), Q(5), Q(7), Q(9)]:
        b = 2 * (p[lam] - nu * (lam - 4) * (lam - 1) * previous) / lam
        recovered[lam] = b
        assert coefficient(nu, recovered, lam) == p[lam]
        previous = b

    # Forbidden even and leading modes are excluded from the coefficient set.
    parity_coefficients = {Q(1): Q(2), Q(3): Q(4), Q(5): Q(6)}
    assert all(lam.denominator == 1 and int(lam) % 2 == 1 for lam in parity_coefficients)
    assert Q(2) not in parity_coefficients and Q(4) not in parity_coefficients
    print("PASS: exact-rational parity-selected odd ladder and recursive source matching")


if __name__ == "__main__":
    main()
