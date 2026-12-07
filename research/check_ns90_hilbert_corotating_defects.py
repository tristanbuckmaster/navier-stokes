#!/usr/bin/env python3
"""Exact-rational regression for conditional co-rotating DSS defects.

All checks use explicit failures rather than assert, so they remain active
under Python -O and -OO.
"""
from fractions import Fraction as F

Q = (
    (F(0), F(-1), F(0)),
    (F(1), F(0), F(0)),
    (F(0), F(0), F(1)),
)
IDENTITY = (
    (F(1), F(0), F(0)),
    (F(0), F(1), F(0)),
    (F(0), F(0), F(1)),
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def mm(a, b):
    return tuple(
        tuple(sum((a[i][k] * b[k][j] for k in range(3)), F(0))
              for j in range(3))
        for i in range(3)
    )


def mv(a, x):
    return tuple(
        sum((a[i][j] * x[j] for j in range(3)), F(0))
        for i in range(3)
    )


def vadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def vscale(s, x):
    return tuple(s * a for a in x)


def qpow(n):
    """Exact Q**n; Q has period four."""
    result = IDENTITY
    for _ in range(n % 4):
        result = mm(result, Q)
    return result


def alternating_partial(n):
    return sum((F((-1) ** k, k + 1) for k in range(n)), F(0))


def harmonic(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def fixed_projection(x):
    return (F(0), F(0), x[2])


def check_case(v, b0, n, approximation_terms):
    b = b0
    c = b0
    for k in range(n):
        alpha = F((-1) ** k, k + 1)
        error = vscale(alpha, mv(qpow(k + 1), v))
        defect = mv(qpow(-(k + 1)), error)
        require(defect == vscale(alpha, v),
                "co-rotating defect identity failed")
        b_next = vadd(mv(Q, b), error)
        c_next = vadd(c, defect)
        require(b_next == mv(qpow(k + 1), c_next),
                "co-rotating recurrence identity failed")
        require(mv(qpow(-(k + 1)), b_next) == c_next,
                "inverse co-rotating transform failed")
        b, c = b_next, c_next

    for m in (8, 32, 128):
        s_m = alternating_partial(m)
        s_2m = alternating_partial(2 * m)
        require(F(0) < s_m < F(1),
                "alternating partial sum left (0,1)")
        require(abs(s_2m - s_m) <= F(1, m + 1),
                "alternating-series tail bound failed")

    # N is divisible by four, hence C_N(Q) is exactly P.
    mean = tuple(
        sum(
            (mv(qpow(k), vadd(b0, vscale(alternating_partial(k), v)))[i]
             for k in range(n)),
            F(0),
        ) / n
        for i in range(3)
    )
    target = vadd(
        fixed_projection(b0),
        vscale(alternating_partial(approximation_terms),
               fixed_projection(v)),
    )
    bound = harmonic(n) / n + F(1, approximation_terms + 1)
    require(all(abs(mean[i] - target[i]) <= bound for i in range(3)),
            "finite-window Cesaro tail bound failed")
    require(harmonic(n) > F(5),
            "absolute harmonic norm sum did not grow as expected")


def main():
    b0 = (F(2, 3), F(-5, 7), F(11, 13))
    check_case((F(1), F(0), F(0)), b0, 256, 4096)
    check_case((F(0), F(0), F(1)), b0, 256, 4096)
    print("PASS: conditional co-rotating series, exact recurrence, "
          "and finite-window Cesaro tail bound")


if __name__ == "__main__":
    main()
