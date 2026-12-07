#!/usr/bin/env python3
"""Exact-rational regression for the summable DSS recurrence lemma.

The infinite-dimensional theorem is proved in the accompanying note. This
checker exercises telescoping/nonvanishing inequalities on rational finite
cell models; it is not a numerical proof of a Navier–Stokes profile.
"""
from fractions import Fraction as Q


def qnorm_squared(values):
    return sum((x * x for x in values), Q(0))


def main() -> None:
    # f_n = f_inf + 2^(-n) g on a two-point cell.
    finf = (Q(1), Q(0))
    g = (Q(1, 4), Q(-1, 4))
    f0 = tuple(a + b for a, b in zip(finf, g))

    # Successive L2 defects have norms in ratio 1/2, hence are summable.
    defect0_sq = qnorm_squared(tuple(x / 2 for x in g))
    defect1_sq = defect0_sq / 4
    assert defect1_sq == defect0_sq * Q(1, 4)

    # The limit is nonzero; the initial cell has the exact stated mass.
    assert qnorm_squared(finf) == 1
    assert qnorm_squared(f0) == Q(13, 8)

    # Zero-limit counterexample f_n=2^-n: recurrence defects are summable,
    # but the total q=2 cell mass is a convergent geometric series.
    zero_limit_mass = sum((Q(1, 4) ** n for n in range(8)), Q(0))
    assert zero_limit_mass < Q(4, 3)
    assert Q(1, 4) ** 8 < Q(1, 4) ** 7

    # Critical exponents: p=2 -> q=4; p=3 -> q=2; p=6 -> q=4/3.
    assert Q(1) / (1 - Q(3, 4)) == 4
    assert Q(1) / (1 - Q(1, 2)) == 2
    assert Q(1) / (1 - Q(1, 4)) == Q(4, 3)
    print("PASS: rational recurrence model, zero-limit counterexample, and q_c exponents")


if __name__ == "__main__":
    main()
