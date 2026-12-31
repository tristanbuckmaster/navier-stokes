





import functools
import math
import numpy as np
import torch
from math import comb

from ..arith.checks import require
from ..arith.precision import working_precision
from ..arith import range_monitor_torch as monitor

F64, C128 = torch.float64, torch.complex128
DEVICE = torch.device("cuda")


def set_device(device):

    global DEVICE
    DEVICE = torch.device(device)


def to_card(a, dtype=F64):

    a = np.ascontiguousarray(a)
    return torch.as_tensor(a, dtype=dtype, device=DEVICE)


def _vertex_functions(nl, flint):


    m = 2 * nl
    rows = [[comb(j, d) * math.factorial(d) * e ** (j - d) if j >= d else 0 for j in range(m)]
            for e in (-1, 1) for d in range(nl)]
    M = flint.fmpq_mat(m, m, sum(rows, [])).inv()
    return [flint.fmpq_poly([M[j, col] for j in range(m)]) for col in range(m)]


def _bubble(nl, k, flint):


    a = 2 * nl
    fmpq, fmpq_poly = flint.fmpq, flint.fmpq_poly
    jacobi = fmpq_poly([0])
    for i in range(k + 1):
        jacobi += comb(k + a, i) * comb(k + a, k - i) * fmpq_poly([1, 1]) ** i * fmpq_poly([-1, 1]) ** (k - i)
    fact = math.factorial
    h_k = fmpq(2 ** (2 * a + 1) * fact(k + a) * fact(k + a), (2 * k + 2 * a + 1) * fact(k) * fact(k + 2 * a))
    inv_sqrt = fmpq(*float(flint.arb(h_k).rsqrt().mid()).as_integer_ratio())
    return jacobi * fmpq(1, 2 ** k) * fmpq_poly([1, 0, -1]) ** nl * inv_sqrt


@functools.lru_cache(None)
def hermite_legendre_table(nl, p):



    import flint

    with working_precision(300):
        N = p + nl - 1
        vertex = _vertex_functions(nl, flint)
        bubbles = [_bubble(nl, k, flint) for k in range(p - nl - 1)]
        P = [flint.fmpq_poly.legendre_p(k) for k in range(N)]
        table = np.zeros((N, N))
        for col, f in enumerate(vertex[:nl] + bubbles + vertex[nl:]):
            for k in reversed(range(f.degree() + 1)):
                c = f[k] / P[k][k]
                f -= c * P[k]
                table[k, col] = float(flint.arb(c).mid())
            require(f == 0, "every basis function is a combination of P_0, ..., P_deg")
    return table


def derivative_matrix(n):

    D = np.zeros((n, n))
    for k in range(n):
        D[k, k + 1::2] = 2 * k + 1
    return D


def _legendre_values(x, n):
    P = x.new_empty(x.shape + (n,))
    P[..., 0] = 1
    for k in range(1, n):

        P[..., k] = x if k == 1 else (((2 * k - 1) * x) * P[..., k - 1] - (k - 1) * P[..., k - 2]) / k

    monitor.need(P, 2. ** -400, "legendre")
    return P


legendre_values = monitor.wrap(_legendre_values, False)
