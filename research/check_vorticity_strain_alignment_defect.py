#!/usr/bin/env python3
"""Exact-rational tests for the strain/vorticity alignment-defect refinement."""
from fractions import Fraction as F


def alignment_defect(eigenvalues, components):
    if len(eigenvalues) != 3 or len(components) != 3:
        raise ValueError("three eigenvalues and components required")
    if not (eigenvalues[0] >= eigenvalues[1] >= eigenvalues[2]):
        raise ValueError("eigenvalues must be sorted descending")
    return sum(
        (eigenvalues[0] - eigenvalues[i]) * components[i] ** 2
        for i in range(3)
    )


def improved_mean(nu, A, B, D):
    if nu <= 0 or A <= 0 or B <= 0 or D < 0:
        raise ValueError("invalid positive energy/dissipation or defect")
    return F(1, 4) + nu * A / B + D / B


def tail_fraction(kappa, c, M):
    if M < kappa or c >= kappa or M <= c:
        raise ValueError("incompatible mean, threshold, or cap")
    return (kappa - c) / (M - c)


def main():
    # Spectral defect: eigenvalues (2,1,-3), omega=(1,2,3).
    # d=(2-1)*2^2 + (2-(-3))*3^2 = 49.
    assert alignment_defect([F(2), F(1), F(-3)], [F(1), F(2), F(3)]) == 49

    # Alignment with the top eigenspace has zero defect, including repeated top eigenvalue.
    assert alignment_defect([F(2), F(2), F(-4)], [F(3), F(0), F(0)]) == 0

    # The improved mean and tail fraction strengthen the baseline if D>0.
    baseline = improved_mean(F(1), F(1), F(2), F(0))
    improved = improved_mean(F(1), F(1), F(2), F(1, 2))
    assert baseline == F(3, 4)
    assert improved == 1
    assert tail_fraction(improved, F(1, 4), F(5, 4)) > tail_fraction(
        baseline, F(1, 4), F(5, 4)
    )

    for bad in (
        ([F(0), F(1), F(-1)], [F(1), F(1), F(1)]),
        ([F(2), F(1)], [F(1), F(1)]),
    ):
        try:
            alignment_defect(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid spectral data accepted")

    for args in (
        (F(1), F(1), F(1), F(-1)),
        (F(1), F(1), F(1), F(0)),
    ):
        if args[-1] == 0:
            continue
        try:
            improved_mean(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("negative alignment defect accepted")

    print("PASS: exact spectral alignment defect and improved enstrophy-tail bound")


if __name__ == "__main__":
    main()
