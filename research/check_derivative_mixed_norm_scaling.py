#!/usr/bin/env python3
"""Exact-rational regression checks for derivative mixed-norm similarity scaling.

The calculation is conditional on a profile W having the stated spatial
L^p derivative bounds. It does not construct a profile or prove blow-up.
"""
from fractions import Fraction
from typing import Optional

def derivative_time_exponent(d: int, k: int, p: Optional[Fraction]) -> Fraction:
    """Return a where ||D^k u(t)||_p scales like (T-t)^(-a).

    p=None denotes infinity. For u=(T-t)^(-1/2) W(s,x/sqrt(T-t)),
    a=(k+1)/2-d/(2p).
    """
    if d < 1 or k < 0:
        raise ValueError("dimension must be positive and derivative order nonnegative")
    if p is not None and p < 1:
        raise ValueError("spatial exponent p must be at least 1 (or None for infinity)")
    inv_p = Fraction(0) if p is None else 1 / p
    return Fraction(k + 1, 2) - Fraction(d, 2) * inv_p

def terminal_integral_status(d: int, k: int, p: Optional[Fraction], q: Fraction) -> str:
    """Classify integral ||D^k u||_p^q dt near T, assuming profile norms
    are bounded above and below by positive constants.
    """
    if q <= 0:
        raise ValueError("time exponent q must be positive")
    power = q * derivative_time_exponent(d, k, p)
    if power < 1:
        return "finite"
    if power == 1:
        return "log-divergent"
    return "power-divergent"

def main() -> None:
    assert derivative_time_exponent(3, 0, Fraction(6)) == Fraction(1, 4)
    assert terminal_integral_status(3, 0, Fraction(6), Fraction(4)) == "log-divergent"
    assert terminal_integral_status(3, 0, Fraction(3), Fraction(10**6)) == "finite"
    assert derivative_time_exponent(3, 1, Fraction(3)) == Fraction(1, 2)
    assert terminal_integral_status(3, 1, Fraction(3), Fraction(2)) == "log-divergent"
    assert terminal_integral_status(3, 1, Fraction(2), Fraction(4)) == "log-divergent"
    assert derivative_time_exponent(3, 2, None) == Fraction(3, 2)
    assert terminal_integral_status(3, 2, None, Fraction(2, 3)) == "log-divergent"
    assert terminal_integral_status(3, 2, None, Fraction(1)) == "power-divergent"
    assert derivative_time_exponent(4, 1, Fraction(4)) == Fraction(1, 2)
    assert terminal_integral_status(4, 1, Fraction(4), Fraction(2)) == "log-divergent"
    assert derivative_time_exponent(3, 0, Fraction(2)) == Fraction(-1, 4)
    assert terminal_integral_status(3, 0, Fraction(2), Fraction(100)) == "finite"
    assert derivative_time_exponent(3, 0, Fraction(1)) == Fraction(-1)
    for invalid_p in (Fraction(0), Fraction(1, 2), Fraction(-1)):
        try:
            derivative_time_exponent(3, 0, invalid_p)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid spatial exponent accepted: p={invalid_p}")
    print("PASS: exact-rational derivative mixed-norm scaling checks")

if __name__ == "__main__":
    main()
