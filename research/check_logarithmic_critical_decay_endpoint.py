#!/usr/bin/env python3
"""Exact-rational checks for the logarithmic critical-decay endpoint."""
from fractions import Fraction


def enstrophy_log_integrable(beta: Fraction) -> bool:
    """Integral dr/[r (log r)^(2 beta)] converges iff beta > 1/2."""
    return 2 * beta > 1


def leading_cutoff_log_exponent(beta: Fraction) -> Fraction:
    """Endpoint cutoff error is O((log R)^(-2 beta))."""
    return -2 * beta


def nonlinear_cutoff_power(dimension: int) -> Fraction:
    """At alpha=(d-2)/2, nonlinear/pressure errors have power R^(-d/2)."""
    return Fraction(-dimension, 2)


def main() -> None:
    assert enstrophy_log_integrable(Fraction(3, 4))
    assert enstrophy_log_integrable(Fraction(1))
    assert not enstrophy_log_integrable(Fraction(1, 2))
    assert not enstrophy_log_integrable(Fraction(1, 4))
    assert not enstrophy_log_integrable(Fraction(0))

    # Boundary flux vanishes for beta>0, even before enstrophy integrability.
    assert leading_cutoff_log_exponent(Fraction(1, 4)) == Fraction(-1, 2)
    assert leading_cutoff_log_exponent(Fraction(1, 2)) == -1
    assert leading_cutoff_log_exponent(Fraction(0)) == 0
    assert leading_cutoff_log_exponent(Fraction(-1, 4)) == Fraction(1, 2)

    for d in range(3, 10):
        assert nonlinear_cutoff_power(d) < 0
        print(
            f"d={d}: alpha={(d - 2)}/2, "
            f"nonlinear/pressure cutoff power={nonlinear_cutoff_power(d)}"
        )

    print("PASS: exact-rational logarithmic endpoint checks")


if __name__ == "__main__":
    main()
