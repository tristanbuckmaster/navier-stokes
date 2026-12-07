#!/usr/bin/env python3
"""Exact-rational checks for sharp angular pressure-multipole identities."""
from fractions import Fraction as Q


def frobenius_sq(a):
    return sum(a[i][j] * a[i][j] for i in range(3) for j in range(3))


def quadratic(a, w):
    return sum(w[i] * a[i][j] * w[j]
               for i in range(3) for j in range(3))


def main():
    # A basis of Sym_0(3): two diagonal and three off-diagonal directions.
    basis = [
        [[1, 0, 0], [0, -1, 0], [0, 0, 0]],
        [[1, 0, 0], [0, 1, 0], [0, 0, -2]],
        [[0, 1, 0], [1, 0, 0], [0, 0, 0]],
        [[0, 0, 1], [0, 0, 0], [1, 0, 0]],
        [[0, 0, 0], [0, 0, 1], [0, 1, 0]],
    ]
    for S0 in basis:
        S = [[Q(S0[i][j]) for j in range(3)] for i in range(3)]
        assert S == [list(row) for row in zip(*S)]
        assert sum(S[i][i] for i in range(3)) == 0
        norm2 = frobenius_sq(S)
        assert norm2 > 0

        # Fourth-moment contraction:
        # integral (w^T S w)^2 = (8*pi/15)||S||_F^2.
        # The pi-free rational coefficient is checked by contractions
        # of the three Kronecker-delta pairings.
        delta_pairing = (
            sum(S[i][i] for i in range(3)) ** 2
            + 2 * frobenius_sq(S)
        )
        assert delta_pairing == 2 * norm2

        # A nonzero STF matrix cannot have identically zero quadratic form:
        # polarization recovers all diagonal and off-diagonal entries.
        e = [(Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)),
             (Q(0), Q(0), Q(1))]
        diag = [quadratic(S, v) for v in e]
        off = [quadratic(S, (Q(1), Q(1), Q(0))) - diag[0] - diag[1],
               quadratic(S, (Q(1), Q(0), Q(1))) - diag[0] - diag[2],
               quadratic(S, (Q(0), Q(1), Q(1))) - diag[1] - diag[2]]
        assert any(diag + off)

    # For diagonal S, the Rayleigh-quotient extremum is attained
    # at a coordinate eigenvector.
    S = [[Q(3), Q(0), Q(0)], [Q(0), Q(-1), Q(0)],
         [Q(0), Q(0), Q(-2)]]
    vals = [S[i][i] for i in range(3)]
    assert max(abs(v) for v in vals) == 3
    assert max(abs(quadratic(S, e)) for e in
               [(Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)),
                (Q(0), Q(0), Q(1))]) == 3

    print("PASS: fourth-moment contraction on Sym_0(3) basis")
    print("PASS: nonzero STF tensor has nonzero angular pressure mode")
    print("PASS: diagonal Rayleigh extremum is attained")
    print("SCOPE: exact algebra only; no profile or blow-up claim")


if __name__ == "__main__":
    main()
