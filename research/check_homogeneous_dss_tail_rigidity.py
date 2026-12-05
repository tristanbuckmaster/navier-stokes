#!/usr/bin/env python3
"""Exact-rational coefficient checks for homogeneous DSS tail rigidity."""

from fractions import Fraction as F


def drift_coefficient(alpha: F) -> F:
    """Coefficient of A in the leading profile equation."""
    return (F(1) - alpha) / 2


def amplitude_growth_rate(alpha: F) -> F:
    """A_s = growth_rate(alpha) * A."""
    return -drift_coefficient(alpha)


def divergence_radial_coefficient(dimension: int, alpha: F) -> F:
    if dimension < 2:
        raise ValueError("dimension must be at least two")
    return F(dimension - 1) - alpha


def check_orthogonal_matrix(matrix: tuple[tuple[F, ...], ...]) -> None:
    dimension = len(matrix)
    if dimension == 0 or any(len(row) != dimension for row in matrix):
        raise ValueError("matrix must be nonempty and square")
    for i in range(dimension):
        for j in range(dimension):
            inner = sum(matrix[k][i] * matrix[k][j] for k in range(dimension))
            expected = F(1 if i == j else 0)
            assert inner == expected, (i, j, inner, expected)


def main() -> None:
    cases = [
        # dimension, alpha, amplitude growth, radial divergence coefficient
        (2, F(1, 2), F(-1, 4), F(1, 2)),
        (3, F(1, 2), F(-1, 4), F(3, 2)),
        (3, F(1), F(0), F(1)),
        (3, F(3, 2), F(1, 4), F(1, 2)),
        (3, F(2), F(1, 2), F(0)),
        (4, F(1), F(0), F(2)),
        (5, F(3, 2), F(1, 4), F(5, 2)),
    ]
    for dimension, alpha, expected_growth, expected_divergence in cases:
        growth = amplitude_growth_rate(alpha)
        divergence = divergence_radial_coefficient(dimension, alpha)
        assert growth == expected_growth, (dimension, alpha, growth)
        assert divergence == expected_divergence, (
            dimension, alpha, divergence
        )
        assert growth == 0 if alpha == 1 else growth != 0
        print(
            f"d={dimension}, alpha={alpha}: "
            f"A-growth={growth}, radial-divergence={divergence}"
        )

    # A 90-degree rotation about the z-axis is an exact orthogonal map.
    quarter_turn = (
        (F(0), F(-1), F(0)),
        (F(1), F(0), F(0)),
        (F(0), F(0), F(1)),
    )
    check_orthogonal_matrix(quarter_turn)
    vectors = (
        (F(1), F(2), F(3)),
        (F(-2), F(0), F(5)),
    )
    for vector in vectors:
        transformed = tuple(
            sum(quarter_turn[i][j] * vector[j] for j in range(3))
            for i in range(3)
        )
        assert sum(x * x for x in transformed) == sum(
            x * x for x in vector
        )

    assert amplitude_growth_rate(F(1)) == 0
    print("PASS: homogeneous DSS tail coefficients and orthogonal invariance")


if __name__ == "__main__":
    main()
