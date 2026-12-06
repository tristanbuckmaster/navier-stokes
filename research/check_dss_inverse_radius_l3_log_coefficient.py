#!/usr/bin/env python3
"""Exact-rational exponent checks for the 3D inverse-radius L3 tail lemma."""

from fractions import Fraction as F


def leading_radial_power(p: F) -> F:
    """Exponent of r in r^2 * (r^-1)^p."""
    return F(2) - p


def first_error_radial_power(delta: F) -> F:
    """Exponent of r in r^2 * (r^-1)^2 * r^(-1-delta)."""
    return F(-1) - delta


def error_integrable(delta: F) -> bool:
    # Integral from R0 to infinity of r^(-1-delta) converges iff delta>0.
    return delta > 0


def main() -> None:
    assert leading_radial_power(F(3)) == F(-1)
    assert first_error_radial_power(F(1, 4)) == F(-5, 4)
    assert first_error_radial_power(F(1)) == F(-2)
    assert first_error_radial_power(F(7, 3)) == F(-10, 3)
    for delta in (F(1, 100), F(1, 4), F(1), F(7, 3)):
        assert error_integrable(delta)
    assert not error_integrable(F(0))
    assert not error_integrable(F(-1, 4))
    # The p=3 leading term is logarithmic; p>3 is integrable, p<3 is not.
    assert leading_radial_power(F(3)) == -1
    assert leading_radial_power(F(4)) < -1
    assert leading_radial_power(F(2)) > -1
    print("PASS: exact-rational 3D L3 tail and remainder exponent checks")


if __name__ == "__main__":
    main()
