#!/usr/bin/env python3
"""Exact-rational tests for optimizing every integer strain-excess moment."""
from fractions import Fraction as F


def hierarchy_bound(nu: F, a: F, b: F, cap: F, q: int) -> F:
    if min(nu, a, b, cap) <= 0:
        raise ValueError("nu, A, B and cap must be positive")
    if type(q) is not int or q < 2:
        raise ValueError("q must be an integer >= 2")
    d = min(nu * a / b, cap)
    return q * nu * a * d ** (q - 1) - (q - 1) * b * d**q


def main() -> None:
    nu, a, b = F(2, 3), F(5, 2), F(7, 4)
    optimum = nu * a / b
    assert optimum == F(20, 21)

    # At or above the optimizer, the exact maximum is (nu*A)^q/B^(q-1).
    for q in range(2, 9):
        expected = (nu * a) ** q / b ** (q - 1)
        assert hierarchy_bound(nu, a, b, optimum, q) == expected
        assert hierarchy_bound(nu, a, b, optimum + F(1, 7), q) == expected

        # Below the optimizer the cap is active, and the expression is exact.
        cap = optimum / 2
        expected_cap = q * nu * a * cap ** (q - 1) - (q - 1) * b * cap**q
        assert hierarchy_bound(nu, a, b, cap, q) == expected_cap
        assert expected_cap > 0

    # The unoptimized expression changes sign at q/(q-1) * nu*A/B.
    # The optimized cap functional stays positive once the cap reaches
    # nu*A/B, because it then selects the interior maximizer instead.
    for q in range(2, 9):
        zero = F(q, q - 1) * optimum
        raw = lambda d: q * nu * a * d ** (q - 1) - (q - 1) * b * d**q
        assert raw(zero) == 0
        assert raw(zero + F(1, 100)) < 0
        assert hierarchy_bound(nu, a, b, zero + F(1, 100), q) > 0

    for args in (
        (F(0), F(1), F(1), F(1), 2),
        (F(1), F(0), F(1), F(1), 2),
        (F(1), F(1), F(0), F(1), 2),
        (F(1), F(1), F(1), F(0), 2),
        (F(1), F(1), F(1), F(1), 1),
        (F(1), F(1), F(1), F(1), True),
    ):
        try:
            hierarchy_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")

    print("PASS: exact optimized hierarchy for integer q=2,...,8")


if __name__ == "__main__":
    main()
