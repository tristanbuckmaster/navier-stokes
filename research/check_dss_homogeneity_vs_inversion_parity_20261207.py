#!/usr/bin/env python3
"""Exact parity audit for homogeneous toroidal vector-spherical-harmonic tails."""
from fractions import Fraction


def parity(sign_index: int) -> int:
    return -1 if sign_index % 2 else 1


def toroidal_parity(l: int) -> int:
    # T_l(omega) = omega x grad_S Y_l(omega)
    # Under omega -> -omega, both factors transform as derived in the note.
    return parity(l)


def required_order_parity(j: int) -> int:
    return parity(j)


def main():
    checked = 0
    mismatches = []
    for j in range(1, 129):
        for l in range(1, 129):
            # Homogeneity degree -j is independent of angular degree l.
            actual = toroidal_parity(l)
            required = required_order_parity(j)
            if actual != required:
                mismatches.append((j, l, actual, required))
            checked += 1

    assert checked == 128 * 128
    assert mismatches, "Expected homogeneity/incompressibility not to force required parity"
    # Nonzero exact counterexample: j=1, l=2 gives even parity, not odd.
    assert (1, 2, 1, -1) in mismatches
    # Example matching parity: j=1, l=1.
    assert toroidal_parity(1) == required_order_parity(1)
    print(f"PASS: {checked} (j,l) pairs; {len(mismatches)} violate parity U_j(-x)=(-1)^j U_j(x)")
    print("PASS: nonzero counterexample j=1,l=2 and matching example j=1,l=1")
    print("SCOPE: exact parity bookkeeping only; no candidate profile or PDE solved")


if __name__ == "__main__":
    main()
