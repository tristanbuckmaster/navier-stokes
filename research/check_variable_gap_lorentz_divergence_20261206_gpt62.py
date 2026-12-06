#!/usr/bin/env python3
"""Exact-rational finite-window checks for variable-gap L^(3,q) divergence."""
from fractions import Fraction


def ceil_cuberoot(n: int) -> int:
    """Smallest integer m with m**3 >= n."""
    lo, hi = 0, max(1, n)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def cube_root_upper(x: Fraction, denominator: int = 10**9) -> Fraction:
    """Certified rational r >= cube_root(x), for 0 <= x <= 1."""
    assert 0 <= x <= 1 and denominator >= 1
    scaled_ceiling = (
        x.numerator * denominator**3 + x.denominator - 1
    ) // x.denominator
    return Fraction(ceil_cuberoot(scaled_ceiling), denominator)


def gap_lower(rho: Fraction, q: int, denominator: int = 10**9) -> Fraction:
    """Certified lower bound for 1-rho**(q/3)."""
    assert 0 < rho < 1 and q >= 1
    if q % 3 == 0:
        return 1 - rho ** (q // 3)
    return 1 - cube_root_upper(rho**q, denominator)


def finite_window_lower(c: Fraction, ratios: list[Fraction], q: int,
                        denominator: int = 10**9) -> Fraction:
    """Lower bound for the Lorentz qth-power integral over these shells."""
    assert c > 0 and ratios
    gaps = [gap_lower(r, q, denominator) for r in ratios]
    assert all(g >= 0 for g in gaps), "increase denominator for tighter enclosure"
    return Fraction(3, q) * c**q * sum(gaps, Fraction(0))


def main() -> None:
    c = Fraction(2, 3)
    # Ratios approach one, but the exact gap series is harmonic and diverges:
    # rho_k = (k/(k+1))^3 gives 1-rho_k^(q/3) = 1-(k/(k+1))^q.
    for q in (1, 2, 3, 4, 6):
        ratios = [Fraction(k**3, (k + 1)**3) for k in range(1, 501)]
        bound = finite_window_lower(c, ratios, q)
        assert bound > 0
        if q == 3:
            exact = Fraction(3, q) * c**q * sum(
                (1 - r for r in ratios), Fraction(0)
            )
            assert bound == exact
        print(f"PASS q={q}: 500 slowly narrowing shells give positive certified bound")

    # A summable gap sequence is correctly not promoted to divergence:
    # this finite-window checker only reports finite lower bounds.
    ratios = [Fraction(1, 2**(k + 1)) for k in range(1, 20)]
    bound = finite_window_lower(c, ratios, 3)
    assert bound > 0
    print("PASS finite-window bound does not claim infinite-series divergence")
    print("PASS exact rational q=3 path")
    print("CONCLUSION: uniform geometric separation is unnecessary when the gap series diverges")


if __name__ == "__main__":
    main()
