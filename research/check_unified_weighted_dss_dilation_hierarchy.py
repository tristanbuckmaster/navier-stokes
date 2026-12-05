#!/usr/bin/env python3
"""Exact-rational checks for the unified weighted DSS dilation hierarchy.

The continuum integration-by-parts identity and weighted A2 theorem are proved
in UNIFIED_WEIGHTED_DSS_DILATION_HIERARCHY.md. This checker validates only the
coefficient formulas, scale exponents, and O(d) norm-invariance examples.
"""
from fractions import Fraction


def gap(dimension: int, alpha: Fraction, derivative_order: int) -> Fraction:
    """Symmetric part of dilation on the weighted derivative space."""
    return Fraction(2 * derivative_order + 2 - dimension, 4) + alpha / 4


def base_exponent(dimension: int, alpha: Fraction,
                  amplitude_exponent: Fraction,
                  derivative_order: int) -> Fraction:
    """Exponent of ||L^-beta Phi(./L)||_{H^m(|y|^-alpha)}."""
    return (Fraction(dimension, 2) - alpha / 2
            - amplitude_exponent - derivative_order)


def viscosity_exponent(dimension: int, alpha: Fraction,
                       amplitude_exponent: Fraction,
                       derivative_order: int) -> Fraction:
    return base_exponent(dimension, alpha, amplitude_exponent,
                         derivative_order + 2)


def nonlinear_exponent(dimension: int, alpha: Fraction,
                       amplitude_exponent: Fraction,
                       derivative_order: int) -> Fraction:
    return (Fraction(dimension, 2) - alpha / 2
            - 2 * amplitude_exponent - 1 - derivative_order)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right)))
         for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def determinant3(matrix):
    a, b, c = matrix
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def matvec(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in range(3))
            for i in range(3)]


def norm2(vector):
    return sum(value * value for value in vector)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_coefficients_and_scaling() -> None:
    # For alpha=d-1/2, the 1/r-tail weight is A2 and c>0 for all m>=0.
    for dimension in range(2, 9):
        alpha = Fraction(2 * dimension - 1, 2)
        require(Fraction(1) < alpha < dimension,
                f"tail/A2 alpha range failed in d={dimension}")
        require(alpha > dimension - 2,
                f"weighted velocity integrability failed in d={dimension}")
        for m in range(0, 9):
            require(gap(dimension, alpha, m) > 0,
                    f"weighted gap not positive d={dimension}, m={m}")

    # The unweighted special case recovers the positive H^m gaps.
    require(gap(3, Fraction(0), 1) == Fraction(1, 4), "3D unweighted H1")
    require(gap(3, Fraction(0), 2) == Fraction(3, 4), "3D unweighted H2")
    require(gap(3, Fraction(2), 0) == Fraction(1, 4), "3D weighted H0")
    require(gap(3, Fraction(2), 1) == Fraction(3, 4), "3D weighted H1")
    require(gap(3, Fraction(2), 2) == Fraction(5, 4), "3D weighted H2")
    require(gap(3, Fraction(2), 1) == Fraction(3, 4),
            "3D pressure-free vorticity drift coefficient")

    for dimension in range(2, 9):
        for alpha in (Fraction(0), Fraction(1, 2),
                      Fraction(2 * dimension - 1, 2)):
            if abs(alpha) >= dimension:
                continue
            for beta in (Fraction(-1, 2), Fraction(0),
                         Fraction(1), Fraction(3, 2), Fraction(2)):
                for m in range(0, 7):
                    base = base_exponent(dimension, alpha, beta, m)
                    visc = viscosity_exponent(dimension, alpha, beta, m)
                    nonlinear = nonlinear_exponent(dimension, alpha, beta, m)
                    require(visc - base == -2,
                            f"viscosity scaling d={dimension}, alpha={alpha}, "
                            f"beta={beta}, m={m}")
                    require(nonlinear - base == -beta - 1,
                            f"nonlinear scaling d={dimension}, alpha={alpha}, "
                            f"beta={beta}, m={m}")
                    if beta >= 1:
                        require(nonlinear - base <= -2,
                                "1/r-compatible nonlinear term must be lower order")


def check_orthogonal_recurrence_invariance() -> None:
    # A proper rotation and an improper reflection both preserve Euclidean radius.
    rotation = [
        [0, -1, 0],
        [1,  0, 0],
        [0,  0, 1],
    ]
    reflection = [
        [-1, 0, 0],
        [ 0, 1, 0],
        [ 0, 0, 1],
    ]
    identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    vector = [Fraction(1), Fraction(2), Fraction(3)]
    for matrix, expected_det in ((rotation, 1), (reflection, -1)):
        require(matmul(transpose(matrix), matrix) == identity,
                "matrix is not orthogonal")
        require(determinant3(matrix) == expected_det,
                "unexpected determinant")
        transformed = matvec(matrix, vector)
        require(norm2(transformed) == norm2(vector),
                "orthogonal map changed the radial weight argument")
        axial = [expected_det * value for value in transformed]
        require(norm2(axial) == norm2(vector),
                "axial-vector determinant factor changed the weighted norm")


def check() -> None:
    check_coefficients_and_scaling()
    check_orthogonal_recurrence_invariance()
    print("PASS: exact-rational weighted dilation coefficients and scale exponents")
    print("PASS: O(3) recurrence norm invariance, including a reflection")


if __name__ == "__main__":
    check()
