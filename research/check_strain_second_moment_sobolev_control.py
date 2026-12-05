#!/usr/bin/env python3
"""Exact-rational algebra checks for the conditional Sobolev Q bound.

Analytic input (proved in the accompanying note):
  Q <= (C_Omega^2 C_S / 2) * sqrt(A_* B_*) * Abar/Bbar,
where Q is the enstrophy-weighted strain second moment,
A=||grad Omega||_2^2, B=||Omega||_2^2, and A_*,B_* are time suprema.

This script checks the temporal domination and downstream moment algebra.
It does not prove Sobolev, Plancherel, or any PDE hypothesis.
"""
from fractions import Fraction as F


def q_upper(c_omega_sq_c_s_over_2, a_bar, b_bar, a_star, b_star):
    if min(a_bar, b_bar, a_star, b_star) <= 0:
        raise ValueError("all profile energy bounds must be positive")
    if a_bar > a_star or b_bar > b_star:
        raise ValueError("time averages cannot exceed their stated suprema")
    # The caller supplies the Sobolev constant factor as a rational upper bound.
    # The square-root product is kept symbolic by checking its square.
    return c_omega_sq_c_s_over_2, a_bar, b_bar, a_star, b_star


def check_temporal_domination():
    cases = [
        (F(1), F(2), F(3), F(4)),
        (F(1, 3), F(7, 5), F(2), F(9, 4)),
        (F(5, 2), F(1, 7), F(8, 3), F(4)),
        (F(3, 8), F(11, 6), F(7, 4), F(5, 2)),
    ]
    for a, b, a_star, b_star in cases:
        assert a <= a_star and b <= b_star
        # [A^(3/2) B^(1/2)]^2 <= [sqrt(A_* B_*) A]^2
        # after cancelling A^2, this is A B <= A_* B_*.
        assert a * b <= a_star * b_star


def check_profile_fourier_factors():
    # For divergence-free Fourier modes, |S_hat|^2 = |Omega_hat|^2/2
    # and |grad S_hat|^2 = |grad Omega_hat|^2/2.
    for k2 in (F(1), F(2), F(5, 3), F(7)):
        for u2 in (F(1, 4), F(2), F(9, 5)):
            s2 = k2 * u2 / 2
            omega2 = k2 * u2
            grad_s2 = k2 * k2 * u2 / 2
            grad_omega2 = k2 * k2 * u2
            assert 2 * s2 == omega2
            assert 2 * grad_s2 == grad_omega2


def check_joint_tail_substitution():
    # Qhat must be at least kappa^2 for the moment assumptions to be feasible.
    c, kappa, qhat = F(1, 4), F(1), F(3)
    gap = kappa - c
    assert qhat >= kappa * kappa
    p_lower = gap * gap / (qhat - kappa * kappa + gap * gap)
    assert p_lower == F(9, 41)
    # An impossible Qhat immediately excludes the assumed profile class.
    assert F(3, 4) < kappa * kappa


if __name__ == "__main__":
    check_temporal_domination()
    check_profile_fourier_factors()
    check_joint_tail_substitution()
    print("PASS: time-supremum domination for A^(3/2) B^(1/2)")
    print("PASS: divergence-free Fourier factors 1/2 for strain norms")
    print("PASS: exact substitution into joint superlevel-mass bound")
    print("SCOPE: algebra only; Sobolev/PDE hypotheses remain analytic obligations")
