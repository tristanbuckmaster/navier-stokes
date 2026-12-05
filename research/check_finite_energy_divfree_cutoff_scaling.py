#!/usr/bin/env python3
"""Exact scaling checks for the divergence-free finite-energy cutoff lemma.

This checks powers only; it does not implement or prove the Bogovskii operator.
"""
from fractions import Fraction


def main() -> None:
    # In d=3, |grad W|^2 ~ r^-4, so its radial tail integrates as R^(3-4).
    tail_gradient_sq_power = Fraction(3) - Fraction(4)
    # On the cutoff annulus, |grad chi_R|^2 |W|^2 volume
    # scales as R^-2 * R^-2 * R^3.
    cutoff_annulus_sq_power = Fraction(-2 - 2 + 3)
    # The divergence defect g_R = grad chi_R . W has the same squared norm.
    divergence_defect_sq_power = Fraction(-2 - 2 + 3)
    # Scale-invariant Bogovskii gradient estimate preserves R^-1/2 in norm.
    bogovskii_gradient_sq_power = divergence_defect_sq_power
    # Poincare on B_(3R): ||V_R||_2^2 <= C R^2 ||grad V_R||_2^2.
    correction_l2_sq_power = Fraction(2) + bogovskii_gradient_sq_power
    # |W|^2 ~ r^-2 gives cutoff kinetic-energy growth R^(3-2).
    cutoff_l2_sq_power = Fraction(3) - Fraction(2)

    assert tail_gradient_sq_power == Fraction(-1)
    assert cutoff_annulus_sq_power == Fraction(-1)
    assert divergence_defect_sq_power == Fraction(-1)
    assert bogovskii_gradient_sq_power == Fraction(-1)
    assert correction_l2_sq_power == Fraction(1)
    assert cutoff_l2_sq_power == Fraction(1)

    # Unit-torus gradient norm contributes L^(1/2), while the
    # (T_v - L^2 t)^(-1/4) blow-up factor contributes L^(-1/2).
    torus_gradient_norm_power = Fraction(1, 2) - Fraction(1, 2)
    assert torus_gradient_norm_power == 0

    cutoff_h1_norm_power = tail_gradient_sq_power / 2
    assert cutoff_h1_norm_power == Fraction(-1, 2)

    print("squared H1 cutoff and divergence powers:", tail_gradient_sq_power)
    print("finite-energy cutoff L2 growth power:", cutoff_l2_sq_power)
    print("Bogovskii correction L2 growth power:", correction_l2_sq_power)
    print("H1 cutoff norm rate: R^", cutoff_h1_norm_power)
    print("unit-torus H1 blow-up prefactor power in L:", torus_gradient_norm_power)
    print("PASS: finite-energy cutoff and torus-scaling exponents")


if __name__ == "__main__":
    main()
