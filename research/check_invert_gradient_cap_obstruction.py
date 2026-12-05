#!/usr/bin/env python3
"""Invert the necessary normalized strain-excess gradient-cap inequality."""
from math import isclose, sqrt


def alpha(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    gap = 2.0 * q - 3.0 * c * c
    return 2.0 * (d + 3.0 * c) * gap ** 3 / (q * q * (d + 9.0 * c) ** 3)


def minimum_cap(c: float, rho: float):
    """Return the unique Q with alpha(c,Q)=rho, or None if rho>=1/3."""
    if not (c > 0.0):
        raise ValueError("c must be positive")
    if not (rho > 0.0):
        raise ValueError("rho must be positive")
    if rho >= 1.0 / 3.0:
        return None

    lo = 1.5 * c * c
    hi = max(3.0 * c * c, 1.0)
    while alpha(hi, c) < rho:
        hi *= 2.0
        if hi > 1e300:
            raise OverflowError("required cap exceeds floating-point search range")

    for _ in range(256):
        mid = lo + (hi - lo) / 2.0
        if mid == lo or mid == hi:
            break
        if alpha(mid, c) < rho:
            lo = mid
        else:
            hi = mid
    return hi


def main() -> None:
    c = 0.25
    cutoff = 1.5 * c * c
    assert isclose(cutoff, 3.0 / 32.0, rel_tol=0.0, abs_tol=1e-16)
    assert alpha(cutoff, c) == 0.0
    assert minimum_cap(c, 1.0 / 3.0) is None
    assert minimum_cap(c, 0.34) is None

    # Strict monotonicity above the activation threshold.
    previous = 0.0
    for i in range(1, 5001):
        q = cutoff * (1.0 + i / 100.0)
        current = alpha(q, c)
        assert current > previous
        assert current < 1.0 / 3.0
        previous = current

    for rho in (1e-5, 1e-3, 0.01, 0.1, 0.25, 0.32):
        qmin = minimum_cap(c, rho)
        assert qmin is not None and qmin > cutoff
        assert isclose(alpha(qmin, c), rho, rel_tol=2e-12, abs_tol=2e-14)
        # The root is the first point at which the necessary coefficient is met.
        qbelow = qmin - max(1e-10, qmin * 1e-10)
        assert alpha(qbelow, c) <= rho

    print("PASS: cutoff, strict monotonicity, unique inversion, and "
          "rho>=1/3 impossibility branch")


if __name__ == "__main__":
    main()
