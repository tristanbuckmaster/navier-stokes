#!/usr/bin/env python3
"""Exact-rational enstrophy-mass lower bounds near the peak strain.

This checks a consequence of the conditional moment hierarchy in
PERIODIC_PROFILE_STRAIN_EXCESS_SUPERLEVEL_MASS.md. It is algebraic only:
it does not validate a Navier--Stokes profile or its hypotheses.
"""
from fractions import Fraction as F


def normalized_moment_lower_bound(r: F, q: int) -> F:
    """Lower bound E[X**q] >= q*r - (q-1), with 0 <= X <= 1."""
    if not F(0) <= r <= F(1):
        raise ValueError("r must lie in [0, 1] for the non-contradictory case")
    if type(q) is not int or q < 2:
        raise ValueError("q must be an integer >= 2")
    return q * r - (q - 1)


def superlevel_mass_lower_bound(r: F, eta: F, q: int) -> F:
    """Lower bound mu{X > 1-eta} from one moment, clipped at zero."""
    if not F(0) < eta <= F(1):
        raise ValueError("eta must lie in (0, 1]")
    moment = normalized_moment_lower_bound(r, q)
    alpha_q = (1 - eta) ** q
    return max(F(0), (moment - alpha_q) / (1 - alpha_q))


def best_integer_bound(r: F, eta: F, q_max: int = 32) -> tuple[F, int]:
    if type(q_max) is not int or q_max < 2:
        raise ValueError("q_max must be an integer >= 2")
    candidates = [(superlevel_mass_lower_bound(r, eta, q), q)
                  for q in range(2, q_max + 1)]
    return max(candidates)


def main() -> None:
    # r = nu*A/(B*delta) = 9/10, eta = 1/2.
    # The sharp mixture estimate gives q=2: 11/15 and q=3: 23/35.
    assert superlevel_mass_lower_bound(F(9, 10), F(1, 2), 2) == F(11, 15)
    assert superlevel_mass_lower_bound(F(9, 10), F(1, 2), 3) == F(23, 35)
    assert best_integer_bound(F(9, 10), F(1, 2), 8) == (F(11, 15), 2)
    # At r=1, every normalized moment equals one; all enstrophy mass
    # must sit at the maximal normalized strain excess X=1.
    assert normalized_moment_lower_bound(F(1), 7) == 1
    assert superlevel_mass_lower_bound(F(1), F(1, 4), 2) == F(1)
    # eta=1 is nondegenerate: alpha=(1-eta)^q=0 and P{X>0} >= E[X^q].
    assert superlevel_mass_lower_bound(F(9, 10), F(1), 2) == F(4, 5)
    # Weak lower bounds are clipped at zero, never interpreted as evidence.
    assert superlevel_mass_lower_bound(F(1, 2), F(1, 10), 2) == 0
    for bad in (
        (F(-1, 2), F(1, 2), 2),
        (F(3, 2), F(1, 2), 2),
        (F(1, 2), F(0), 2),
        (F(1, 2), F(1, 2), 1),
    ):
        try:
            superlevel_mass_lower_bound(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact-rational peak-strain superlevel mass bounds")


if __name__ == "__main__":
    main()
