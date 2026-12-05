#!/usr/bin/env python3
"""Check the near-rho=1/3 asymptotic of the necessary gradient cap."""
from math import isclose
from check_invert_gradient_cap_obstruction import minimum_cap


def main() -> None:
    c = 0.25
    target = 4.0 / 3.0
    previous = 0.0
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        rho = 1.0 / 3.0 - eps
        qmin = minimum_cap(c, rho)
        scaled = qmin * eps * eps / (c * c)
        assert scaled < target
        assert scaled > previous
        previous = scaled
    assert abs(previous - target) / target < 1e-4
    assert isclose(previous, target, rel_tol=1e-4)
    print("PASS: Q_min*(1/3-rho)^2/c^2 -> 4/3 from below")


if __name__ == "__main__":
    main()
