#!/usr/bin/env python3
"""Dependency-free regression for binary64 aliasing in certificate equality."""
from decimal import Decimal


def main():
    # These are distinct far beyond binary64 precision but collapse to the
    # same Python float. Any interval equality implemented by float()
    # therefore cannot certify exact equality of 128-bit endpoints.
    left = Decimal("1.000000000000000000000000000000000001")
    right = Decimal("1.000000000000000000000000000000000002")
    if left == right:
        raise RuntimeError("Decimal witness unexpectedly equal")
    if float(left) != float(right):
        raise RuntimeError("expected binary64 aliasing witness")
    print("PASS: distinct high-precision endpoints alias under binary64")
    print("AUDIT: float-projected interval equality is not a rigorous 128-bit equality test")


if __name__ == "__main__":
    main()
