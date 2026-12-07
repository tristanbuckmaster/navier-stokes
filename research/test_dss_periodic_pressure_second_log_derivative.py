#!/usr/bin/env python3
"""Exact-rational regression for the second log-radius derivative bound."""

from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def ratio_sq(ell: int, omega: F) -> F:
    x = F(ell * (ell + 1))
    a2 = 4 * x + 1
    angular_weight_sq = x + 1
    return angular_weight_sq / (a2 + omega * omega)


def main() -> None:
    # Every mode is bounded by the larger of the degree-zero and high-degree endpoints.
    for ell in range(1000):
        for omega in (F(1, 1000), F(1, 7), F(1), F(7), F(100), F(10000)):
            bound = max(F(1) / (1 + omega * omega), F(1, 4))
            require(ratio_sq(ell, omega) <= bound,
                    f"endpoint bound failed at ell={ell}, omega={omega}")

    # The rational function's discrete monotonicity follows the exact derivative sign omega^2-3.
    for omega in (F(1, 10), F(1), F(2), F(3), F(10)):
        for ell in range(999):
            delta = ratio_sq(ell + 1, omega) - ratio_sq(ell, omega)
            sign = omega * omega - 3
            require(delta == 0 if sign == 0 else (delta > 0 if sign > 0 else delta < 0),
                    f"angular monotonicity failed at ell={ell}, omega={omega}")

    # For every integer k, |d^(k+1)Q|/|d^k H| squared is 1/(a^2+omega^2).
    # This checks the cancellation without floating-point square roots.
    for ell in range(100):
        a2 = F((2 * ell + 1) ** 2)
        angular = F(ell * (ell + 1) + 1)
        for omega in (F(1, 10), F(1), F(10)):
            q_multiplier_sq = F(1) / (omega * omega * (a2 + omega * omega))
            for k in range(6):
                derivative_ratio_sq = (
                    omega ** (2 * (k + 1)) * q_multiplier_sq
                    / omega ** (2 * k)
                )
                require(derivative_ratio_sq == F(1) / (a2 + omega * omega),
                        f"time-derivative cancellation failed at ell={ell}, k={k}")
                angular_ratio_sq = angular * derivative_ratio_sq
                bound = max(F(1) / (1 + omega * omega), F(1, 4))
                require(angular_ratio_sq <= bound,
                        f"hierarchy bound failed at ell={ell}, k={k}, omega={omega}")

    # The multiplier decreases with temporal frequency.
    for ell in (0, 1, 10, 100):
        vals = [ratio_sq(ell, F(n)) for n in (10, 100, 1000, 10000)]
        require(vals == sorted(vals, reverse=True),
                f"temporal monotonicity failed at ell={ell}")

    # At fixed ell=0, long periods approach the period-uniform constant 1.
    require(F(99, 100) < ratio_sq(0, F(1, 100)) < 1,
            "long-period sharpness witness failed")

    # The high-degree endpoint tends to 1/4 for any fixed nonzero frequency.
    for omega in (F(1, 10), F(1), F(10)):
        require(abs(ratio_sq(100000, omega) - F(1, 4)) < F(1, 100000),
                f"high-degree endpoint failed at omega={omega}")

    print("PASS: exact-rational angular endpoint and monotonicity bounds")
    print("PASS: exact derivative-hierarchy cancellation for k=0..5")
    print("PASS: fixed-period sharp constant and period-uniform supremum")


if __name__ == "__main__":
    main()
