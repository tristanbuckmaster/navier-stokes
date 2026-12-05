#!/usr/bin/env python3
"""Exact-rational checks for the sharp time-averaged Sobolev closure."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def mean(values):
    return sum(values, F(0)) / len(values)


def check_fourier_mode_identities():
    checked = 0
    for k in product(range(-2, 3), repeat=3):
        if k == (0, 0, 0):
            continue
        k_sq = dot(k, k)
        for amplitude in product(range(-2, 3), repeat=3):
            if dot(k, amplitude) != 0:
                continue
            amp_sq = dot(amplitude, amplitude)
            curl_sq = dot(cross(k, amplitude), cross(k, amplitude))
            assert curl_sq == k_sq * amp_sq
            assert k_sq * curl_sq == k_sq * k_sq * amp_sq
            checked += 1
    assert checked > 100
    return checked


def check_time_average_bounds():
    values = (F(0), F(1, 3), F(2, 3), F(1))
    checked = 0
    for x in product(values, repeat=3):
        x_star = max(x)
        b = mean([v * v for v in x])
        for y in product(values, repeat=3):
            y_star = max(y)
            a = mean([v * v for v in y])
            lhs = mean([u * v**3 for u, v in zip(x, y)])
            y_sixth = mean([v**6 for v in y])
            # E[xy^3] <= X_* Y_* E[y^2].
            assert lhs <= x_star * y_star * a
            # Cauchy and Y^6 <= Y_*^4 Y^2.
            assert lhs * lhs <= b * y_sixth
            assert y_sixth <= y_star**4 * a
            assert lhs * lhs <= y_star**4 * a * b
            checked += 1
    assert checked == 4**6
    return checked


def check_sharp_extremizers():
    # Case b >= a: mass a at (1,1), b-a at (1,0), remainder at (0,0).
    atoms = (
        (F(1, 4), F(1), F(1)),
        (F(1, 2), F(1), F(0)),
        (F(1, 4), F(0), F(0)),
    )
    a = sum(w * y * y for w, x, y in atoms)
    b = sum(w * x * x for w, x, y in atoms)
    moment = sum(w * x * y**3 for w, x, y in atoms)
    assert a == F(1, 4) and b == F(3, 4)
    assert moment == a
    assert moment * moment <= a * b

    # Case b < a with b/a = 1/4: mass a at (1/2,1), remainder at (0,0).
    atoms = (
        (F(4, 5), F(1, 2), F(1)),
        (F(1, 5), F(0), F(0)),
    )
    a = sum(w * y * y for w, x, y in atoms)
    b = sum(w * x * x for w, x, y in atoms)
    moment = sum(w * x * y**3 for w, x, y in atoms)
    assert a == F(4, 5) and b == F(1, 5)
    assert moment == F(2, 5)
    assert moment * moment == a * b


def main():
    modes = check_fourier_mode_identities()
    averages = check_time_average_bounds()
    check_sharp_extremizers()
    print(
        "PASS: "
        f"{modes} divergence-free Fourier modes; "
        f"{averages} exact-rational time-average pairs; "
        "both sharp extremizers"
    )


if __name__ == "__main__":
    main()
