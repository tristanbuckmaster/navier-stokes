#!/usr/bin/env python3
"""Exact-rational checks for finite DSS degree-one tail superposition."""
from fractions import Fraction as Q


def l5(m):
    return m * (m + 3)


def terms(nu, A, tails):
    out = [(Q(-3), -2 * nu * A)]
    trace = []
    for delta, B in tails:
        out.append((Q(-1) - delta, delta * B / 2))
        out.append((Q(-3) - delta, nu * B * l5(Q(-1) - delta)))
        trace.append((Q(2) - delta, Q(2, 3) * delta * B))
    return out, trace


def main():
    nu, A = Q(7, 5), Q(3, 2)
    tails = [
        (Q(1, 2), Q(2, 7)),
        (Q(1), Q(-3, 11)),
        (Q(2), Q(5, 13)),
        (Q(5, 2), Q(7, 17)),
        (Q(3), Q(-2, 9)),
    ]
    src, trace = terms(nu, A, tails)
    assert src[0] == (Q(-3), -2 * nu * A)
    for j, (delta, B) in enumerate(tails):
        drift, visc = src[1 + 2*j], src[2 + 2*j]
        assert drift == (Q(-1)-delta, delta*B/2)
        assert visc == (Q(-3)-delta, nu*B*(delta-2)*(delta+1))
        assert trace[j] == (Q(2)-delta, 2*delta*B/3)
    # Exact trace regimes: growth, constant, then decay.
    assert trace[0][0] == Q(3, 2)
    assert trace[2][0] == 0
    assert trace[3][0] == Q(-1, 2)
    # Equal-exponent terms aggregate linearly; distinct exponents remain distinct.
    grouped = {}
    for d, b in [(Q(1), Q(2)), (Q(1), Q(-5, 3)), (Q(2), Q(4))]:
        grouped[d] = grouped.get(d, Q(0)) + b
    assert grouped == {Q(1): Q(1, 3), Q(2): Q(4)}
    # At delta=2, the correction's L5 coefficient vanishes but drift does not.
    assert l5(Q(-3)) == 0
    assert Q(2)*Q(5,13)/2 != 0
    print("PASS: exact finite-tail source superposition, trace thresholds, and resonance checks")


if __name__ == "__main__":
    main()
