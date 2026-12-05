#!/usr/bin/env python3
"""Exact-rational checks for representative orders in the real moment hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(nu_a: F, b: F, q: F, delta: F) -> F:
    """q(q+1) times the integrated threshold lower bound."""
    if min(nu_a, b, q, delta) <= 0:
        raise ValueError("nu*A, B, q, and delta must be positive")
    return (q + 1) * nu_a * delta**q - q * b * delta ** (q + 1)


def sobolev_exponents(q: F) -> tuple[F, F, F]:
    """Return p, the X exponent, and the Y exponent in the L2-L6 closure."""
    if not (0 < q <= 3):
        raise ValueError("the L2-L6 closure requires 0 < q <= 3")
    p = q + 3
    return p, (3 - q) / 2, 3 * (q + 1) / 2


def main() -> None:
    orders = (F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(3))
    for q in orders:
        # For fractional q, choose nu*A = B so the exact optimizer delta is 1;
        # Fraction**Fraction otherwise converts to float and cannot support
        # an exact-equality assertion. Integer orders also test varied scales.
        cases = ((F(1), F(1)),) if q.denominator != 1 else (
            (F(1), F(1)), (F(3, 2), F(2, 3)), (F(7, 5), F(11, 7))
        )
        for nu_a, b in cases:
            delta = nu_a / b
            best = moment_lower_bound(nu_a, b, q, delta)
            target = nu_a if q.denominator != 1 else nu_a ** (q + 1) / b**q
            assert best == target, (q, nu_a, b, best, target)
            if q.denominator == 1:
                for factor in (F(1, 2), F(3, 4), F(5, 4), F(2)):
                    assert moment_lower_bound(nu_a, b, q, delta * factor) <= target

        p, x_exp, y_exp = sobolev_exponents(q)
        assert x_exp >= 0 and y_exp > 0
        assert x_exp + y_exp == p
        assert x_exp / 2 + y_exp / 6 == 1

    # q=2 recovers the cubic closure exponents 1/2 and 9/2.
    assert sobolev_exponents(F(2))[1:] == (F(1, 2), F(9, 2))
    # q=3 is the L6 endpoint; no X_* factor remains.
    assert sobolev_exponents(F(3))[1:] == (F(0), F(6))
    print("PASS: real-order optimizer and Sobolev exponent identities")


if __name__ == "__main__":
    main()
