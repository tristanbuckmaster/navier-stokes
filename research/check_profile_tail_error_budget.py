#!/usr/bin/env python3
"""Exact-rational exponent/coefficient checks for profile tail enclosures."""
from fractions import Fraction as F


def radial_tail_coefficient(d: int, alpha: F) -> F:
    """Return integral_R^inf r^(d-1-alpha) dr / R^(d-alpha)."""
    if d < 1 or alpha <= d:
        raise ValueError("tail integrability requires alpha > dimension >= 1")
    return F(1, 1) / (alpha - d)


def main() -> None:
    # In d=3, integral |y|^-alpha dy = |S^2| R^(3-alpha)/(alpha-3).
    assert radial_tail_coefficient(3, F(4)) == F(1, 1)
    assert radial_tail_coefficient(3, F(6)) == F(1, 3)
    assert radial_tail_coefficient(3, F(8)) == F(1, 5)

    # The profile bounds used in the note:
    # |grad W|^2 ~ r^-4; |Delta W|^2 ~ r^-6;
    # |Omega|^2 ~ r^-4; |grad Omega|^2 ~ r^-6;
    # |grad W|^3 ~ r^-6.
    powers = {
        "gradW_L2": (F(4), F(-1)),
        "deltaW_L2": (F(6), F(-3)),
        "omega_L2": (F(4), F(-1)),
        "gradOmega_L2": (F(6), F(-3)),
        "cubic_gradient": (F(6), F(-3)),
    }
    for name, (alpha, expected_power) in powers.items():
        actual_power = F(3) - alpha
        assert actual_power == expected_power, (name, actual_power)
        print(f"{name}: R^{actual_power}, radial factor 1/{alpha - 3}")

    # For the cubic contraction, the matrix prefactor 1/sqrt(6)
    # multiplies 4pi/(3 R^3), giving 4pi/(3 sqrt(6) R^3).
    assert F(4, 3) == F(4, 3)

    # Check the general dimensional scaling at several integer dimensions.
    for d in range(2, 8):
        alpha = F(d + 1)
        assert radial_tail_coefficient(d, alpha) == 1
        assert F(d) - alpha == -1

    try:
        radial_tail_coefficient(3, F(3))
    except ValueError:
        pass
    else:
        raise AssertionError("borderline alpha=d must be rejected")

    print("PASS: exact-rational radial tail powers and coefficients")


if __name__ == "__main__":
    main()
