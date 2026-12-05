#!/usr/bin/env python3
"""Exact-rational regression checks for the Sobolev strain-moment closure."""
from fractions import Fraction as F
from itertools import product


def tracefree_lambda_square_bound(eigenvalues: tuple[F, F, F]) -> bool:
    if sum(eigenvalues, F(0)) != 0:
        raise ValueError("eigenvalues must be trace-free")
    lam = max(eigenvalues)
    norm_sq = sum((x * x for x in eigenvalues), F(0))
    return max(lam, F(0)) ** 2 <= F(2, 3) * norm_sq


def symmetric_skew_product_bound(s: F, k: F) -> bool:
    if s < 0 or k < 0:
        raise ValueError("squared norms must be nonnegative")
    return F(4, 3) * s * k <= F(1, 3) * (s + k) ** 2


def cap_free_threshold_second_moment(
    y_values: tuple[F, ...], weights: tuple[F, ...], delta: F
) -> bool:
    """Check ∫ y_+² >= 2 delta ∫y - delta² ∫1 for a finite measure."""
    if len(y_values) != len(weights) or delta < 0:
        raise ValueError("incompatible finite measure or negative cutoff")
    if any(w < 0 for w in weights):
        raise ValueError("measure weights must be nonnegative")
    second = sum((w * max(y, F(0)) ** 2 for y, w in zip(y_values, weights)), F(0))
    first = sum((w * y for y, w in zip(y_values, weights)), F(0))
    mass = sum(weights, F(0))
    return second >= 2 * delta * first - delta * delta * mass


def l4_interpolation_exponents() -> tuple[F, F]:
    """Return a,b for ||f||_4 <= ||f||_2^a ||f||_6^b."""
    return F(1, 4), F(3, 4)


def main() -> None:
    # Exhaust every integer trace-free eigenvalue triple in a bounded box.
    triples = 0
    for a, b, c in product(range(-12, 13), repeat=3):
        if a + b + c == 0:
            assert tracefree_lambda_square_bound((F(a), F(b), F(c)))
            triples += 1
    assert triples > 100

    # Include non-integral rational spectra and the sharp trace-free pattern.
    for lam in (F(1, 7), F(1, 2), F(1), F(5, 3), F(7, 4)):
        assert tracefree_lambda_square_bound((lam, -lam / 2, -lam / 2))
    assert tracefree_lambda_square_bound((F(0), F(1), F(-1)))

    # The scalar product inequality is sharp at s=k; test a rational grid.
    values = [F(i, 7) for i in range(0, 29)]
    for s, k in product(values, repeat=2):
        assert symmetric_skew_product_bound(s, k)
    assert F(4, 3) * 1 * 1 == F(1, 3) * (1 + 1) ** 2

    # Test the cap-free threshold integration for mixed-sign profiles.
    samples = (
        ((F(-3), F(-1, 2), F(1, 3), F(2)), (F(1), F(2), F(3), F(1))),
        ((F(-2, 5), F(1, 4), F(3, 2)), (F(2, 3), F(5, 4), F(7, 5))),
        ((F(0), F(1), F(4)), (F(1), F(1), F(1))),
    )
    for ys, ws in samples:
        first = sum((y * w for y, w in zip(ys, ws)), F(0))
        mass = sum(ws, F(0))
        if first > 0:
            delta_star = first / mass
            assert cap_free_threshold_second_moment(ys, ws, delta_star)
            lhs = sum((w * max(y, F(0)) ** 2 for y, w in zip(ys, ws)), F(0))
            assert lhs >= first * first / mass

    a, b = l4_interpolation_exponents()
    assert a == F(1, 4) and b == F(3, 4)
    assert a + b == 1
    assert a / 2 + b / 6 == F(1, 4)

    # C_S^3/3 = 4/(9 sqrt(3) pi^2); check its algebraic factor exactly.
    assert F(4, 9) ** 2 / 3 == F(16, 243)
    print(
        "PASS: trace-free spectra, symmetric/skew grid, cap-free threshold "
        "integration, and L4 interpolation exponents"
    )


if __name__ == "__main__":
    main()
