#!/usr/bin/env python3
"""Checks for the conditional near-saturation rigidity inequalities."""
from fractions import Fraction as F
from itertools import product
import math


def local_factor(p: float, r: float, eta: float, chi: float) -> float:
    rp = p / (p + 2.0)
    return (chi**p) * (eta**p) * (
        r ** (p / 2.0) * (1.0 - r)
        / (rp ** (p / 2.0) * (1.0 - rp))
    )


def local_distance_bound(p: float, delta: float) -> float:
    return math.sqrt(4.0 * (-math.log1p(-delta)) / (p + 2.0))


def eigenvalue_deviation_bound(p: float, delta: float) -> float:
    return math.sqrt(0.75 * ((1.0 - delta) ** (-2.0 / p) - 1.0))


def alignment_defect_bound(a: float, q: float, p: float) -> float:
    if a <= 0 or not 0 < q <= 1 or p < 1:
        raise ValueError("require a>0, q in (0,1], p>=1")
    return a * (q ** (-1.0 / p) - 1.0)


def weighted_bad_mass_bound(weights, values, delta: F) -> F:
    total = sum(weights)
    mean_value = sum(w * v for w, v in zip(weights, values)) / total
    bad_mass = sum(w for w, v in zip(weights, values) if v < 1 - delta) / total
    return bad_mass, (1 - mean_value) / delta


def main() -> None:
    # Exact rational alignment/Jensen tests for p=2,3,4.
    for p in (2, 3, 4):
        for a in (F(1, 2), F(1), F(3, 2)):
            weights = (F(1, 3), F(2, 3))
            rayleigh = (a + F(1, 4) - F(1, 5),
                        a + F(1, 4) + F(1, 10))
            gaps = (F(1, 4), F(1, 2))
            lam = tuple(r + d for r, d in zip(rayleigh, gaps))
            excess = tuple(x - F(1, 4) for x in lam)
            mean_rayleigh = sum(w * x for w, x in zip(weights, rayleigh))
            mean_gap = sum(w * x for w, x in zip(weights, gaps))
            mean_excess = sum(w * x for w, x in zip(weights, excess))
            moment = sum(w * x**p for w, x in zip(weights, excess))
            assert mean_rayleigh == a + F(1, 4)
            assert mean_excess == a + mean_gap
            assert moment >= mean_excess**p
            q = a**p / moment
            assert q <= 1
            assert float(mean_gap) <= alignment_defect_bound(
                float(a), float(q), float(p)
            ) + 1e-12
            if p == 2:
                variance = sum(w * (x - mean_excess) ** 2
                               for w, x in zip(weights, excess))
                assert variance <= a**2 * (1 / q - 1)

    # Exact weighted Markov implication for several rational measures.
    cases = [
        ((F(1, 3), F(2, 3)), (F(1), F(1, 2))),
        ((F(1, 4), F(1, 4), F(1, 2)),
         (F(9, 10), F(3, 5), F(1, 5))),
        ((F(2, 5), F(3, 5)),
         (F(19, 20), F(7, 10))),
    ]
    for weights, values in cases:
        for delta in (F(1, 10), F(1, 4), F(1, 2)):
            bad, bound = weighted_bad_mass_bound(weights, values, delta)
            assert bad <= bound

    # Strong-concavity and pointwise near-saturation implications.
    checked = 0
    for p in (2.0, 2.5, 3.0, 3.5, 4.0):
        rp = p / (p + 2.0)
        for i in range(1, 1000):
            r = i / 1000.0
            log_shape = (p / 2.0) * math.log(r) + math.log1p(-r)
            log_peak = (p / 2.0) * math.log(rp) + math.log1p(-rp)
            assert log_shape - log_peak <= (
                -(p + 2.0) * (r - rp) ** 2 / 4.0 + 2e-12
            )
            checked += 1

    # Whenever g >= 1-delta, each factor must meet its separate bound.
    for p, delta in product((2.0, 3.0, 4.0), (0.05, 0.1, 0.25, 0.5)):
        rp = p / (p + 2.0)
        dr = local_distance_bound(p, delta)
        lower = (1.0 - delta) ** (1.0 / p)
        for ir in range(1, 100):
            r = ir / 100.0
            for ie in range(1, 11):
                eta = ie / 10.0
                for ic in range(1, 11):
                    chi = ic / 10.0
                    g = local_factor(p, r, eta, chi)
                    if g >= 1.0 - delta - 1e-12:
                        assert eta >= lower - 1e-12
                        assert chi >= lower - 1e-12
                        assert abs(r - rp) <= dr + 1e-12

    # Eigenvalue-shape inversion: eta^2=1/(1+4q^2/(3lambda^2)).
    for p, delta in product((2.0, 3.0, 4.0), (0.05, 0.1, 0.25, 0.5)):
        eta_min = (1.0 - delta) ** (1.0 / p)
        q_bound = eigenvalue_deviation_bound(p, delta)
        for i in range(1001):
            q_over_lam = i / 1000.0
            eta = 1.0 / math.sqrt(1.0 + (4.0 / 3.0) * q_over_lam**2)
            if eta >= eta_min - 1e-12:
                assert q_over_lam <= q_bound + 1e-12

    print("PASS: exact alignment/Jensen and weighted-Markov checks; "
          f"{checked} strong-concavity points; local and spectral rigidity grids")


if __name__ == "__main__":
    main()
