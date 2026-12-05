#!/usr/bin/env python3
"""Exact-rational checks for the real-order strain-excess hierarchy.

Fraction**Fraction is intentionally avoided: Python converts nonintegral
rational powers to binary floats. Fractional orders are checked through the
exact derivative-sign and normalized-optimizer factors instead.
"""
from fractions import Fraction as F


def moment_lower_bound_integer(nu_a: F, b: F, q: int, delta: F) -> F:
    """Moment lower bound with m=q+1, for integer q>=1."""
    if nu_a <= 0 or b <= 0 or delta <= 0 or type(q) is not int or q < 1:
        raise ValueError("positive nu*A, B, delta and integer q>=1 required")
    return (q + 1) * nu_a * delta**q - q * b * delta ** (q + 1)


def sobolev_exponents(q: F) -> tuple[F, F, F]:
    """q=m-1 in (0,3]; return p and powers of X_* and Y_*."""
    if not (0 < q <= 3):
        raise ValueError("the Sobolev closure requires 0 < q <= 3")
    p = q + 3
    return p, (3 - q) / 2, 3 * (q + 1) / 2


def optimizer_derivative_sign_factor(q: F, relative_delta: F) -> F:
    """Sign of d/d(delta) lower bound; omitted prefactor is strictly positive."""
    if q <= 0 or relative_delta <= 0:
        raise ValueError("q and relative delta must be positive")
    return 1 - relative_delta


def normalized_optimizer_factor(q: F) -> F:
    """Value at delta=nu*A/B divided by (nu*A)^(q+1)/B^q."""
    if q <= 0:
        raise ValueError("q must be positive")
    return (q + 1) - q


def endpoint_envelope(kappa: F, rho: F) -> F:
    if kappa <= 0 or rho <= 0:
        raise ValueError("kappa and rho must be positive")
    return kappa * max(rho, rho**4)


def main() -> None:
    # Exact integer-order optimizer and global maximum samples.
    for q in (1, 2, 3):
        for nu_a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                        (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
            delta = nu_a / b
            target = nu_a ** (q + 1) / b**q
            assert moment_lower_bound_integer(nu_a, b, q, delta) == target
            for factor in (F(1, 2), F(3, 4), F(5, 4), F(2)):
                assert moment_lower_bound_integer(
                    nu_a, b, q, delta * factor
                ) <= target

    # Real orders q=m-1 in (0,3], including the formerly float-sensitive cases.
    for q in (F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(3)):
        p, x_exp, y_exp = sobolev_exponents(q)
        assert p == q + 3
        assert x_exp >= 0 and y_exp > 0
        assert x_exp + y_exp == p
        assert x_exp / 2 + y_exp / 6 == 1
        assert normalized_optimizer_factor(q) == 1
        assert optimizer_derivative_sign_factor(q, F(1, 2)) > 0
        assert optimizer_derivative_sign_factor(q, F(1)) == 0
        assert optimizer_derivative_sign_factor(q, F(2)) < 0

    # The continuous-order envelope is the m->1+ endpoint for rho<1
    # and the m=4 endpoint for rho>1.
    for kappa in (F(1, 3), F(2), F(7, 5)):
        for rho in (F(1, 4), F(3, 4), F(1), F(5, 4), F(3)):
            expected = kappa * (rho if rho <= 1 else rho**4)
            assert endpoint_envelope(kappa, rho) == expected

    # Domain checks: m=1 is excluded; m=4 is included.
    for q in (F(0), F(-1, 2), F(31, 10)):
        try:
            sobolev_exponents(q)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid real moment order accepted")

    print("PASS: real-order hierarchy, exact optimizer, Sobolev exponents, endpoint reduction")


if __name__ == "__main__":
    main()
