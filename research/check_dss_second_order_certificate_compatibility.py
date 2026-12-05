#!/usr/bin/env python3
"""Exact-rational checks for the second-order DSS certificate inequality.

The analytic proof is in DSS_SECOND_ORDER_CERTIFICATE_COMPATIBILITY.md.
This checker verifies the beta-integral reduction and all rational constants.
"""
from fractions import Fraction


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_beta_integral() -> None:
    # For alpha=5/3:
    # J = B(3-alpha, 3+alpha)
    #   = Gamma(4/3) Gamma(14/3) / Gamma(6)
    #   = (Gamma(1/3)/3) * (880 Gamma(2/3)/81) / 120
    #   = 44*pi/(729*sqrt(3)).
    gamma_14_over_3_rational_factor = Fraction(11, 3) * Fraction(8, 3)
    gamma_14_over_3_rational_factor *= Fraction(5, 3) * Fraction(2, 3)
    require(gamma_14_over_3_rational_factor == Fraction(880, 81),
            "Gamma(14/3) recurrence factor")
    gamma_product_rational_factor = (
        Fraction(1, 3) * gamma_14_over_3_rational_factor
    )
    require(gamma_product_rational_factor == Fraction(880, 243),
            "Gamma(1/3)Gamma(2/3) prefactor")
    # Gamma(1/3)Gamma(2/3)=2*pi/sqrt(3), Gamma(6)=120.
    j_prefactor = Fraction(880, 243) * Fraction(2, 120)
    require(j_prefactor == Fraction(44, 729),
            "J_(5/3) coefficient of pi/sqrt(3)")

    # Beta symmetry exchanges 3-alpha and 3+alpha, so the r^(2+alpha)
    # envelope integral equals the r^(2-alpha) weighted integral.
    require(Fraction(3) - Fraction(5, 3) == Fraction(4, 3),
            "first beta parameter")
    require(Fraction(3) + Fraction(5, 3) == Fraction(14, 3),
            "second beta parameter")


def check_certificate_constant() -> None:
    # X_c^2 = 54*pi^2*nu^(3/2), alpha-1=2/3.
    lhs_pi2_coefficient = Fraction(2, 3) * 54
    require(lhs_pi2_coefficient == 36, "left side coefficient")

    # 16*sqrt(3)*pi*J = (704/729)*pi^2.
    rhs_pi2_coefficient = 16 * 44
    require(Fraction(rhs_pi2_coefficient, 729) == Fraction(704, 729),
            "right side coefficient")

    # Rearrangement gives 36*729/704 = 6561/176.
    final_coefficient = Fraction(36 * 729, 704)
    require(final_coefficient == Fraction(6561, 176),
            "final rational certificate coefficient")

    # Check the equivalent unreduced relation exactly.
    require(Fraction(6561, 176) * Fraction(704, 729) == 36,
            "final inequality rearrangement")


def check() -> None:
    check_beta_integral()
    check_certificate_constant()
    print("PASS: exact beta-integral constant J_(5/3)")
    print("PASS: exact rational coefficient 6561/176")


if __name__ == "__main__":
    check()
