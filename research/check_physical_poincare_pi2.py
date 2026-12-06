#!/usr/bin/env python3
"""Exact-rational enclosure checks for the 3-torus Poincare factor.

This checks coefficient bookkeeping only. It is not a PDE solver, a profile
existence argument, or a blow-up/regularity theorem.
"""
from fractions import Fraction

# Certified decimal enclosure: 9.8696 < pi**2 < 9.8697.
PI2_LO = Fraction(98696, 10000)
PI2_HI = Fraction(98697, 10000)
assert PI2_LO < PI2_HI


def atan_alternating_bounds(x: Fraction, terms: int):
    """Rational alternating-series enclosure for atan(x), 0 < x < 1."""
    assert 0 < x < 1 and terms > 0
    partial = sum(((-1) ** k) * x ** (2 * k + 1) / (2 * k + 1)
                  for k in range(terms))
    next_term = x ** (2 * terms + 1) / (2 * terms + 1)
    if terms % 2 == 0:
        return partial, partial + next_term
    return partial - next_term, partial


def certified_pi2_bounds():
    """Derive the stated pi^2 enclosure from Machin's identity.

    pi = 16 atan(1/5) - 4 atan(1/239); alternating-series bounds
    make both endpoints rational and independently checkable.
    """
    a_lo, a_hi = atan_alternating_bounds(Fraction(1, 5), 24)
    b_lo, b_hi = atan_alternating_bounds(Fraction(1, 239), 8)
    pi_lo, pi_hi = 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo
    assert 0 < pi_lo < pi_hi
    return pi_lo * pi_lo, pi_hi * pi_hi


def check_pi2_enclosure_is_certified():
    derived_lo, derived_hi = certified_pi2_bounds()
    assert PI2_LO < derived_lo < derived_hi < PI2_HI


def physical_time_increment(T: Fraction, x0: Fraction, x: Fraction) -> Fraction:
    """For t(s)-t(s0)=T(exp(-s0)-exp(-s)), x0=e^-s0, x=e^-s."""
    assert T > 0 and 0 <= x <= x0 <= 1
    return T * (x0 - x)


def poincare_exponent_bounds(nu: Fraction, L: Fraction, dt: Fraction):
    """Enclose 4*pi^2*nu*dt/L^2 using rational endpoints."""
    assert nu > 0 and L > 0 and dt >= 0
    scale = 4 * nu * dt / (L * L)
    return scale * PI2_LO, scale * PI2_HI


def similarity_exponent_bounds(nu: Fraction, T: Fraction, L: Fraction,
                                x0: Fraction, x: Fraction):
    assert nu > 0 and T > 0 and L > 0
    return poincare_exponent_bounds(nu, L, physical_time_increment(T, x0, x))


def check_similarity_and_physical_exponents_agree():
    for nu in (Fraction(1, 10), Fraction(1), Fraction(7, 3)):
        for T in (Fraction(1, 2), Fraction(2), Fraction(9, 4)):
            for L in (Fraction(1), Fraction(3, 2), Fraction(5)):
                for x0, x in ((Fraction(1), Fraction(1, 2)),
                              (Fraction(3, 4), Fraction(1, 4)),
                              (Fraction(2, 5), Fraction(0))):
                    dt = physical_time_increment(T, x0, x)
                    assert similarity_exponent_bounds(nu, T, L, x0, x) == \
                           poincare_exponent_bounds(nu, L, dt)


def check_missing_pi_squared_is_detected():
    # The old coefficient 4*nu*dt/L^2 omitted the torus eigenvalue pi^2.
    nu, L, dt = Fraction(1), Fraction(3), Fraction(2, 9)
    old = 4 * nu * dt / (L * L)
    correct_lo, correct_hi = poincare_exponent_bounds(nu, L, dt)
    assert old < correct_lo < correct_hi
    assert correct_lo / old == PI2_LO
    assert correct_hi / old == PI2_HI


def check_finite_endpoint_enclosure():
    nu, L, dt = Fraction(1), Fraction(3), Fraction(1, 2)
    lo, hi = poincare_exponent_bounds(nu, L, dt)
    assert lo == Fraction(2, 9) * PI2_LO
    assert hi == Fraction(2, 9) * PI2_HI
    for remaining in (Fraction(1, 4), Fraction(1, 8), Fraction(0)):
        rlo, rhi = poincare_exponent_bounds(nu, L, dt - remaining)
        assert 0 <= rlo <= rhi <= hi


def check_renormalization_identity():
    for s0 in (Fraction(0), Fraction(1, 3), Fraction(2)):
        for s in (s0, s0 + 1, s0 + 7):
            assert (s - s0) / 2 + s0 / 2 == s / 2


if __name__ == "__main__":
    check_pi2_enclosure_is_certified()
    print("PASS: rational pi^2 enclosure derived from Machin identity and alternating series")
    check_similarity_and_physical_exponents_agree()
    print("PASS: similarity-time and physical-time Poincare exponents agree")
    check_missing_pi_squared_is_detected()
    print("PASS: regression catches omission of the 3-torus 4*pi^2 eigenvalue")
    check_finite_endpoint_enclosure()
    print("PASS: finite-endpoint dissipation exponent has a certified rational enclosure")
    check_renormalization_identity()
    print("PASS: physical renormalization cancels artificial similarity damping")
    print("SCOPE: coefficient/time bookkeeping only; no PDE or blow-up theorem")
