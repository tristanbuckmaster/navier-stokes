#!/usr/bin/env python3
"""Exact exponent bookkeeping for the Theorem 1.1 similarity-H1 conversion.

This checks the scaling identity only; it is not a proof of Theorem 1.1.
"""
from fractions import Fraction


def main() -> None:
    kappa = Fraction(1, 8)
    assert 0 < kappa < Fraction(1, 4)

    # u = tau^(-1/2) U(x / sqrt(tau)):
    # one spatial derivative contributes tau^(-1/2), hence grad_x u
    # scales as tau^(-1). The L2_x Jacobian contributes tau^(3/4).
    gradient_pointwise_exponent = Fraction(-1, 1)
    l2_jacobian_exponent = Fraction(3, 4)
    physical_gradient_l2_exponent = (
        gradient_pointwise_exponent + l2_jacobian_exponent
    )
    assert physical_gradient_l2_exponent == Fraction(-1, 4)

    # The paper gives physical error O(tau^(kappa - 1/4)).
    # Dividing by the physical-to-similarity factor tau^(-1/4)
    # gives similarity error O(tau^kappa).
    physical_error_exponent = kappa + physical_gradient_l2_exponent
    similarity_error_exponent = (
        physical_error_exponent - physical_gradient_l2_exponent
    )
    assert physical_error_exponent == kappa - Fraction(1, 4)
    assert similarity_error_exponent == kappa
    assert similarity_error_exponent > 0
    assert physical_error_exponent < 0

    # The relative error against the profile gradient scale is tau^kappa -> 0.
    print("PASS: physical gradient L2 scale = tau^(-1/4)")
    print("PASS: Theorem 1.1 error scale = tau^(kappa-1/4)")
    print("PASS: similarity homogeneous-H1 error = tau^kappa")
    print("LIMIT: exact profile existence and Theorem 1.1 proof are not checked")


if __name__ == "__main__":
    main()
