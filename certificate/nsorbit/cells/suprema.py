










import ctypes
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
import torch
from torch.nn.functional import pad
from flint import arb, arb_mat

from nsorbit.arith.backends import BallBackend
from nsorbit.arith.balls import compile_kernel
from nsorbit.arith.precision import working_precision
from nsorbit.arith.residue_product import raise_if_fault
from nsorbit.cells.cell_geometry import exact_float
from nsorbit.cells.budgets import UP
from nsorbit.data import require


KAPPA_TRACE_FREE = 3.5 ** .5 * (1 + 1e-15)
KAPPA_GENERAL = 3 / 2 ** .5 * (1 + 1e-15)
DEFAULT_OVERSAMPLING = 5

SUM_ALLOWANCE = 1 + 2 ** -30
SHAPE_VECTOR, SHAPE_MATRIX, SHAPE_SYMMETRIC = 0, 1, 2

BALLS = BallBackend(64)
LEGENDRE_TABLES = {}
ROOTS_OF_UNITY = {}
KERNEL_LIBRARY = {}

KERNEL_SOURCE = Path(__file__).parent / 'kernels' / 'sampled_bound.cu'


def sampling_kernel():

    if 'library' not in KERNEL_LIBRARY:
        KERNEL_LIBRARY['library'] = compile_kernel(KERNEL_SOURCE.read_text())
    return KERNEL_LIBRARY['library']


def legendre_at_chebyshev_zeros(N, D):

    key = (N, D)
    if key not in LEGENDRE_TABLES:
        with working_precision(256):
            rows = []
            for i in range(N):
                x = ((arb(i) * 2 + 1) / (N + N)).cos_pi()
                previous, current = arb(1), x
                legendre = [arb(1), x]
                for a in range(1, D):
                    k = 2 * a + 1

                    previous, current = current, (k * x * current - a * previous) / (a + 1)
                    legendre.append(current)
                rows.append([p * arb(a + a + 1).sqrt() for a, p in enumerate(legendre[:D])])
            LEGENDRE_TABLES[key] = BALLS.table(arb_mat(rows), precision=256)
    return LEGENDRE_TABLES[key]


def roots_of_unity(N):

    if N not in ROOTS_OF_UNITY:
        with working_precision(256):
            angles = [arb(m) * 2 / N for m in range(N)]
            table = BALLS.table(arb_mat([[y.cos_pi(), y.sin_pi()] for y in angles]), precision=256)
        require(float(table.rad.max()) <= 2 ** -99, 'roots of unity enclosed within 2^-99')
        ROOTS_OF_UNITY[N] = table.hi
    return ROOTS_OF_UNITY[N]


def phases(N, multipliers):

    exponents = [[k * s % N for s in range(N)] for k in multipliers]
    return roots_of_unity(N)[device_tensor(exponents)].contiguous()


def device_tensor(entries, dtype=torch.int64):
    return torch.tensor(entries, dtype=dtype, device='cuda')


def stacked_field(fields, harmonics, name):

    def as_complex(x):
        if isinstance(x, torch.Tensor):
            x = x.cpu()
        return torch.as_tensor(np.asarray(x, complex))
    return torch.stack([as_complex(fields[a][name]) for a in harmonics]).to('cuda')


def mirror(harmonics):

    return [harmonics.index((-n, -l)) for (n, l) in harmonics]


def sampled_bound(values, harmonics, N1, N2, shape, complex_field):


    mid, _, rad = values.evaluate().args
    mid = mid.contiguous()
    n_points, n_harmonics, n_components = mid.shape
    l_orders = [l for (_, l) in harmonics]
    l_groups = sorted(set(l_orders))
    n_groups = len(l_groups)
    require(n_components == (9 if shape else 3) and n_groups <= 16
            and l_orders == sorted(l_orders) and l_groups[0] >= 0
            and len(harmonics) == n_harmonics
            and (not complex_field or (n_groups == 1 and N2 == 1)),
            'layout of the sampled field')
    require(n_harmonics < 2 ** 20, 'fewer than 2^20 harmonics in the sampled field')
    phases_theta = phases(N1, [n for (n, _) in harmonics])
    phases_sigma = phases(N2, l_groups)
    group_start = device_tensor([l_orders.index(l) for l in l_groups] + [n_harmonics], torch.int32)

    def run_kernel(mode, upper, lower):
        output_length = 2 if mode else 2 * n_points * ((N1 + 15) // 16)
        out = torch.zeros(output_length, dtype=torch.float64, device='cuda')
        status = sampling_kernel().sampled_bound_launch(
            shape, int(complex_field),
            ctypes.c_void_p(mid.data_ptr()), ctypes.c_void_p(phases_theta.data_ptr()),
            ctypes.c_void_p(phases_sigma.data_ptr()), ctypes.c_void_p(group_start.data_ptr()),
            n_points, n_harmonics, n_groups, N1, N2, mode,
            ctypes.c_double(upper), ctypes.c_double(lower),
            ctypes.c_void_p(out.data_ptr()),
            ctypes.c_void_p(torch.cuda.current_stream().cuda_stream))
        require(status == 0, 'launch of the sampling kernel')
        return out


    chain = (4 * n_harmonics + 3 * n_groups + 16) * 2 ** -53
    per_point = (1.01 * (chain * (mid.real.abs() + mid.imag.abs()) + 2 * rad)).sum(1)
    frobenius_squared = float((per_point * per_point).sum(1).max())
    error = frobenius_squared ** .5 * 2 * SUM_ALLOWANCE + 1e-300

    largest, minus_smallest = run_kernel(0, 0., 0.).reshape(-1, 2).max(dim=0).values.tolist()
    require(math.isfinite(error) and max(largest, minus_smallest) < 1e299, 'finite candidates and error')
    if shape == SHAPE_SYMMETRIC:
        upper, lower = largest, -minus_smallest
    else:
        upper, lower = max(largest, 0.) ** .5, 0.

    for attempt in range(5):
        widening = 1e-6 * 10 ** attempt * (abs(upper) + abs(lower)) + 1e-90
        if float(run_kernel(1, upper + widening, lower - widening)[0]) == 0:
            margin = widening + error + 2e-13 * (abs(upper) + abs(lower) + widening + error)
            return upper + margin, lower - margin
    require(False, 'a widened candidate holds at every sample')


class CellSuprema:


    def __init__(self, box, fields, oversampling=None):
        r1, r2, z1, z2 = box
        self.box = box
        self.h_r, self.h_z = r2 - r1, z2 - z1
        self.harmonics = H = list(fields)
        self.fields = {name: stacked_field(fields, H, name) for name in ('W', 'O', 'S', 'G')}
        d = self.d = self.fields['S'].shape[-1] - 1
        oversampling = self.oversampling = oversampling or DEFAULT_OVERSAMPLING
        require(oversampling >= 2, 'oversampling >= 2')
        n1 = max(abs(a[0]) for a in H)
        n2 = max(abs(a[1]) for a in H)
        n_rz = oversampling * (d + 2)
        self.angles = (max(1, 2 * oversampling * n1), max(1, 2 * oversampling * n2))
        N1, N2 = self.angles

        for i, j in enumerate(mirror(H)):
            require(all(bool((v[i] == v[j].conj()).all()) for v in self.fields.values()),
                    'f_(-n,-l) is the conjugate of f_(n,l): the fields are real')
        S, G = self.fields['S'], self.fields['G']
        require(bool((S == S.swapaxes(1, 2)).all()), 'S is symmetric')


        diagonal = torch.view_as_real(torch.diagonal(G, dim1=1, dim2=2).contiguous())
        g11, g22, g33 = diagonal[..., 0, :], diagonal[..., 1, :], diagonal[..., 2, :]
        pair_sum = g11 + g22
        recovered = pair_sum - g11
        two_sum_error = (g11 - (pair_sum - recovered)) + (g22 - recovered)
        trace_free = not (bool((pair_sum + g33).any()) or bool(two_sum_error.any()))
        self.kappa = KAPPA_TRACE_FREE if trace_free else KAPPA_GENERAL

        cosines = ([math.cos(math.pi * m / (2 * n_rz)) for m in (d + 2, d)]
                   + [math.cos(math.pi * n / N) for (n, N) in ((n1, N1), (n2, N2))])
        self.sampling_factor = UP / (cosines[0] * cosines[1] * cosines[2] * cosines[3])

        require(Fraction(self.h_r) == Fraction(r2) - Fraction(r1)
                and Fraction(self.h_z) == Fraction(z2) - Fraction(z1),
                'the cell lengths are exact')
        table = legendre_at_chebyshev_zeros(n_rz, d + 3)
        with working_precision(256):

            inverse_sqrt_h_r, inverse_sqrt_h_z = [
                BALLS.table(arb_mat([[1 / exact_float(h).sqrt()]]), precision=256)
                for h in (self.h_r, self.h_z)]
            self.legendre_r = (table * inverse_sqrt_h_r).evaluate()
            self.legendre_z = (table[:, :d + 1] * inverse_sqrt_h_z).evaluate()
            self.n_nodes = n_rz

    def coefficients(self, name):

        return pad(self.fields[name], (0, 0, 0, 2))

    def values_at_nodes(self, X):

        D, n_z = X.shape[-2:]
        N = self.n_nodes
        n_harmonics = X.shape[0]
        flattened = X.reshape(-1, D, n_z)
        by_degree_r = BALLS.data(flattened.transpose(0, 1).reshape(D, flattened.shape[0] * n_z))
        at_nodes_r = BALLS.mm(self.legendre_r[:, :D], by_degree_r)
        at_nodes_rz = BALLS.mm(self.legendre_z,
                               at_nodes_r.view(lambda t: t.reshape(t.numel() // n_z, n_z).T))
        return at_nodes_rz.view(
            lambda t: t.reshape(N * N, n_harmonics, t.numel() // (N * N * n_harmonics)))

    def sup(self, C, kind='norm'):

        if not C.any():
            return 0.
        H = self.harmonics
        require(all(bool((C[i] == C[j].conj()).all()) for i, j in enumerate(mirror(H))),
                'the field is real')
        require(kind == 'norm' or bool((C == C.swapaxes(1, 2)).all()), 'the matrix field is symmetric')

        upper_half = [i for i, (n, l) in enumerate(H)
                      if (l > 0 or (l == 0 and n >= 0)) and C[i].any()]
        upper_half.sort(key=lambda i: H[i][1])
        weights = [1. if H[i] == (0, 0) else 2. for i in upper_half]
        X = torch.stack([C[i] * w for i, w in zip(upper_half, weights)])
        if kind == 'norm':
            shape = SHAPE_VECTOR if X.dim() == 4 else SHAPE_MATRIX
        else:
            shape = SHAPE_SYMMETRIC
        upper, lower = sampled_bound(self.values_at_nodes(X), [H[i] for i in upper_half],
                                     *self.angles, shape, False)
        raise_if_fault()
        F = self.sampling_factor
        if kind == 'norm':
            return upper * F * UP

        return (upper + lower) / 2 + F * (upper - lower) / 2 * UP + 1e-13 * (abs(upper) + abs(lower))

    def sup_complex(self, name, l):

        H = self.harmonics
        field = self.fields[name]
        indices = [i for i, a in enumerate(H) if a[1] == l and field[i].any()]
        if not indices:
            return 0.
        X = field[indices]
        N1 = max(1, 2 * self.oversampling * max(abs(a[0]) for a in H))
        shape = SHAPE_VECTOR if X.dim() == 4 else SHAPE_MATRIX
        upper = sampled_bound(self.values_at_nodes(X), [(H[i][0], 0) for i in indices],
                              N1, 1, shape, True)[0]
        raise_if_fault()
        return upper * self.sampling_factor * UP

    def constants(self):

        H = self.harmonics
        mean_mask = torch.zeros(len(H), dtype=torch.complex128, device='cuda')
        if (0, 0) in H:
            mean_mask[H.index((0, 0))] = 1

        def restrict(C, m):
            return C * m.reshape(-1, *[1] * (C.dim() - 1))

        S, G = self.coefficients('S'), self.coefficients('G')
        return {
            'lambda': self.sup(S, 'max'),
            'lambda_prime': max(self.sup(restrict(S, 1 - mean_mask), 'max'), 0.),
            'g0': self.sup(restrict(G, mean_mask)),
            'g_prime': self.sup(restrict(G, 1 - mean_mask)),
            'W': self.sup(self.coefficients('W')),
            'Omega': self.sup(self.coefficients('O')),
            'kappa': self.kappa,
        }
