"""Independent exhaustive finite P1 witness-search audit (1,548 cases).

Run with PYTHONPATH=/path/to/navier-stokes/research python3 this_file.py.
The dense energy polarization and Gaussian determinant algorithm share neither
the production tridiagonal assembly nor its LDL/back-substitution recurrence.
This verifies the supplied finite fixtures, not a continuum/PDE theorem.
"""
from fractions import Fraction as F
from itertools import product

from signed_picone_zero_search import find_zero_trace_witness


def determinant(matrix):
    matrix = [row[:] for row in matrix]
    value = F(1)
    for column in range(len(matrix)):
        pivot_row = next((row for row in range(column, len(matrix))
                          if matrix[row][column]), None)
        if pivot_row is None:
            return F(0)
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            value = -value
        pivot = matrix[column][column]
        value *= pivot
        for row in range(column + 1, len(matrix)):
            factor = matrix[row][column] / pivot
            for entry in range(column + 1, len(matrix)):
                matrix[row][entry] -= factor * matrix[column][entry]
    return value


def direct_energy(times, coefficients, sources, values):
    value = F(0)
    for cell in range(len(coefficients)):
        width = times[cell + 1] - times[cell]
        left, right = values[cell], values[cell + 1]
        value += (right - left) ** 2 / (coefficients[cell] * width)
        value -= sources[cell] * width * (left * left + left * right + right * right) / 3
    return value


def audit():
    count = 0
    for cells in (2, 3, 4):
        times = [F(node) for node in range(cells + 1)]
        for coefficients in product((F(1), F(2)), repeat=cells):
            for sources in product((F(-6), F(0), F(6)), repeat=cells):
                basis = []
                for node in range(cells - 1):
                    vector = [F(0)] * (cells + 1)
                    vector[node + 1] = F(1)
                    basis.append(vector)
                diagonal = [direct_energy(times, coefficients, sources, vector)
                            for vector in basis]
                matrix = [[
                    diagonal[i] if i == j else (
                        direct_energy(times, coefficients, sources,
                                      [x + y for x, y in zip(basis[i], basis[j])])
                        - diagonal[i] - diagonal[j]) / 2
                    for j in range(cells - 1)] for i in range(cells - 1)]
                positive = all(
                    determinant([row[:size] for row in matrix[:size]]) > 0
                    for size in range(1, cells))
                result = find_zero_trace_witness(times, coefficients, sources)
                if (result.witness is None) != positive:
                    raise RuntimeError("finite-space classification mismatch")
                if result.witness is not None:
                    actual = direct_energy(times, coefficients, sources,
                                           result.witness.values)
                    if actual != result.first_nonpositive_pivot or actual > 0:
                        raise RuntimeError("exact witness/pivot cost mismatch")
                    if not any(result.witness.values):
                        raise RuntimeError("zero witness accepted")
                count += 1
    if count != 1548:
        raise RuntimeError("audit case coverage drift")
    return count


if __name__ == "__main__":
    print(f"Independent exact P1 audit: {audit()} cases passed")
