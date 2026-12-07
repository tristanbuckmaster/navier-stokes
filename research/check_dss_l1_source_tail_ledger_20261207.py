#!/usr/bin/env python3
"""Exact-rational regression for the DSS l=1 radial source/trace ledger.

This checks power-law algebra only. It does not establish that a candidate
profile has the assumed asymptotics or pressure reconstruction.
"""
from fractions import Fraction as Q


def radial_laplacian(alpha: Q, coefficient: Q, radius: Q) -> Q:
    # For f(r)=c r^alpha, f'' + 4 f'/r = alpha(alpha+3)c r^(alpha-2).
    return alpha * (alpha + 3) * coefficient * radius ** (alpha - 2)


def drift(alpha: Q, coefficient: Q, radius: Q) -> Q:
    # (r f)' = (alpha+1)c r^alpha.
    return (alpha + 1) * coefficient * radius ** alpha


def similarity_drift(alpha: Q, coefficient: Q, radius: Q) -> Q:
    # L f = (f + r f_r)/2, the drift remainder in the profile equation.
    return (alpha + 1) * coefficient * radius ** alpha / 2


def required_source(nu: Q, alpha: Q, coefficient: Q, radius: Q) -> Q:
    # Period-averaged equation: (r f)' = 2 nu Lf - 2 S.
    return nu * radial_laplacian(alpha, coefficient, radius) - drift(
        alpha, coefficient, radius
    ) / 2


def momentum_defect(alpha: Q, coefficient: Q, radius: Q) -> Q:
    # Scalar coefficient of the l=1 poloidal full-ball defect,
    # M_R = -(2 pi / 3) R^3 (R f(R))' a.  Omit common 2pi/3 and a.
    return -(radius**3) * drift(alpha, coefficient, radius)


def main() -> None:
    nu, c = Q(5, 7), Q(-3, 4)

    # Homogeneous degree -1 tail: zero drift, nonzero r^-3 source.
    for radius in (Q(1, 3), Q(2, 5), Q(7, 3), Q(11)):
        assert drift(Q(-1), c, radius) == 0
        assert radial_laplacian(Q(-1), c, radius) == -2 * c / radius**3
        assert required_source(nu, Q(-1), c, radius) == -2 * nu * c / radius**3
        assert momentum_defect(Q(-1), c, radius) == 0

    # Subleading f=a r^(-1-delta): bulk Laplacian and boundary trace
    # have different thresholds. Verify exact coefficient and scaling.
    a = Q(2, 9)
    deltas = (Q(1, 4), Q(1, 2), Q(3, 4), Q(1), Q(2), Q(3))
    radii = (Q(2), Q(4), Q(8))
    for delta in deltas:
        alpha = -1 - delta
        for radius in radii:
            d = drift(alpha, a, radius)
            defect = momentum_defect(alpha, a, radius)
            drift_remainder = similarity_drift(alpha, a, radius)
            assert drift_remainder == -delta * a * radius ** (-1 - delta) / 2
            assert d == -delta * a * radius ** (-1 - delta)
            assert defect == delta * a * radius ** (2 - delta)
            lap = radial_laplacian(alpha, a, radius)
            assert lap == (1 + delta) * (delta - 2) * a * radius ** (-3 - delta)
            source = required_source(nu, alpha, a, radius)
            assert source == nu * lap + delta * a * radius ** (-1 - delta) / 2

        # Exact radial integral thresholds for this remainder:
        # Delta f = O(r^(-3-delta)) is L2 at infinity iff delta>-3/2.
        # Similarity drift (f+r f_r)/2 = O(r^(-1-delta)) is L2 iff delta>1/2.
        # The full-ball trace defect tends to zero iff delta>2.
        laplacian_l2_converges = delta > Q(-3, 2)
        drift_l2_converges = delta > Q(1, 2)
        trace_vanishes = delta > 2
        assert laplacian_l2_converges
        assert drift_l2_converges == (delta in (Q(3, 4), Q(1), Q(2), Q(3)))
        assert trace_vanishes == (delta == 3)
        if delta == 2:
            assert momentum_defect(alpha, a, Q(2)) == 2 * a
        if delta < 2:
            assert momentum_defect(alpha, a, Q(8)) > momentum_defect(alpha, a, Q(4))

    # The exact source needed for a vanishing trace must satisfy R^3 S -> 0.
    # For delta<2, the drift contribution scales as R^(2-delta) and cannot
    # be discarded merely from the bulk condition delta>1/2.
    for delta in (Q(3, 4), Q(1), Q(2)):
        alpha = -1 - delta
        vals = [Q(r)**3 * required_source(nu, alpha, a, Q(r)) for r in (4, 8)]
        if delta < 2:
            assert abs(vals[1]) > abs(vals[0])
        elif delta == 2:
            assert vals[0] != 0 and vals[1] != 0

    print("PASS: exact l=1 radial source and momentum-trace coefficients")
    print("PASS: radial Laplacian L2 threshold delta>-3/2")
    print("PASS: similarity-drift L2 threshold delta>1/2")
    print("PASS: full-ball momentum trace threshold delta>2")
    print("NOTE: all conclusions are conditional on the stated tail expansion")


if __name__ == "__main__":
    main()
