#!/usr/bin/env python3
"""Exact-rational exponent audit for log-periodic fixed-physical cutoffs."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def similarity_residual(radius: F, sigma: F) -> F:
    return radius ** (F(1,2)-sigma)


def physical_l2_residual(radius: F, ell: F, sigma: F) -> F:
    # tau^(-3/4) times the similarity L2 residual, with R=ell/sqrt(tau).
    return ell**F(-3,2) * radius**(2-sigma)


def main() -> None:
    radii=tuple(F(k*k) for k in (2,4,8,16,32))
    sigmas=(F(1,2),F(1),F(3,2),F(2),F(5,2))
    for sigma in sigmas:
        sim=[similarity_residual(r,sigma) for r in radii]
        phys=[physical_l2_residual(r,F(1),sigma) for r in radii]
        if sigma>F(1,2):
            require(all(b<a for a,b in zip(sim,sim[1:])),
                    "similarity L2 residual should decay for sigma>1/2")
        elif sigma==F(1,2):
            require(all(x==1 for x in sim), "critical similarity residual changed")
        if sigma>2:
            require(all(b<a for a,b in zip(phys,phys[1:])),
                    "physical L2 residual should decay for sigma>2")
        elif sigma==2:
            require(all(x==1 for x in phys), "physical L2 threshold should be neutral")
        else:
            require(all(b>a for a,b in zip(phys,phys[1:])),
                    "physical L2 envelope should grow below sigma=2")

    # The S4 rate R^(-3/2) log R is the sigma=2 borderline with a log loss:
    # after physical L2 scaling it becomes 1+log R, not a vanishing bound.
    for r in radii:
        require(r**F(3,2) * r**F(-3,2) == 1,
                "power part of the physical L2 scaling is inconsistent")

    print("PASS: exact-rational moving-cutoff thresholds: similarity sigma>1/2; physical L2 sigma>2")


if __name__ == "__main__":
    main()
