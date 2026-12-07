#!/usr/bin/env python3
"""Exact polynomial regressions for NS-70 log-polyhomogeneous parity."""
from fractions import Fraction


def parity(degree):
    return -1 if degree % 2 else 1


def derivative(poly):
    return {k - 1: Fraction(k) * v for k, v in poly.items() if k > 0}


def add(*polys):
    out = {}
    for p in polys:
        for k, v in p.items():
            out[k] = out.get(k, Fraction(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(poly, c):
    return {k: Fraction(c) * v for k, v in poly.items() if c * v}


def multiply(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + x * y
    return {k: v for k, v in out.items() if v}


def legendre_table(nmax):
    table = [{0: Fraction(1)}]
    if nmax == 0:
        return table
    table.append({1: Fraction(1)})
    for ell in range(1, nmax):
        xp = {k + 1: v for k, v in table[ell].items()}
        nxt = add(scale(xp, Fraction(2 * ell + 1, ell + 1)),
                  scale(table[ell - 1], Fraction(-ell, ell + 1)))
        table.append(nxt)
    return table


def integrate_minus1_1(poly):
    return sum((c * Fraction(2, d + 1) for d, c in poly.items() if d % 2 == 0), Fraction(0))


def check_resonance_parity():
    nmax = 64
    leg = legendre_table(nmax - 1)
    checked = 0
    for j in range(1, 33):
        for k in range(1, 33):
            n, ell = j + k, j + k - 1
            assert parity(j) * parity(k) == parity(n)
            assert parity(n) == -parity(ell)
            source = {d: Fraction((d + 3) * (n + 1), d + 1)
                      for d in range(n % 2, 2 * n + 8, 2)}
            assert integrate_minus1_1(multiply(source, leg[ell])) == 0
            checked += 1
    return checked


def check_log_laplacian_operator():
    checked = 0
    for n in range(1, 65):
        for ell in range(65):
            for q in range(10):
                p = {q: Fraction(1)}
                dp = add(derivative(p), scale(p, -n))
                d2p = add(derivative(dp), scale(dp, -n))
                radial = add(d2p, dp, scale(p, -ell * (ell + 1)))
                expected = {q: Fraction(n * (n - 1) - ell * (ell + 1)),
                            q - 1: Fraction(q * (1 - 2 * n)),
                            q - 2: Fraction(q * (q - 1))}
                expected = {d: c for d, c in expected.items() if d >= 0 and c}
                assert radial == expected
                if ell == n - 1:
                    assert radial.get(q, Fraction(0)) == 0
                checked += 1
    return checked


if __name__ == "__main__":
    a, b = check_resonance_parity(), check_log_laplacian_operator()
    print("NS-70 log-polyhomogeneous parity checks: PASS")
    print(f"exact Legendre projection cases checked: {a}")
    print(f"direct log-Laplacian polynomial cases checked: {b}")

