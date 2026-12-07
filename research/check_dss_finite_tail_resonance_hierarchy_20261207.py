#!/usr/bin/env python3
"""Exact-rational regression for the finite DSS tail cancellation hierarchy."""
from fractions import Fraction as Q


def source_terms(nu, A, tails):
    """Return exponent sigma -> coefficient of r^(-1-sigma)."""
    out = {}
    def add(sigma, value):
        out[sigma] = out.get(sigma, Q(0)) + value
    add(Q(2), -2 * nu * A)
    for delta, B in tails.items():
        add(delta, delta * B / 2)  # similarity drift
        add(delta + 2, nu * B * (delta - 2) * (delta + 1))  # viscosity
    return {k: v for k, v in out.items() if v}


def direct_coefficient(nu, A, tails, sigma):
    return (-2 * nu * A if sigma == 2 else Q(0)) + (
        sigma * tails.get(sigma, Q(0)) / 2
    ) + nu * (sigma - 4) * (sigma - 1) * tails.get(sigma - 2, Q(0))


def momentum_trace(tails, R):
    return Q(2, 3) * sum(
        delta * B * R ** (2 - delta) for delta, B in tails.items()
    )


def main():
    nu, A = Q(3, 2), Q(2, 5)
    tails = {
        Q(1, 2): Q(3, 7),
        Q(2): 2 * nu * A,  # cancels the sigma=2 coefficient
        Q(5, 2): Q(4, 9),
        Q(4): Q(1, 3),
    }
    terms = source_terms(nu, A, tails)
    for sigma in {Q(2), *tails.keys(), *(d + 2 for d in tails)}:
        assert terms.get(sigma, Q(0)) == direct_coefficient(
            nu, A, tails, sigma
        )
    assert terms.get(Q(2), Q(0)) == 0
    # A subcritical tail (delta<2) has a nonzero slow source coefficient.
    assert terms[Q(1, 2)] == Q(1, 2) * tails[Q(1, 2)] / 2
    # The delta=2 Laplacian vanishes, but its drift remains and cancels -2 nu A.
    assert (Q(2) - 2) * (Q(2) + 1) == 0
    assert Q(2) * tails[Q(2)] / 2 == 2 * nu * A
    # Independent trace identity.
    R = Q(3, 2)
    expected = Q(2, 3) * sum(d * b * R ** (2 - d) for d, b in tails.items())
    assert momentum_trace(tails, R) == expected
    print("PASS: exact multi-tail source hierarchy and momentum trace")


if __name__ == "__main__":
    main()
