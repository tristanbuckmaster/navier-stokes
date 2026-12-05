#!/usr/bin/env python3
"""Exact-rational checks for the vorticity/Sobolev mixed-moment hierarchy."""
from fractions import Fraction as F
from itertools import product


def hierarchy_exponents(q: F) -> tuple[F, F, F, F]:
    if not F(1) <= q <= F(4):
        raise ValueError("the Sobolev interpolation range is 1 <= q <= 4")
    r = F(12) / (6 - q)
    theta = q / 4
    x_power = 2 - q / 2
    y_power = 3 * q / 2
    assert q / 6 + 2 / r == 1
    assert 1 / r == (1 - theta) / 2 + theta / 6
    return r, theta, x_power, y_power


def sobolev_constant_exponents(q: F) -> tuple[F, F]:
    """C_S^(3q/2) = 2^q * 3^(-3q/4) * pi^(-q); return 2,3 exponents."""
    return q, -3 * q / 4


def shell_power(*factor_powers: int) -> F:
    """Annular power in R^3, including O(R^3) shell volume."""
    return sum((F(p) for p in factor_powers), F(0)) + 3


def main() -> None:
    # Cutoff errors in the polynomial-tail vorticity identity.
    errors = {
        "viscous": (-1, -3, -2),
        "transport": (-1, -1, -4),
        "dilation": (0, -4),
        "stretching": (-2, -4),
    }
    expected = {"viscous": -3, "transport": -3, "dilation": -1, "stretching": -3}
    for name, factors in errors.items():
        assert shell_power(*factors) == expected[name]

    # All endpoint and integer q values, with exact rational exponents.
    expected_rows = {
        F(1): (F(12, 5), F(1, 4), F(3, 2), F(3, 2)),
        F(2): (F(3), F(1, 2), F(1), F(3)),
        F(3): (F(4), F(3, 4), F(1, 2), F(9, 2)),
        F(4): (F(6), F(1), F(0), F(6)),
    }
    for q, expected_row in expected_rows.items():
        assert hierarchy_exponents(q) == expected_row
        assert sobolev_constant_exponents(q) == (q, -3 * q / 4)

    # Exact algebraic checks for reciprocal Sobolev constants at q=1..4.
    # For q=1,3 raise the 3^(3q/4)/2^q factor to the fourth power;
    # for q=2 raise it to the square; q=4 is already rational.
    reciprocal_coefficients = {
        F(1): (F(27, 16), 4),
        F(2): (F(27, 16), 2),
        F(3): (F(19683, 4096), 4),
        F(4): (F(27, 16), 1),
    }
    for q, (target, power) in reciprocal_coefficients.items():
        numerator_exp = 3 * q / 4
        denominator_exp = q
        assert (numerator_exp * power).denominator == 1
        assert (denominator_exp * power).denominator == 1
        numerator = 3 ** int(numerator_exp * power)
        denominator = 2 ** int(denominator_exp * power)
        assert F(numerator, denominator) == target

    # Jensen check on exact finite probability measures for integer q.
    samples = [
        ([F(0), F(1, 2), F(2)], [F(1, 3), F(1, 3), F(1, 3)]),
        ([F(1, 5), F(4, 5), F(7, 5)], [F(1, 2), F(1, 3), F(1, 6)]),
        ([F(0), F(3)], [F(3, 4), F(1, 4)]),
    ]
    for values, weights in samples:
        assert sum(weights) == 1
        mean = sum((v * w for v, w in zip(values, weights)), F(0))
        for q in (1, 2, 3, 4):
            moment = sum((v ** q * w for v, w in zip(values, weights)), F(0))
            assert moment >= mean ** q

    # Temporal concentration obstruction: mean(Y^2) remains 1 while
    # mean(Y^6) diverges like eps^-2 for a unit-area narrow time spike
    # in Y^2. The exact finite-period construction uses values below.
    for n in (2, 4, 8, 16, 32):
        eps = F(1, n)
        y_spike_sq = 1 / eps
        mean_y2 = eps * y_spike_sq
        mean_y6 = eps * y_spike_sq ** 3
        assert mean_y2 == 1
        assert mean_y6 == n * n

    print("PASS: cutoff powers, exact mixed-norm exponents, Sobolev constants, Jensen, and temporal-spike obstruction")


if __name__ == "__main__":
    main()
