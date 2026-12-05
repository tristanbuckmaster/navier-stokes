#!/usr/bin/env python3
"""Exact-rational checks for the all-order time-averaged strain-moment closure."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def sqrt_fraction(value: F) -> F:
    if value < 0:
        raise ValueError("square root requires a nonnegative rational")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise ValueError("test requires an exact rational square root")
    return F(n, d)


def lower_moment(nu_a: F, b: F, delta: F, q: int) -> F:
    if nu_a <= 0 or b <= 0 or delta <= 0 or q < 2:
        raise ValueError("nu*A, B, delta must be positive and q >= 2")
    return q * nu_a * delta ** (q - 1) - (q - 1) * b * delta**q


def pointwise_constant_squared(q: int) -> F:
    # C_q^2 = (4/(q+2))^2 * (2q/(3(q+2)))^q.
    return F(16, (q + 2) ** 2) * F(2 * q, 3 * (q + 2)) ** q


def check_threshold_optimization() -> None:
    for q in (2, 3, 4):
        for nu_a, b in (
            (F(1), F(1)),
            (F(3, 2), F(2, 3)),
            (F(7, 5), F(11, 7)),
            (F(9, 4), F(5, 3)),
        ):
            delta = nu_a / b
            optimum = lower_moment(nu_a, b, delta, q)
            assert optimum == nu_a**q / b ** (q - 1)
            for factor in (F(1, 2), F(3, 4), F(5, 4), F(2)):
                assert lower_moment(nu_a, b, delta * factor, q) <= optimum


def check_pointwise_coefficients() -> None:
    assert pointwise_constant_squared(2) == F(1, 9)
    assert pointwise_constant_squared(3) == F(128, 3125)
    assert pointwise_constant_squared(4) == F(1024, 59049)

    values = [F(i, 8) for i in range(9)]
    for q in (2, 3, 4):
        c_sq = pointwise_constant_squared(q)
        for s, k in product(values, repeat=2):
            # Square of 2*(2/3)^(q/2)*s^(q/2)*k <= C_q*(s+k)^((q+2)/2).
            lhs = 4 * F(2, 3) ** q * s**q * k**2
            rhs = c_sq * (s + k) ** (q + 2)
            assert lhs <= rhs
        # Equality at s:q = q:2, the unique positive maximizer.
        s, k = F(q), F(2)
        lhs = 4 * F(2, 3) ** q * s**q * k**2
        rhs = c_sq * (s + k) ** (q + 2)
        assert lhs == rhs

    # The improved quartic coefficient is 27/4 times smaller than 8/9.
    assert F(8, 9) / F(32, 243) == F(27, 4)


def check_interpolation_exponents() -> None:
    for q in (2, 3, 4):
        alpha = F(4 - q, 2)
        beta = F(3 * q, 2)
        assert alpha + beta == q + 2
        assert alpha / 2 + beta / 6 == 1
        assert 2 * beta / (2 - alpha) == 6
        assert beta >= 2


def mean(values):
    return sum(values, F(0)) / len(values)


def normalized_moment(x: F, y: F, q: int) -> F:
    if q == 2:
        return x * y**3
    if q == 3:
        return sqrt_fraction(x) * y**4 * sqrt_fraction(y)
    if q == 4:
        return y**6
    raise ValueError("q must be 2, 3, or 4")


def check_time_average_bounds() -> int:
    roots = (F(0), F(1, 3), F(2, 3), F(1))
    checked = 0
    for q in (2, 3, 4):
        # For q=3, x and y are squares so the half-power is exact.
        x_sequences = list(product(roots, repeat=3))
        y_sequences = list(product(roots, repeat=3))
        for xr, yr in product(x_sequences, y_sequences):
            if q == 2:
                xs, ys = xr, yr
            elif q == 3:
                xs = tuple(v * v for v in xr)
                ys = tuple(v * v for v in yr)
            else:
                xs = xr
                ys = tuple(v * v for v in yr)
            a = mean([v * v for v in ys])
            b = mean([v * v for v in xs])
            lhs = mean([normalized_moment(x, y, q) for x, y in zip(xs, ys)])
            assert lhs <= a
            if q == 2:
                assert lhs**2 <= a * b
            elif q == 3:
                assert lhs**4 <= b * a**3
            else:
                assert lhs <= a
            checked += 1
    assert checked == 3 * 4**6
    return checked


def check_sharp_extremizers() -> None:
    # b >= a: mass a at (1,1), b-a at (1,0), and the rest at (0,0).
    atoms = (
        (F(1, 4), F(1), F(1)),
        (F(1, 2), F(1), F(0)),
        (F(1, 4), F(0), F(0)),
    )
    a = sum(w * y**2 for w, x, y in atoms)
    b = sum(w * x**2 for w, x, y in atoms)
    for q in (2, 3, 4):
        moment = sum(w * normalized_moment(x, y, q) for w, x, y in atoms)
        assert a == F(1, 4) and b == F(3, 4)
        assert moment == a

    # b < a: mass a at (1/4,1), remainder at (0,0).
    atoms = ((F(4, 5), F(1, 4), F(1)), (F(1, 5), F(0), F(0)))
    a = sum(w * y**2 for w, x, y in atoms)
    b = sum(w * x**2 for w, x, y in atoms)
    expected = {2: F(1, 5), 3: F(2, 5), 4: F(4, 5)}
    for q in (2, 3, 4):
        moment = sum(w * normalized_moment(x, y, q) for w, x, y in atoms)
        assert moment == expected[q]
        if q == 2:
            assert moment**2 == a * b
        elif q == 3:
            assert moment**4 == b * a**3
        else:
            assert moment == a


def check_best_pure_laplacian_moment() -> None:
    c2 = pointwise_constant_squared(2)
    c3_sq = pointwise_constant_squared(3)
    c4 = F(32, 243)
    # Compare C_2^(1/2) <= C_3^(1/3) <= C_4^(1/4) exactly.
    assert F(1, 3) ** 3 <= c3_sq
    assert c3_sq**2 <= c4**3
    assert c2 == F(1, 9)


def main() -> None:
    check_threshold_optimization()
    check_pointwise_coefficients()
    check_interpolation_exponents()
    pairs = check_time_average_bounds()
    check_sharp_extremizers()
    check_best_pure_laplacian_moment()
    print(
        "PASS: q=2,3,4 threshold optima; sharp pointwise coefficients; "
        f"interpolation; {pairs} exact-rational time-average pairs; "
        "sharp scalar extremizers; q=2 best pure Laplacian constant"
    )


if __name__ == "__main__":
    main()
