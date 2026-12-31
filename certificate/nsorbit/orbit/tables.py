









import multiprocessing
from fractions import Fraction
from math import comb

import numpy as np
from flint import arb, arb_poly, fmpq

from ..arith.precision import working_precision
from .bases import band_width, constant_values, dimension, hermite_values, locate_cell

__all__ = [
    "PRECISION",
    "S_EXPONENT",
    "ELLIPSES",
    "table_pool",
    "exact_arb",
    "arb_to_ball",
    "gauss_legendre_01",
    "gauss_nodes",
    "basis_table_on_cell",
    "radial_weights_on_cell",
    "angular_weights_on_cell",
    "chebyshev_majorant",
    "locate_cell",
    "dimension",
    "band_width",
]

PRECISION = 300


S_EXPONENT = 0


ELLIPSES = (1.2, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 14, 20, 30, 50, 80, 130, 200, 400)

_process_pool = None
_gauss_rules = {}


def table_pool(processes=8):

    global _process_pool
    if _process_pool is None:
        _process_pool = multiprocessing.Pool(processes)
    return _process_pool


def exact_arb(value):

    q = Fraction(value)
    with working_precision(PRECISION):
        return arb(fmpq(q.numerator, q.denominator))


def arb_to_ball(v):

    with working_precision(PRECISION):
        hi = float(v.mid())
        lo = float((v - hi).mid())
        residual = abs(v - hi - lo)
        return (hi, lo, float(residual.upper()) * (1 + 2.0**-50) + 1e-320)


def gauss_legendre_01(N):

    if N not in _gauss_rules:
        with working_precision(PRECISION):
            roots = [arb.legendre_p_root(N, k, weight=True) for k in range(N)]
            roots.reverse()
            _gauss_rules[N] = ([(1 + x) / 2 for (x, _) in roots], [w / 2 for (_, w) in roots])
    return _gauss_rules[N]


def gauss_nodes(a, b, N):

    unit_nodes, unit_weights = gauss_legendre_01(N)
    with working_precision(PRECISION):
        start = exact_arb(a)
        length = exact_arb(Fraction(b) - Fraction(a))
        return ([start + length * v for v in unit_nodes], [length * v for v in unit_weights])


def _basis_values(space, a, b, nodes):

    cell = locate_cell(space, a, b)[0]
    if space[0] == "hs":
        return [hermite_values(space, cell, t) for t in nodes]
    if tuple(space[:3]) != ("bs", (0.0, 1.0), 0):
        raise ValueError("tables exist for Hermite spaces and the constant function")
    return [constant_values() for _ in nodes]


def _radial_rows(p, q, t, values):


    s = 1 - t
    ts = t * s
    ts_prime = 1 - 2 * t
    q_ball = arb(q)

    log_derivative = p * s - q_ball * t
    log_derivative_prime = -(p + q_ball)
    m = t**p * s**q
    Dm_over_m = log_derivative
    DDm_over_m = log_derivative * log_derivative + log_derivative_prime * ts
    DDDm_over_m = (
        log_derivative**3
        + 3 * log_derivative * log_derivative_prime * ts
        + log_derivative_prime * ts * ts_prime
    )
    half = 1 / arb(2)
    rows_of_each_function = []
    for B, B_t, B_tt, B_ttt in zip(*values):
        DB = ts * B_t
        DDB = ts * ts_prime * B_t + ts * ts * B_tt
        DDDB = (ts * ts_prime * ts_prime - 2 * ts * ts) * B_t + 3 * ts * ts * ts_prime * B_tt + ts**3 * B_ttt
        f = m * B
        Df = m * (DB + Dm_over_m * B)
        DDf = m * (DDB + 2 * Dm_over_m * DB + DDm_over_m * B)
        DDDf = m * (DDDB + 3 * Dm_over_m * DDB + 3 * DDm_over_m * DB + DDDm_over_m * B)
        rows_of_each_function.append(
            (
                f,
                Df,
                DDf,
                DDDf,
                (1 - half) * f + half * Df,
                (1 - half) * Df + half * DDf,
                f + half * Df,
            )
        )
    return list(zip(*rows_of_each_function))


def _angular_rows(x, values, factor_derivatives):


    factor_values = [polynomial(x) for polynomial in factor_derivatives]
    function_count = len(values[0])
    return [
        [
            sum(
                (comb(order, j) * factor_values[order - j] * values[j][k] for j in range(order + 1)),
                arb(0),
            )
            for k in range(function_count)
        ]
        for order in range(4)
    ]


def basis_table_on_cell(cell_data):



    axis, space, exponents, a, b, N = cell_data
    with working_precision(PRECISION):
        nodes = gauss_nodes(a, b, N)[0]
        values = _basis_values(space, a, b, nodes)
        if axis == "t":
            table = [_radial_rows(exponents[0], exponents[1], t, f) for t, f in zip(nodes, values)]
        else:
            factor = arb_poly([0, 1]) ** exponents[0] * arb_poly([1, 0, -1]) ** exponents[1]
            factor_derivatives = [factor]
            for _ in range(3):
                factor_derivatives.append(factor_derivatives[-1].derivative())
            table = [_angular_rows(x, f, factor_derivatives) for x, f in zip(nodes, values)]
        balls = [[[arb_to_ball(v) for v in row] for row in at_node] for at_node in table]
        return np.array(balls).transpose(3, 1, 2, 0)


def chebyshev_majorant(f, a, b, n, points, majorant):






    with working_precision(PRECISION):
        lo = exact_arb(a)
        hi = exact_arb(b)
        midpoint = (lo + hi) / 2
        radius = (hi - lo) / 2
        extremes = [(arb(k) / n).cos_pi() for k in range(n + 1)]
        interpolant = arb_poly.interpolate(extremes, [f(midpoint + radius * z) for z in extremes])
        least_bound = None
        for rho in ELLIPSES:
            r = exact_arb(rho)
            semi_major = radius * (r + 1 / r) / 2
            semi_minor = radius * (r - 1 / r) / 2
            M = majorant(midpoint, semi_major, semi_minor)
            if M is None:
                continue
            bound = (4 * M / r**n / (r - 1)).upper()
            if least_bound is None or bound < least_bound:
                least_bound = bound
        if least_bound is None:
            raise ArithmeticError("no Bernstein ellipse with a certified bound")
        return ([interpolant((z - midpoint) / radius) for z in points], arb(least_bound))


def radial_weights_on_cell(cell_data):








    a, b, N, (kt, ks, kd), L0, r_c, degree, signed = cell_data
    with working_precision(PRECISION):
        nodes, weights = gauss_nodes(a, b, N)
        L0 = exact_arb(L0)
        r_c = exact_arb(r_c)
        at_infinity = b == 1
        c = 2 * S_EXPONENT * exact_arb(0)

        def s_power(t):

            if at_infinity:
                return (1 - exact_arb(a)) ** c
            return (1 - t) ** c

        if not ((kt == 0 or a > 0) and (ks == 0 or not at_infinity)):
            raise ArithmeticError("the weight has a pole at r = 0 or r = infinity on this cell")
        scale = L0**2 + r_c**2

        pole_re = r_c**2 / scale
        pole_im = L0 * r_c / scale

        def om(t):
            d = L0**2 * t**2 + r_c**2 * (1 - t) ** 2
            return 1 / (t**kt * (1 - t) ** ks * d**kd)

        def majorant(midpoint, semi_major, semi_minor):
            if kt and not midpoint - semi_major > 0:
                return None
            if ks and not 1 - midpoint - semi_major > 0:
                return None

            gap_re = (abs(pole_re - midpoint) - semi_major).max(arb(0))
            gap_im = (pole_im - semi_minor).max(arb(0))
            gap_squared = gap_re * gap_re + gap_im * gap_im
            if kd and not gap_squared > 0:
                return None
            from_t = 1 / (midpoint - semi_major) ** kt if kt else 1
            from_s = 1 / (1 - midpoint - semi_major) ** ks if ks else 1
            from_d = 1 / (scale * gap_squared) ** kd if kd else 1
            return from_t * from_s * from_d * s_power(midpoint)

        if kt == 0 and ks == 0 and kd == 0:
            interpolated = [s_power(t) for t in nodes]
            error = arb(0)
        else:
            interpolated, error = chebyshev_majorant(
                lambda t: om(t) * s_power(t), a, b, degree, nodes, majorant
            )
        volume = [w * L0**3 * t * t / (1 - t) ** 4 for (t, w) in zip(nodes, weights)]
        if signed == 0:
            return (
                np.array([arb_to_ball(v * (p + error) / om(t)) for (v, p, t) in zip(volume, interpolated, nodes)]).T,
                0.0,
            )
        lo = exact_arb(a)
        hi = exact_arb(b)

        d_largest = max((L0**2 * t**2 + r_c**2 * (1 - t) ** 2).upper() for t in (lo, hi))
        om_least = 1 / (hi**kt * (1 - lo) ** ks * arb(d_largest) ** kd) * (1 - hi) ** c
        return (
            np.array([arb_to_ball(v * p / om(t)) for (v, p, t) in zip(volume, interpolated, nodes)]).T,
            float((error / om_least).upper()) * (1 + 2.0**-50),
        )


def angular_weights_on_cell(cell_data):


    a, b, N, (ky, kv), degree, signed = cell_data
    with working_precision(PRECISION):
        nodes, weights = gauss_nodes(a, b, N)
        if not (ky == 0 or b < 1):
            raise ArithmeticError("the weight has a pole on the axis x = 1")

        def om(x):
            return 1 / ((1 - x) ** ky * (1 + x) ** kv)

        if ky == 0 and kv == 0:
            return (np.array([arb_to_ball(w) for w in weights]).T, 0.0)

        def majorant(midpoint, semi_major, semi_minor):
            if ky and not 1 - midpoint - semi_major > 0:
                return None
            if not 1 + midpoint - semi_major > 0:
                return None
            near_one = 1 / (1 - midpoint - semi_major) ** ky if ky else 1
            return near_one / (1 + midpoint - semi_major) ** kv

        interpolated, error = chebyshev_majorant(om, a, b, degree, nodes, majorant)
        if signed == 0:
            return (
                np.array([arb_to_ball(w * (p + error) / om(x)) for (w, p, x) in zip(weights, interpolated, nodes)]).T,
                0.0,
            )
        plain = [arb_to_ball(w * p / om(x)) for (w, p, x) in zip(weights, interpolated, nodes)]
        relative = error * (1 - exact_arb(a)) ** ky * (1 + exact_arb(b)) ** kv
        return (np.array(plain).T, float(relative.upper()) * (1 + 2.0**-50))
