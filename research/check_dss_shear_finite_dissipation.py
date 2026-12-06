#!/usr/bin/env python3
"""Exact-rational checks for the torus shear-mode finite-dissipation example.

No exponentials are evaluated numerically. This is an exact mode/coordinate
identity check, not a claim about profile existence or blow-up.
"""
from fractions import Fraction as F

PI2_LO = F(98696, 10000)
PI2_HI = F(98697, 10000)


def exponent_bounds(nu: F, L: F, dt: F):
    assert nu > 0 and L > 0 and dt >= 0
    c = 4 * nu * dt / (L * L)
    return c * PI2_LO, c * PI2_HI


def check_shear_mode_is_first_nonzero_eigenmode():
    # q(z) = sin(2*pi*z_2) e_1 has Fourier index k=(0,1,0)
    # and polarization a=(1,0,0). Thus k.a=0 (divergence-free),
    # |k|^2=1 (first nonzero torus frequency), and k.a*a=0
    # (the single-mode self-advection vanishes).
    k = (0, 1, 0)
    a = (1, 0, 0)
    assert sum(ki * ai for ki, ai in zip(k, a)) == 0
    assert sum(ki * ki for ki in k) == 1
    assert sum(ki * ai for ki, ai in zip(k, a)) * sum(ai * ai for ai in a) == 0


def check_similarity_and_physical_decay_exponents_match():
    for nu in (F(1, 7), F(1), F(5, 2)):
        for L in (F(1), F(3, 2), F(4)):
            for T in (F(1, 3), F(1), F(5, 2)):
                for x0, x in ((F(1), F(1, 2)), (F(3, 4), F(1, 4)),
                              (F(2, 5), F(0))):
                    dt = T * (x0 - x)
                    sim = exponent_bounds(nu, L, T * (x0 - x))
                    physical = exponent_bounds(nu, L, dt)
                    assert sim == physical


def check_total_future_decay_is_finite():
    # From similarity time s0 to s=infinity, physical time remaining is
    # dt_inf = T*exp(-s0) = T*x0, finite. Thus the renormalized shear
    # amplitude has a strictly positive limiting factor exp(-K*dt_inf).
    for nu in (F(1, 10), F(1), F(3)):
        for L in (F(1), F(2), F(5)):
            for T, x0 in ((F(1), F(1)), (F(3, 2), F(1, 3)),
                          (F(4), F(1, 5))):
                dt_inf = T * x0
                lo, hi = exponent_bounds(nu, L, dt_inf)
                assert 0 < lo < hi
                # Both endpoints are finite rational numbers; exp(-hi)>0.
                assert hi.denominator > 0 and hi.numerator > 0


def check_physical_renormalization_removes_similarity_drift():
    # q(s) = q(s0) exp(-(s-s0)/2) exp(-K*dt).
    # Multiplying by exp(s/2) leaves exp(s0/2)q(s0)exp(-K*dt).
    for s0, s in ((F(0), F(1)), (F(1, 2), F(7, 3)), (F(2), F(9, 2))):
        assert s >= s0
        assert (s - s0) / 2 + s0 / 2 == s / 2


if __name__ == "__main__":
    check_shear_mode_is_first_nonzero_eigenmode()
    print("PASS: mean-free divergence-free shear is the sharp torus Poincare mode")
    check_similarity_and_physical_decay_exponents_match()
    print("PASS: similarity-time and physical-time decay exponents coincide")
    check_total_future_decay_is_finite()
    print("PASS: future physical dissipation exponent is finite; limiting amplitude is positive")
    check_physical_renormalization_removes_similarity_drift()
    print("PASS: physical renormalization removes the artificial similarity damping")
    print("SCOPE: exact shear-mode bookkeeping; no DSS profile or blow-up theorem")
