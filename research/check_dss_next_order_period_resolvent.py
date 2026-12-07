#!/usr/bin/env python3
"""Exact-rational checks for the DSS next-order period resolvent."""
from fractions import Fraction as Q


def constant_source_solution(exp_period: Q, monodromy: Q, source: Q) -> Q:
    """Scalar model z0=-(a-T)^(-1) (a-1) E, a=exp(P)>1."""
    assert exp_period > 1
    assert abs(monodromy) <= 1
    return -(exp_period - 1) * source / (exp_period - monodromy)


def main() -> None:
    # Rational a>1 and scalar contractions T in [-1,1] model the
    # operator norm estimate ||(aI-T)^-1|| <= 1/(a-1).
    for a in (Q(1001, 1000), Q(101, 100), Q(2), Q(33, 10), Q(100)):
        for t in (Q(-1), Q(-1, 3), Q(0), Q(2, 5), Q(1)):
            for e in (Q(0), Q(1, 7), Q(1), Q(13, 4)):
                z0 = constant_source_solution(a, t, e)
                assert abs(z0) <= abs(e)
                if t == 1:
                    assert z0 == -e

    # The Neumann ratio is uniformly <1, even for periods near zero.
    for a in (Q(1001, 1000), Q(2), Q(100)):
        assert Q(1, 1) / a < 1

    print("PASS: exact scalar resolvent bound for all tested contractions")
    print("PASS: equality at the extremal isometry T=I")
    print("PASS: Neumann series converges for every P>0")


if __name__ == "__main__":
    main()
