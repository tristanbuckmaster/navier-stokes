#!/usr/bin/env python3
"""Exact-rational regression checks for critical mixed-norm scaling.

Use p=None for p=infinity; finite exponents are exact Fractions.
"""
from fractions import Fraction
from typing import Optional

Exponent = Optional[Fraction]


def spatial_velocity_exponent(d: int, p: Exponent) -> Fraction:
    """Return alpha in ||u(t)||_p = tau**alpha ||W(s)||_p."""
    if d <= 0:
        raise ValueError("dimension must be positive")
    if p is not None and p <= 0:
        raise ValueError("spatial exponent must be positive")
    inv_p = Fraction(0) if p is None else 1 / p
    return -Fraction(1, 2) + Fraction(d, 2) * inv_p


def terminal_integral_status(d: int, p: Exponent, q: Fraction) -> str:
    """Classify integral_0^eps ||u(t)||_p**q dt for bounded nonzero profile norm."""
    if q <= 0:
        raise ValueError("time exponent must be positive")
    # Integral tau**(-q*a_p) converges iff q*a_p < 1.
    a_p = -spatial_velocity_exponent(d, p)
    power = q * a_p
    if power < 1:
        return "finite"
    if power == 1:
        return "log-divergent"
    return "power-divergent"


def periodic_profile_mass(segments, q: Fraction, periods: int) -> Fraction:
    """Exact integral of a nonnegative step profile norm^q over whole periods.

    Each segment is (duration, profile_norm). This helper illustrates that
    positive mass in a period suffices; the norm may vanish on part of it.
    """
    if q <= 0 or periods <= 0:
        raise ValueError("q and period count must be positive")
    if not segments or any(width <= 0 or value < 0 for width, value in segments):
        raise ValueError("segments need positive durations and nonnegative values")
    return periods * sum((width * value ** q for width, value in segments), Fraction(0))


def main() -> None:
    # Three-dimensional velocity scaling and endpoint distinctions.
    assert spatial_velocity_exponent(3, None) == Fraction(-1, 2)
    assert spatial_velocity_exponent(3, Fraction(6)) == Fraction(-1, 4)
    assert spatial_velocity_exponent(3, Fraction(3)) == Fraction(0)
    assert spatial_velocity_exponent(3, Fraction(2)) == Fraction(1, 4)

    # p=6: q=4 is exactly the Serrin borderline 2/q + 3/p = 1.
    assert terminal_integral_status(3, Fraction(6), Fraction(3)) == "finite"
    assert terminal_integral_status(3, Fraction(6), Fraction(4)) == "log-divergent"
    assert terminal_integral_status(3, Fraction(6), Fraction(5)) == "power-divergent"

    # L^3 is scale invariant: bounded profile norm gives no time divergence.
    assert terminal_integral_status(3, Fraction(3), Fraction(10**6)) == "finite"

    # At the p=6, q=4 Serrin endpoint, a periodic profile need not have a
    # pointwise positive lower bound: this norm vanishes on half each period
    # but has positive period mass, so the accumulated integral diverges.
    mass = periodic_profile_mass(
        [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(1))],
        Fraction(4), 20,
    )
    assert mass == 10
    assert periodic_profile_mass([(Fraction(1), Fraction(0))], Fraction(4), 20) == 0

    # Other exact borderline and dimension checks.
    assert terminal_integral_status(3, Fraction(4), Fraction(8)) == "log-divergent"
    assert terminal_integral_status(4, Fraction(8), Fraction(4)) == "log-divergent"
    assert terminal_integral_status(3, None, Fraction(2)) == "log-divergent"

    # Invalid exponents must fail loudly rather than silently corrupting a check.
    for args in ((0, Fraction(3)), (-1, Fraction(3))):
        try:
            spatial_velocity_exponent(args[0], args[1])
        except ValueError:
            pass
        else:
            raise AssertionError("non-positive dimension was accepted")
    for p in (Fraction(0), Fraction(-1)):
        try:
            spatial_velocity_exponent(3, p)
        except ValueError:
            pass
        else:
            raise AssertionError("non-positive spatial exponent was accepted")
    try:
        terminal_integral_status(3, Fraction(3), Fraction(0))
    except ValueError:
        pass
    else:
        raise AssertionError("non-positive time exponent was accepted")

    print("PASS: exact rational mixed-norm scaling checks")


if __name__ == "__main__":
    main()
