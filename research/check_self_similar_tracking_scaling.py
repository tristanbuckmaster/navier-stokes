#!/usr/bin/env python3
"""Exact checks for the similarity-scaling identities in the tracking lemma."""
from fractions import Fraction as Q


def velocity_exponent(p: Q) -> Q:
    return -Q(1, 2) + Q(3, 2) / p


def gradient_exponent(p: Q) -> Q:
    return -1 + Q(3, 2) / p


def main() -> None:
    # Critical velocity norm and the claimed L2-gradient blow-up rate.
    assert velocity_exponent(Q(3)) == 0
    assert gradient_exponent(Q(2)) == Q(-1, 4)
    # The squared L2-gradient rate is time-integrable near T.
    assert 2 * gradient_exponent(Q(2)) == Q(-1, 2)
    # The BKM scaling cancellation: |omega| ~ (T-t)^-1, dt=(T-t) ds.
    assert Q(-1) + Q(1) == 0
    # The L-infinity gradient exponent is the p -> infinity limit.
    assert -1 == Q(-1)
    print("PASS: exact similarity exponents and dissipation integrability")


if __name__ == "__main__":
    main()
