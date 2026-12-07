#!/usr/bin/env python3
"""Exact-rational regression for even-degree toroidal Green kernels."""
from fractions import Fraction as Q
from math import prod


def check_degree(ell: int) -> None:
    assert ell >= 2 and ell % 2 == 0
    lam = ell * (ell + 1)
    c = Q(1)
    coeffs = [c]
    for k in range(1, ell // 2 + 1):
        c *= Q(lam - (2*k - 1)*(2*k - 2), k)
        coeffs.append(c)
    assert all(v > 0 for v in coeffs)

    # C_l = 2^(l+2) Gamma(l+3/2)/Gamma((l+1)/2).
    # Gamma ratio contains ell/2+1 factors:
    # ((ell+1)/2)((ell+3)/2)...((2ell+1)/2).
    gamma_ratio = prod(
        Q(ell + 1 + 2*j, 2) for j in range(ell // 2 + 1)
    )
    c_gamma = Q(2**(ell + 2)) * gamma_ratio
    c_wronskian = Q(2 * (2*ell + 1)) * coeffs[-1]
    assert c_gamma == c_wronskian > 0

    A, B = Q(ell + 1, 2), Q(2*ell + 3, 2)
    term = Q(1)
    for k in range(1, 65):
        term *= (A + k - 1) / (B + k - 1) / k
        assert term > 0


def main() -> None:
    degrees = list(range(2, 40, 2))
    for ell in degrees:
        check_degree(ell)
    print(f"PASS: {len(degrees)} even degrees, exact Wronskian constants")
    print("PASS: positive Kummer coefficient prefixes and exterior recurrences")


if __name__ == "__main__":
    main()
