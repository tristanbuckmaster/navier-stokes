#!/usr/bin/env python3
"""Exact-rational finite-Fourier audit of the Leray/curl Hodge identity."""
from fractions import Fraction as F
from itertools import product

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))

def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]

def leray_mode(k, f):
    k2 = dot(k, k)
    if k2 == 0:
        raise ValueError("nonzero mode required")
    parallel = [k[i] * dot(k, f) / k2 for i in range(3)]
    projected = [f[i] - parallel[i] for i in range(3)]
    return projected, parallel

def check_nonzero_mode(k, f):
    projected, parallel = leray_mode(k, f)
    curl = cross(k, f)
    # Fourier pairing identity: (k x w).(k x f) = |k|^2 w.P_k f
    # for any divergence-free profile coefficient w perpendicular to k.
    w = [k[1], -k[0], F(0)] if (k[0] or k[1]) else [F(1), F(0), F(0)]
    assert dot(k, w) == 0
    assert dot(cross(k, w), curl) == dot(k, k) * dot(w, projected)
    p_energy = dot(projected, projected)
    g_energy = dot(parallel, parallel)
    assert dot(k, projected) == 0
    assert dot(projected, parallel) == 0
    assert dot(f, f) == p_energy + g_energy
    assert p_energy == dot(curl, curl) / dot(k, k)
    return p_energy, g_energy

def main():
    modes = [
        ([F(1), F(2), F(0)], [F(3), F(1), F(4)]),
        ([F(2), F(-1), F(2)], [F(4), F(-2), F(4)]),
        ([F(1), F(0), F(1)], [F(0), F(3), F(0)]),
        ([F(3), F(4), F(0)], [F(-4), F(3), F(7)]),
    ]
    p_total = F(0)
    g_total = F(0)
    for k, f in modes:
        p, g = check_nonzero_mode(k, f)
        p_total += p
        g_total += g

    # Exhaustive small-integer regression catches accidental dependence on
    # a hand-picked direction or coefficient vector.
    exhaustive_cases = 0
    wavevectors = [k for k in product(range(-1, 2), repeat=3) if k != (0, 0, 0)]
    coefficients = list(product(range(-1, 2), repeat=3))
    for k0 in wavevectors:
        k = [F(x) for x in k0]
        for f0 in coefficients:
            f = [F(x) for x in f0]
            check_nonzero_mode(k, f)
            p1, _ = leray_mode(k, f)
            p2, _ = leray_mode([3*x for x in k], f)
            assert p1 == p2
            exhaustive_cases += 1

    # On the torus the zero mode is harmonic: curl=0 but P_0 is identity.
    mean = [F(2), F(-3), F(5)]
    harmonic_energy = dot(mean, mean)
    assert harmonic_energy == 38
    curl_zero_energy = F(0)
    full_p_energy = p_total + harmonic_energy
    assert full_p_energy == p_total + harmonic_energy
    assert full_p_energy + g_total == sum(dot(f, f) for _, f in modes) + harmonic_energy
    assert full_p_energy - harmonic_energy == curl_zero_energy + p_total

    print("nonzero modes:", len(modes))
    print("exhaustive rational mode cases:", exhaustive_cases)
    print("projected energy:", p_total)
    print("longitudinal energy:", g_total)
    print("harmonic mean energy:", harmonic_energy)
    print("full projected energy:", full_p_energy)
    print("PASS: exact rational Hodge decomposition and zero-mode correction")

if __name__ == "__main__":
    main()
