#!/usr/bin/env python3
"""Exact backward-DSS vorticity and enstrophy scaling exponents in 3D."""
from __future__ import annotations

import argparse
from fractions import Fraction


def vorticity_scaling_exponent(
    q: int | str | Fraction, derivative_order: int = 0
) -> Fraction:
    """Return alpha for ||D^k omega||_Lq = (T-t)^alpha ||D^k Omega||_Lq."""
    if isinstance(q, (bool, float)):
        raise ValueError("q must be an exact positive rational, not float/bool")
    q_value = Fraction(q)
    if q_value <= 0:
        raise ValueError("q must be positive")
    if isinstance(derivative_order, bool) or not isinstance(derivative_order, int):
        raise ValueError("derivative_order must be a nonnegative integer")
    if derivative_order < 0:
        raise ValueError("derivative_order must be a nonnegative integer")
    return Fraction(-1, 1) - Fraction(derivative_order, 2) + Fraction(3, 2) / q_value


def balance_exponents() -> dict[str, Fraction]:
    omega_l2 = 2 * vorticity_scaling_exponent(2, 0)
    grad_omega_l2 = 2 * vorticity_scaling_exponent(2, 1)
    return {
        "enstrophy": omega_l2,
        "enstrophy_time_derivative": omega_l2 - 1,
        "viscous_enstrophy_dissipation": grad_omega_l2,
        "vortex_stretching_integral": Fraction(-3, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute exact 3D backward-DSS vorticity scaling."
    )
    parser.add_argument("--q", help="positive rational exponent, e.g. 2 or 6/5")
    parser.add_argument("--derivative", type=int, default=0)
    args = parser.parse_args()
    if args.q is not None:
        exponent = vorticity_scaling_exponent(args.q, args.derivative)
        print(f"q={args.q}, derivative={args.derivative}, tau_exponent={exponent}")
        return 0
    for name, exponent in balance_exponents().items():
        print(f"{name}: tau_exponent={exponent}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
