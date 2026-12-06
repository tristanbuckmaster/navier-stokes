#!/usr/bin/env python3
"""Exact exponent/scaling regression for DSS moving-annulus residual bounds."""
from fractions import Fraction


def pairing_exponent(beta: Fraction) -> Fraction:
    # ||F||_{L2(A_R)} ~ R^(3/2-beta), ||Psi_R||_2 ~ R^-1/2.
    return Fraction(1, 1) - beta


def relative_signal_exponent(beta: Fraction) -> Fraction:
    # Integrated geometric-time tail divided by signal R0^-1/2.
    return Fraction(3, 2) - beta


def time_integrable(beta: Fraction) -> bool:
    # Integral exp((1-beta)*tau/2) d tau converges iff beta > 1.
    return beta > 1


def negligible_vs_signal(beta: Fraction) -> bool:
    return time_integrable(beta) and relative_signal_exponent(beta) < 0


def main() -> None:
    cases = {
        Fraction(1, 1): (False, Fraction(1, 2), False),
        Fraction(5, 4): (True, Fraction(1, 4), False),
        Fraction(3, 2): (True, Fraction(0), False),
        Fraction(7, 4): (True, Fraction(-1, 4), True),
        Fraction(2, 1): (True, Fraction(-1, 2), True),
    }
    for beta, expected in cases.items():
        got = (time_integrable(beta), relative_signal_exponent(beta),
               negligible_vs_signal(beta))
        assert got == expected, (beta, got, expected)
    # Exact integral coefficient: int_0^inf exp(-(beta-1)t/2) dt = 2/(beta-1).
    assert Fraction(2, 1) / (Fraction(2, 1) - 1) == 2
    assert Fraction(2, 1) / (Fraction(3, 2) - 1) == 4
    assert pairing_exponent(Fraction(2, 1)) == -1
    print("PASS: 5 exact rational exponent cases; beta>1 integrability; beta>3/2 signal gain")


if __name__ == "__main__":
    main()
