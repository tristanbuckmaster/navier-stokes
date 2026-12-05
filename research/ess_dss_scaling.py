#!/usr/bin/env python3
"""Exact self-similar norm-scaling exponents for 3D backward DSS flow."""
from __future__ import annotations

import argparse
from fractions import Fraction


def scaling_exponent(q: int | str | Fraction, derivative_order: int = 0) -> Fraction:
    """Return alpha where ||D^k u(t)||_Lq = (T-t)^alpha ||D^k W(s)||_Lq."""
    if isinstance(q, (bool, float)):
        raise ValueError("q must be an exact positive rational, not float/bool")
    q_value = Fraction(q)
    if q_value <= 0:
        raise ValueError("q must be positive")
    if isinstance(derivative_order, bool) or not isinstance(derivative_order, int):
        raise ValueError("derivative_order must be a nonnegative integer")
    if derivative_order < 0:
        raise ValueError("derivative_order must be a nonnegative integer")
    return Fraction(-1, 2) - Fraction(derivative_order, 2) + Fraction(3, 2) / q_value


def default_table() -> list[tuple[str, int, Fraction]]:
    return [
        (q, k, scaling_exponent(q, k))
        for q in ("2", "3", "6")
        for k in (0, 1)
    ]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute exact 3D backward-DSS Lq derivative scaling."
    )
    parser.add_argument("--q", help="positive rational exponent, e.g. 3 or 6/5")
    parser.add_argument("--derivative", type=int, default=0,
                        help="integer derivative order (default: 0)")
    args = parser.parse_args()
    if args.q is not None:
        exponent = scaling_exponent(args.q, args.derivative)
        print(f"q={args.q}, derivative={args.derivative}, tau_exponent={exponent}")
        return 0
    for q, k, exponent in default_table():
        print(f"q={q}, derivative={k}, tau_exponent={exponent}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
