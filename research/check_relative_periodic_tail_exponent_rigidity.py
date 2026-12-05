#!/usr/bin/env python3
"""Exact rational bookkeeping for the relative-periodic tail-rigidity note.

This checks exponent ordering and drift coefficients only. The Floquet norm
argument and asymptotic limits are proved analytically in the accompanying
Markdown note; this script is not a Navier-Stokes solver or profile verifier.
"""
from fractions import Fraction as F


def drift_coefficient(alpha: F) -> F:
    """Coefficient of r**(-alpha) in 1/2 (y.grad + 1)."""
    return (F(1) - alpha) / 2


def diffusion_exponent(alpha: F) -> F:
    return alpha + 2


def quadratic_exponent(alpha: F) -> F:
    return 2 * alpha + 1


def floquet_log_multiplier(alpha: F, period: F) -> F:
    """Log of the relative-periodic norm multiplier over one period."""
    return (alpha - 1) * period / 2


def check_leading_power_rigidity() -> None:
    samples = (F(1, 2), F(3, 4), F(1), F(5, 4), F(3, 2), F(2), F(3))
    for alpha in samples:
        assert diffusion_exponent(alpha) > alpha
        assert quadratic_exponent(alpha) > alpha
        if alpha == 1:
            assert drift_coefficient(alpha) == 0
        else:
            assert drift_coefficient(alpha) != 0

    # For alpha=1, both viscous and quadratic terms first enter at r**(-3).
    assert diffusion_exponent(F(1)) == F(3)
    assert quadratic_exponent(F(1)) == F(3)


def check_subleading_gap() -> None:
    period = F(7, 3)
    for beta in (F(5, 4), F(3, 2), F(2), F(5, 2), F(11, 4)):
        assert F(1) < beta < F(3)
        assert drift_coefficient(beta) < 0
        assert floquet_log_multiplier(beta, period) > 0

    # At beta=3 the drift coefficient is -1 and matches the r**(-3) source.
    assert drift_coefficient(F(3)) == F(-1)
    assert diffusion_exponent(F(1)) == F(3)
    assert quadratic_exponent(F(1)) == F(3)
    assert floquet_log_multiplier(F(3), period) == period


def main() -> None:
    check_leading_power_rigidity()
    check_subleading_gap()
    print("PASS: exact rational tail exponents and drift/Floquet coefficients")
    print("NOTE: asymptotic hypotheses and norm-preserving rotation are analytic assumptions")


if __name__ == "__main__":
    main()
