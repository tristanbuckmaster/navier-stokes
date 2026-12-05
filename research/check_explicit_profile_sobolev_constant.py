#!/usr/bin/env python3
"""High-precision sanity check for the explicit Sobolev/profile threshold.

The proof is analytic in AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md.
This script checks the closed-form constant numerically; it is not a proof
of the Sobolev inequality or of any Navier–Stokes profile.
"""
from decimal import Decimal, getcontext

getcontext().prec = 75
PI = Decimal(
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286"
)
TOL = Decimal("1e-68")


def rational_power(value: Decimal, numerator: int, denominator: int) -> Decimal:
    return (value.ln() * Decimal(numerator) / Decimal(denominator)).exp()


def main() -> None:
    two = Decimal(2)
    three = Decimal(3)
    four = Decimal(4)
    six = Decimal(6)

    sobolev = rational_power(two, 2, 3) / (
        three.sqrt() * rational_power(PI, 2, 3)
    )
    sobolev_three_halves = rational_power(sobolev, 3, 2)
    gamma_form = two / (rational_power(three, 3, 4) * PI)
    assert abs(sobolev_three_halves - gamma_form) < TOL

    threshold_prefactor = (
        six.sqrt()
        / sobolev_three_halves
        * rational_power(four / three, 3, 4)
    )
    explicit_prefactor = two * three.sqrt() * PI
    assert abs(threshold_prefactor - explicit_prefactor) < TOL

    for viscosity in (Decimal("0.25"), Decimal(1), Decimal(4)):
        general = threshold_prefactor * rational_power(viscosity, 3, 4)
        explicit = explicit_prefactor * rational_power(viscosity, 3, 4)
        assert abs(general - explicit) < TOL

    print("PASS: Talenti Sobolev constant and C_GN^3 simplification")
    print("PASS: sharp-matrix profile threshold simplifies to 2*sqrt(3)*pi*nu^(3/4)")
    print(f"unit-viscosity threshold = {explicit_prefactor}")


if __name__ == "__main__":
    main()
