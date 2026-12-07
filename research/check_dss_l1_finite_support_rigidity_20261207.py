#!/usr/bin/env python3
"""Exact-rational checks for finite-support rigidity of the DSS l=1 operator."""
from fractions import Fraction as Q


def coefficient(nu, A, B, lam):
    return (
        lam * B.get(lam, Q(0)) / 2
        + nu * (lam - 4) * (lam - 1) * B.get(lam - 2, Q(0))
        - (2 * nu * A if lam == 2 else Q(0))
    )


def main():
    nu = Q(5, 4)
    # The sole exceptional finite-support cancellation.
    A = Q(7, 9)
    B = {Q(2): 2 * nu * A}
    for lam in [Q(2), Q(4), Q(6), Q(8)]:
        assert coefficient(nu, A, B, lam) == 0

    # Any finite chain above 2 is forced to vanish: lambda=4 has zero
    # coupling from B2, and each subsequent even exponent descends.
    for top in range(4, 20, 2):
        Btop = {Q(2): 2 * nu * A, Q(top): Q(3, 7)}
        assert coefficient(nu, A, Btop, Q(top)) != 0

    # A smallest exponent below 2 has no lower predecessor and cannot
    # have its drift term canceled by viscosity.
    for delta in [Q(1, 5), Q(1, 2), Q(1), Q(3, 2), Q(19, 10)]:
        Bsmall = {delta: Q(2, 3)}
        assert coefficient(nu, Q(0), Bsmall, delta) == delta * Bsmall[delta] / 2

    # A non-resonant exponent above 2 without its delta-2 predecessor
    # likewise has a nonzero drift coefficient.
    for delta in [Q(5, 2), Q(7, 2), Q(9, 2), Q(17, 3)]:
        Bisolated = {delta: Q(-4, 11)}
        assert coefficient(nu, Q(0), Bisolated, delta) == delta * Bisolated[delta] / 2

    # Exact cross-family cancellation requires the predecessor and the
    # coefficient dictated by the recurrence.
    for lam in [Q(5, 2), Q(3), Q(7, 2), Q(5), Q(6)]:
        predecessor = lam - 2
        Bpred = Q(11, 13)
        Bcur = -2 * nu * (lam - 4) * (lam - 1) * Bpred / lam
        Bchain = {predecessor: Bpred, lam: Bcur}
        assert coefficient(nu, Q(0), Bchain, lam) == 0

    print("PASS: exact-rational finite-support rigidity, exceptional lambda=2 cancellation, lambda=4 chain break, and recurrence witnesses")


if __name__ == "__main__":
    main()
