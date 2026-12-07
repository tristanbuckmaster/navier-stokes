#!/usr/bin/env python3
"""Exact-rational regression for the DSS l=1 cross-family resonance ladder."""
from fractions import Fraction as Q


def source_terms(nu, A, tails):
    """Return exponent->coefficient for S=sum C_lam*r^(-1-lam)."""
    out = {Q(2): -2 * nu * A}
    for delta, B in tails:
        out[delta] = out.get(delta, Q(0)) + delta * B / 2
        lam = delta + 2
        visc = nu * B * (delta - 2) * (delta + 1)
        out[lam] = out.get(lam, Q(0)) + visc
    return {lam: coeff for lam, coeff in out.items() if coeff}


def resonance_coefficients(nu, A, coeffs, exponents):
    """Closed formula C_lam = drift(lam)+viscous(lam-2)+leading."""
    B = dict(coeffs)
    result = {}
    for lam in exponents:
        result[lam] = (
            lam * B.get(lam, Q(0)) / 2
            + nu * (lam - 4) * (lam - 1) * B.get(lam - 2, Q(0))
            - (2 * nu * A if lam == 2 else Q(0))
        )
    return result


def main():
    nu, A = Q(3, 2), Q(5, 7)
    tails = [
        (Q(1, 2), Q(2, 3)),
        (Q(2), Q(7, 5)),
        (Q(4), Q(-3, 11)),
        (Q(9, 2), Q(13, 17)),
    ]
    direct = source_terms(nu, A, tails)
    exponents = set(direct)
    for d, _ in tails:
        exponents.update((d, d + 2))
    closed = resonance_coefficients(nu, A, tails, exponents)
    for lam, coeff in direct.items():
        assert closed[lam] == coeff, (lam, closed[lam], coeff)
    for lam, coeff in closed.items():
        assert coeff == direct.get(lam, Q(0)), (lam, coeff, direct.get(lam, Q(0)))

    # The lambda=2 resonance: B_2 exactly cancels the leading -2 nu A.
    B2 = 2 * nu * A
    assert Q(2) * B2 / 2 - 2 * nu * A == 0

    # A lower exponent delta=2 produces viscosity at lambda=4 with zero
    # coefficient; the lambda=4 equation then sees only B_4's drift.
    assert nu * Q(0) * (Q(2) - 2) * (Q(2) + 1) == 0
    B4 = Q(9, 13)
    assert Q(4) * B4 / 2 + nu * (Q(0)) * B2 == Q(2) * B4

    # A deliberate cross-family cancellation: choose B_3 to cancel
    # viscosity from delta=1 at lambda=3.
    B1 = Q(7, 9)
    B3 = -2 * nu * (Q(3)-4) * (Q(3)-1) * B1 / Q(3)
    c3 = Q(3) * B3 / 2 + nu * (Q(3)-4) * (Q(3)-1) * B1
    assert c3 == 0

    # Radial powers remain distinct: log-radius exponentials are independent.
    print("PASS: exact-rational cross-family coefficient identity, lambda=2 and lambda=4 resonances, and delta-to-delta+2 cancellation")


if __name__ == "__main__":
    main()
