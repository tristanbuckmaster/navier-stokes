#!/usr/bin/env python3
"""Exact Fourier-mode check for pressure/Hodge residual identities.

This checks one nonzero Fourier mode and the periodic harmonic zero-mode
counterexample. It is not a PDE solver or certificate verifier.
"""
from fractions import Fraction as F


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def main() -> None:
    xi = [F(1), F(2), F(0)]
    fhat = [F(3), F(1), F(4)]
    xi2 = dot(xi, xi)
    parallel_factor = dot(xi, fhat) / xi2
    p_f = [fhat[i] - parallel_factor * xi[i] for i in range(3)]
    curl_f = cross(xi, fhat)

    # |P F|^2 = |xi x F|^2 / |xi|^2 for every nonzero mode.
    lhs = dot(p_f, p_f)
    rhs = dot(curl_f, curl_f) / xi2
    assert lhs == rhs == F(21)

    # On a torus, a gradient Fourier mode and a constant harmonic mode
    # both have zero curl; only the latter has nonzero spatial mean.
    gradient_wavevector = [F(1), F(2), F(0)]
    curl_gradient_mode = cross(gradient_wavevector, gradient_wavevector)
    h = [F(1), F(0), F(0)]
    curl_harmonic_mode = [F(0), F(0), F(0)]
    mean_f = h
    assert curl_gradient_mode == [F(0), F(0), F(0)]
    assert curl_harmonic_mode == [F(0), F(0), F(0)]
    assert mean_f == h and dot(mean_f, mean_f) > 0

    print("nonzero-mode Leray/curl identity:", lhs, "=", rhs)
    print("periodic zero mode: curl=0, mean=", mean_f)
    print("PASS: Fourier Hodge identity and harmonic-mode warning")


if __name__ == "__main__":
    main()
