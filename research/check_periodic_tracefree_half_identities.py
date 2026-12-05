#!/usr/bin/env python3
"""Exact-rational Fourier-mode regression for periodic strain/vorticity identities."""
from fractions import Fraction as F
from itertools import product

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

def norm2(a):
    return dot(a, a)

def strain_norm2(k, a):
    # S_ij = (k_i a_j + a_i k_j)/2; the Fourier i factor cancels in |S|^2.
    return sum((F(k[i]*a[j] + a[i]*k[j], 2))**2
               for i in range(3) for j in range(3))

def gradient_strain_norm2(k, a):
    return norm2(k) * strain_norm2(k, a)

def gradient_vorticity_norm2(k, a):
    return norm2(k) * norm2(cross(k, a))

def main():
    tested = 0
    # Include zero mode and a grid of nonzero frequencies and rational
    # divergence-free polarizations, including signed/degenerate cases.
    frequencies = list(product(range(-2, 3), repeat=3))
    amplitudes = list(product(range(-2, 3), repeat=3))
    for k in frequencies:
        for a in amplitudes:
            if dot(k, a) != 0:
                continue
            s2 = strain_norm2(k, a)
            w2 = norm2(cross(k, a))
            assert s2 == F(1, 2) * w2, (k, a, s2, w2)
            assert gradient_strain_norm2(k, a) == F(1, 2) * gradient_vorticity_norm2(k, a)
            tested += 1
    assert tested > 0
    # A nonzero constant velocity is the unrestricted zero mode: all
    # derivatives, strain, and vorticity vanish.
    for a in amplitudes:
        assert strain_norm2((0, 0, 0), a) == 0
        assert norm2(cross((0, 0, 0), a)) == 0
    print(f"PASS: {tested} exact-rational periodic Fourier modes/polarizations")
    print("PASS: zero mode contributes zero; constant mean velocity unrestricted")
    print("SCOPE: Fourier identity regression only; no periodic profile or blow-up theorem")

if __name__ == "__main__":
    main()
