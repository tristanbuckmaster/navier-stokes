#!/usr/bin/env python3
"""Exact exponent checks for the paper-matched L2 tracking implication."""
from fractions import Fraction as F


def physical_gradient_error_exponent(similarity_error: F) -> F:
    # ||grad_x error||_2 = tau^(-1/4) ||grad_y error||_2
    return similarity_error - F(1, 4)


def main() -> None:
    kappa = F(1, 8)
    assert physical_gradient_error_exponent(kappa) == F(-1, 8)
    # Undoing physical scaling recovers tau^kappa in similarity variables.
    assert physical_gradient_error_exponent(kappa) + F(1, 4) == kappa
    # The reference gradient scales as tau^(-1/4); relative error is tau^kappa.
    assert physical_gradient_error_exponent(kappa) - F(-1, 4) == kappa
    # Squared gradient blow-up rate tau^(-1/2) is integrable in time.
    assert F(-1, 2) > -1
    print("PASS: physical/similarity L2 tracking exponents and dissipation integrability")


if __name__ == "__main__":
    main()
