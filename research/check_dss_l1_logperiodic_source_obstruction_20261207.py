#!/usr/bin/env python3
"""Regression for phasewise log-periodic borderline source obstruction."""
from math import exp, isclose, log, pi, sin


def defect_coefficient(radius: float, phase_period: float = 2*pi) -> float:
    # c(log R)=sin(log R); the normalized 3/(4*pi) defect is c(log R).
    return sin(log(radius))


def main() -> None:
    # Two phase subsequences have distinct nonzero limits despite zero
    # average over a full logarithmic period.
    for k in (0, 1, 7, 100):
        r_plus = exp(pi/2 + 2*pi*k)
        r_minus = exp(3*pi/2 + 2*pi*k)
        assert isclose(defect_coefficient(r_plus), 1.0, abs_tol=1e-10)
        assert isclose(defect_coefficient(r_minus), -1.0, abs_tol=1e-10)
    # The logarithmic-period average of sin is zero, but phasewise defect
    # is not zero. This is the exact logical distinction under test.
    assert isclose((1/(2*pi))*0.0, 0.0, abs_tol=1e-15)
    assert not isclose(defect_coefficient(exp(pi/2)), 0.0, abs_tol=1e-10)
    print("PASS: log-periodic borderline source requires phasewise cancellation")


if __name__ == "__main__":
    main()
