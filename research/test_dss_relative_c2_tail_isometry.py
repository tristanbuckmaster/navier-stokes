#!/usr/bin/env python3
"""Exact-rational checks for orthogonal invariance of derivative tensor norms."""
from fractions import Fraction as F


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def q_action_tensor(tensor, rank, q):
    """Apply Q to the vector index and Q^T to each derivative index."""
    qt = transpose(q)
    if rank == 0:
        return [sum((q[i][a] * tensor[a] for a in range(3)), F(0))
                for i in range(3)]
    if rank == 1:
        return [[sum((q[i][a] * tensor[a][b] * qt[b][j]
                      for a in range(3) for b in range(3)), F(0))
                 for j in range(3)] for i in range(3)]
    return [[[
        sum((q[i][a] * tensor[a][b][c] * qt[b][j] * qt[c][k]
             for a in range(3) for b in range(3) for c in range(3)), F(0))
        for k in range(3)] for j in range(3)] for i in range(3)]


def tensor_values(rank):
    if rank == 0:
        return [F(2, 3), F(-5, 7), F(11, 13)]
    if rank == 1:
        return [[F(3*i - 2*j + 1, 7) for j in range(3)] for i in range(3)]
    return [[[F(2*i - 3*j + 5*k + 1, 11)
              for k in range(3)] for j in range(3)] for i in range(3)]


def flatten(x):
    if isinstance(x, list):
        return [v for item in x for v in flatten(item)]
    return [x]


def norm_sq(x):
    return sum((v*v for v in flatten(x)), F(0))


def main():
    q = [[F(0), F(-1), F(0)],
         [F(1), F(0), F(0)],
         [F(0), F(0), F(1)]]
    qt = transpose(q)
    if matmul(qt, q) != eye(3) or matmul(q, qt) != eye(3):
        raise ArithmeticError("quarter-turn matrix is not orthogonal")
    for rank in range(3):
        original = tensor_values(rank)
        rotated = q_action_tensor(original, rank, q)
        if norm_sq(original) != norm_sq(rotated):
            raise ArithmeticError(f"rank-{rank} tensor norm changed under Q")
    print("PASS: exact orthogonality of the relative-DSS quarter-turn")
    print("PASS: Frobenius norms preserved for derivative tensor ranks 0, 1, 2")
    print("LIMIT: finite algebraic regression; general covariance follows from tensor isometry")


if __name__ == "__main__":
    main()
