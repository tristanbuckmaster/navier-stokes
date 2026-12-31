









import math

import numpy as np
import torch

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require

F64 = torch.float64
C128 = torch.complex128
ROUND_UP = 1 + 1e-12
INF = math.inf


ELLIPSES = (1.35, 1.7, 2.3, 3.2, 5.0, 8.0, 14.0)

PARTS = dict(W=slice(0, 3), omega=slice(3, 6), gradW=slice(6, 15), gradomega=slice(15, 24))



SCALING = dict(W=(-1, -1, 0), omega=(0, -2, 1), gradW=(0, -2, 1), gradomega=(1, -3, 2))


SYMMETRIC_PAIRS = tuple((a, b) for a in range(3) for b in range(a, 3))

POTENTIALS = ('lam', 'omega_sup', 'gradomega_sup', 'gradomega_nonmean_sup', 'g0',
              'V_plus', 'V_minus', 'strain_opnorm', 'W_sup', 'gradomega_unscaled')

REL_TOL = 1e-4
OVERSAMPLING = 8.
N_MAX = 64
ANGLE_FACTOR = 24
ANGLE_FACTOR_2 = 10
ANGLE_BATCH = 16
MEMORY = 1.5e8
L_TORUS = 2
Z_NEAR = 8.
THRESHOLD_NEAR = .003
THRESHOLD_FAR = .05
THRESHOLD_TAIL = 1e-3

_WIDEN = 1 + 1e-9
_QUIET = dict(divide='ignore', invalid='ignore')


def _up(v):
    return v * ROUND_UP


def _card(values, dtype=F64, device=None):
    return torch.as_tensor(np.ascontiguousarray(values), dtype=dtype, device=device)


def ellipse_arcs(rho, n=32):





    angles = (np.arange(n) + .5) * math.pi / n
    a = (rho + 1 / rho) / 2
    b = (rho - 1 / rho) / 2
    cos_k, sin_k = np.cos(angles), np.sin(angles)
    return a * cos_k + 1j * b * sin_k, _up(a * math.pi / n / 2)


def bernstein_radius(centre, radius):


    foci_sum = abs(centre - 1) + abs(centre + 1)
    h = np.maximum(_up(foci_sum / 2 + radius), 1.)
    return _up(h + np.sqrt(h * h - 1))


def _floor_at_zero(gap):

    least = gap.min(1)
    return np.where(gap.min(1) > 0, least, 0.) / ROUND_UP


def t_bounds(ta, tb, t0, t1, L0, rc):



    centre = (ta + tb) / 2
    spread = _up((tb - ta) / 2)
    mid_cell, half_cell = (t0 + t1) / 2, (t1 - t0) / 2
    c2 = L0 * L0 + rc * rc

    pole = rc * (rc + 1j * L0) / c2
    pole_bar = pole.conjugate()
    names = ('ellR', 't_up', 's_up', 't_inv', 's_inv', 'd_inv')
    table = {name: [] for name in names}
    col_c, col_h = centre[:, None], spread[:, None]
    with np.errstate(**_QUIET):
        for rho in ELLIPSES:
            arc_c, arc_r = ellipse_arcs(rho)
            T = col_c + col_h * arc_c[None]
            R = col_h * arc_r
            rho_sum = rho + 1 / rho
            A = rho_sum / 2 * _WIDEN
            zp = (pole - centre) / spread
            modT, mod1T = abs(T), abs(1 - T)
            table['ellR'].append(bernstein_radius((T - mid_cell) / half_cell, R / half_cell).max(1))
            table['t_up'].append(_up((modT + R).max(1)))
            table['s_up'].append(_up((mod1T + R).max(1)))
            inner_t = centre - spread * A > 0
            table['t_inv'].append(_up(np.where(inner_t, 1 / _floor_at_zero(modT - R), INF)))
            inner_s = centre + spread * A < 1
            table['s_inv'].append(_up(np.where(inner_s, 1 / _floor_at_zero(mod1T - R), INF)))

            outside = abs(zp - 1) + abs(zp + 1) > rho_sum * _WIDEN
            denominator = c2 * _floor_at_zero(abs(T - pole) - R) * _floor_at_zero(abs(T - pole_bar) - R)
            table['d_inv'].append(_up(np.where(outside, 1 / denominator, INF)))


        t_star = np.clip(pole.real, ta, tb)
        d_least = L0 * L0 * t_star * t_star + rc * rc * (1 - t_star) ** 2
        segment = dict(
            ellR=np.ones_like(ta) * _WIDEN,
            t_up=_up(tb),
            s_up=_up(1 - ta),
            t_inv=_up(np.where(ta > 0, 1 / np.where(ta > 0, ta, 1.), INF)),
            s_inv=_up(np.where(tb < 1, 1 / np.where(tb < 1, 1 - tb, 1.), INF)),
            d_inv=_up(1 / d_least),
        )
    return {name: np.array(rows) for name, rows in table.items()}, segment


def theta_bounds(ha, hb, x0, x1):



    centre = (ha + hb) / 2
    spread = _up((hb - ha) / 2)
    mid_cell, half_cell = (x0 + x1) / 2, (x1 - x0) / 2
    table = {name: [] for name in ('ellR', 'q_up', 'q_inv', 'x_up')}
    col_c, col_h = centre[:, None], spread[:, None]
    with np.errstate(**_QUIET):
        for rho in ELLIPSES:
            arc_c, arc_r = ellipse_arcs(rho)
            TH = col_c + col_h * arc_c[None]
            R = col_h * arc_r

            RX = _up(R * np.cosh(abs(TH.imag) + R))
            A = (rho + 1 / rho) / 2 * _WIDEN
            q = abs(np.sin(TH))
            cos_th = np.cos(TH)
            table['ellR'].append(bernstein_radius((cos_th - mid_cell) / half_cell, RX / half_cell + 1e-14).max(1))
            table['q_up'].append(_up((q + RX).max(1)))
            table['x_up'].append(_up((abs(cos_th) + RX).max(1)))

            away = (centre - spread * A > 0) & (centre + spread * A < math.pi)
            table['q_inv'].append(_up(np.where(away, 1 / _floor_at_zero(q - RX), INF)))
        segment = dict(
            ellR=np.ones_like(ha) * _WIDEN,
            q_up=_up(np.sin(np.minimum(hb, math.pi / 2))) + 1e-300,
            q_inv=_up(np.where(ha > 0, 1 / np.where(ha > 0, np.sin(ha), 1.), INF)),
            x_up=_up(np.cos(ha)),
        )
    return {name: np.array(rows) for name, rows in table.items()}, segment


def power_bound(U, I, e):

    positive_part = e.clamp(min=0)
    negative_part = (-e).clamp(min=0)
    return torch.where(e >= 0, U ** positive_part, I ** negative_part)


def chebyshev_values(x, n):

    T = [torch.ones_like(x), x]
    two_x = 2 * x
    while len(T) < n:
        T.append(two_x * T[-1] - T[-2])
    return torch.stack(T[:n], -1)


def chebyshev_zeros(m):

    odd = 2 * np.arange(m) + 1
    return -np.cos(odd * math.pi / (2 * m))


def extreme_eigenvalues(S):


    s11, s12, s13, s22, s23, s33 = S
    largest_entry = torch.stack([v.abs().amax() for v in S]).amax()
    monitor.need(largest_entry[None], 1e-100, 'extreme_eigenvalues')
    with monitor.free():
        m = (s11 + s22 + s33) / 3
        e11, e22, e33 = s11 - m, s22 - m, s33 - m
        off = s12 * s12 + s13 * s13 + s23 * s23
        p = torch.sqrt((e11 ** 2 + e22 ** 2 + e33 ** 2 + 2 * off) / 6).clamp_min(1e-300)

        b11, b22, b33 = e11 / p, e22 / p, e33 / p
        b12, b13, b23 = s12 / p, s13 / p, s23 / p
        det_B = b11 * (b22 * b33 - b23 * b23) - b12 * (b12 * b33 - b23 * b13) + b13 * (b12 * b23 - b22 * b13)
        phi = torch.acos(torch.clamp(det_B / 2, -1, 1)) / 3
        two_p = 2 * p
        return m + two_p * torch.cos(phi), m + two_p * torch.cos(phi + 2 * math.pi / 3)


def _between(grid, lo, hi):
    return grid[(grid >= lo) & (grid <= hi)]


class _Cell:




    def __init__(self, geometry, cell, i, j, t_grid, x_grid, device):
        self.dev = device
        self.cell = cell
        self.L0, self.rc = geometry['L0'], geometry['r_c']
        mesh_t, mesh_x = geometry['t_mesh'], geometry['x_mesh']
        self.t0, self.t1 = mesh_t[i], mesh_t[i + 1]
        self.x0, self.x1 = mesh_x[j], mesh_x[j + 1]
        st = _between(t_grid, self.t0, self.t1)
        sx = _between(x_grid, self.x0, self.x1)
        corners = st[0] == self.t0 and st[-1] == self.t1 and sx[0] == self.x0 and sx[-1] == self.x1
        require(corners, 'the grid contains the corners of every cell')
        self.ta, self.tb = st[:-1], st[1:]

        left, right = sx[:-1], sx[1:]
        theta_low = np.maximum(np.arccos(np.minimum(right, 1.)) * (1 - 1e-13) - 1e-13, 0.)
        self.ha = np.where(right == 1, 0., theta_low)
        self.hb = np.minimum(np.arccos(left) * (1 + 1e-13) + 1e-13, math.pi / 2 + 1e-12)
        self.ns = len(self.ta)
        self.nx = len(self.ha)

    def zeros(self, *shape):
        return torch.zeros(shape + (self.ns, self.nx), dtype=F64, device=self.dev)


def _sub_cell_suprema(geometry, modes, cell, i, j, t_grid, x_grid, a_frame, device):










    K = _Cell(geometry, cell, i, j, t_grid, x_grid, device)
    L0, rc = K.L0, K.rc
    t0, t1, x0, x1 = K.t0, K.t1, K.x0, K.x1
    ta, tb, ha, hb = K.ta, K.tb, K.ha, K.hb
    ns, nx = K.ns, K.nx
    card = device

    def as_t(data, dt=F64):
        return _card(data, dt, card)

    def zero_grid(*shape):
        return torch.zeros(shape, dtype=F64, device=card)

    zero_field = {p: np.full((ns, nx), 0.) for p in POTENTIALS}
    c_frame = math.sqrt(.5 + a_frame * a_frame) * ROUND_UP
    if cell is None or len(cell['idx']) == 0:

        speed = L0 * tb * math.sqrt(.25 + a_frame * a_frame) * ROUND_UP
        zero_field['V_plus'][:] = speed[:, None]
        zero_field['V_minus'][:] = speed[:, None]
        return zero_field, None, np.ones((ns, nx), bool), {}, (0, 0, 0, 0)


    sel = np.asarray(cell['idx'])
    beta = np.asarray(modes)[sel]
    nh = len(sel)
    require(getattr(cell['C'], 'dtype', None) == np.complex128,
            'coefficients given as complex128 arrays on the host')
    coef = as_t(cell['C'], C128)
    expo = as_t(cell['ex'])
    e_top = as_t(cell['e']) + 0.
    nct, ncx = coef.shape[-2], coef.shape[-1]
    is_zero = (coef.abs().sum((2, 3)) == 0) & (e_top == 0)
    expo = torch.where(is_zero[..., None], as_t([1., 3., 0., 0.])[None, None], expo)
    absC = coef.abs() * (1 + 1e-13)
    weight = as_t(np.where((beta[:, 0] == 0) & (beta[:, 1] == 0), 1., 2.))

    ellipse_t, segment_t = t_bounds(ta, tb, t0, t1, L0, rc)
    ellipse_x, segment_x = theta_bounds(ha, hb, x0, x1)
    ellipse_t = {k: as_t(v) for k, v in ellipse_t.items()}
    segment_t = {k: as_t(v) for k, v in segment_t.items()}
    ellipse_x = {k: as_t(v) for k, v in ellipse_x.items()}
    segment_x = {k: as_t(v) for k, v in segment_x.items()}
    rho = as_t(ELLIPSES)
    offset = torch.zeros((24, 3), dtype=F64, device=card)
    for p, cs in PARTS.items():
        offset[cs] = as_t(SCALING[p])

    def rss(v, dim=1):

        return (v ** 2).sum(dim).sqrt()

    def geo(n):

        return rho ** -float(n) / (rho - 1)

    def prefactor_bounds(reg, ang, unscaled):

        pt, ps, pd, pq = (expo[:, :, k] for k in range(4))
        if not unscaled:
            pt = pt + offset[None, :, 0]
            ps = ps + offset[None, :, 1]

        def expand_to(v, ref):
            return v.reshape(v.shape + (1,) * ref.dim())

        up = reg['t_up']
        ft = (power_bound(up, reg['t_inv'], expand_to(pt, up))
              * power_bound(reg['s_up'], reg['s_inv'], expand_to(ps, up))
              * reg['d_inv'] ** expand_to(pd, up))
        if not unscaled:
            ft = ft * (L0 ** offset[:, 2]).reshape((1, 24) + (1,) * up.dim())
        fq = power_bound(ang['q_up'], ang['q_inv'], expand_to(2 * pq, ang['q_up']))
        return ft, fq

    def ks(n):
        return torch.arange(n, device=card, dtype=F64)


    row_t = absC.sum(3)
    row_x = absC.sum(2)
    row_t[..., -1] += e_top
    row_x[..., -1] += e_top

    def ellipse_majorants(unscaled=False):

        ft, _ = prefactor_bounds(ellipse_t, segment_x, unscaled)
        ft_seg, fq_seg = prefactor_bounds(segment_t, segment_x, unscaled)
        _, fq = prefactor_bounds(segment_t, ellipse_x, unscaled)
        maj_t = ft * torch.einsum('kca,rsa->kcrs', row_t, ellipse_t['ellR'][..., None] ** ks(nct))
        maj_x = fq * torch.einsum('kcb,rsb->kcrs', row_x, ellipse_x['ellR'][..., None] ** ks(ncx))
        widen = max(1 + 1e-5, 1 + 8 * max(nct, ncx) ** 2 * 3e-13 / min((x1 - x0) / 2, (t1 - t0) / 2))
        return maj_t * widen, fq_seg, maj_x * widen, ft_seg

    maj_t, fq_seg, maj_x, ft_seg = ellipse_majorants()

    def cheb_tail(maj, n):

        return (2 * maj * geo(n)[None, None, :, None]).amin(2) * ROUND_UP

    def amplitudes(tnode, hnode):

        xi = (tnode - (t0 + t1) / 2) / ((t1 - t0) / 2)
        eta = (torch.cos(hnode) - (x0 + x1) / 2) / ((x1 - x0) / 2)
        cheb_t = chebyshev_values(xi, nct).to(C128)
        cheb_x = chebyshev_values(eta, ncx).to(C128)
        R = torch.einsum('pa,kcab,rb->kcpr', cheb_t, coef, cheb_x)
        pt, ps, pd, pq = (expo[:, :, k, None] for k in range(4))
        s = 1 - tnode
        d = L0 * L0 * tnode * tnode + rc * rc * s * s
        ft = torch.exp((pt + offset[None, :, 0, None]) * torch.log(tnode)
                       + (ps + offset[None, :, 1, None]) * torch.log(s)
                       - pd * torch.log(d)) * (L0 ** offset[:, 2])[None, :, None]
        fq = torch.exp(2 * pq * torch.log(torch.sin(hnode)))
        return R * ft[..., None] * fq[:, :, None, :], ft, fq


    with monitor.free():
        t10 = as_t(t0 + (t1 - t0) * (chebyshev_zeros(10) + 1) / 2)
        h10 = as_t(ha[-1] + (hb[0] - ha[-1]) * (chebyshev_zeros(10) + 1) / 2)
        amp10, _, _ = amplitudes(t10, h10)
        scale = {p: float((rss(amp10[:, cs].abs()) * weight[:, None, None]).sum(0).max())
                 for p, cs in PARTS.items()}
        low_l = as_t((np.abs(beta[:, 1]) >= 1) & (np.abs(beta[:, 1]) <= L_TORUS), torch.bool)
        if bool(low_l.any()):
            share_low = max(float(((rss(amp10[:, cs].abs()) * weight[:, None, None])[low_l]).sum(0).max())
                            / max(scale[p], 1e-300) for p, cs in PARTS.items())
        else:
            share_low = 0.
        share = torch.stack([rss(amp10[:, cs].abs()).amax((1, 2)) * weight / max(scale[p], 1e-300)
                             for p, cs in PARTS.items()]).amax(0).cpu().numpy()
        del amp10

    def choose_degree(maj, other):

        for n in range(4, N_MAX + 1, 2):
            tl = cheb_tail(maj, n)
            tnorm = {p: rss(tl[:, cs]) for p, cs in PARTS.items()}
            if all(float(((tnorm[p] * weight[:, None]).sum(0)).max()) <= INF
                   and float((rss(tl[:, cs] * other[:, cs].amax(2, keepdim=True)) * weight[:, None]).sum(0).max())
                   <= REL_TOL * scale[p] + 1e-300
                   for p, cs in PARTS.items()):
                return n
        return N_MAX

    with monitor.free():
        n_t = choose_degree(maj_t, fq_seg)
        n_x = choose_degree(maj_x, ft_seg)
    rest_t = cheb_tail(maj_t, n_t)
    rest_x = cheb_tail(maj_x, n_x)
    m_t = math.ceil(OVERSAMPLING * n_t) + 1
    m_x = math.ceil(OVERSAMPLING * n_x) + 1
    least_t, least_x = float(((tb - ta) / 2).min()), float(((hb - ha) / 2).min())
    require(all(0 < w < math.inf for w in (least_t, least_x)), 'the least half widths finite and > 0')
    kappa = 2e-15 * ((2 * n_t) ** 2 * max(1., 1. / least_t) + (2 * n_x) ** 2 * max(1., 2. / least_x))
    require(kappa < 1e-6, 'displacement of the nodes kappa < 1e-6')
    ez_t = ROUND_UP * (1 + 4 * kappa) / math.cos(math.pi * n_t / (2 * m_t))
    ez_x = ROUND_UP / math.cos(math.pi * n_x / (2 * m_x))
    rest_tq = rest_t[:, :, :, None] * fq_seg[:, :, None, :]
    rest_xq = rest_x[:, :, None, :] * ft_seg[:, :, :, None]

    def ehlich_zeller(at_nodes, rnd, err1, err2):

        return (ez_t * (ez_x * (at_nodes + rnd + err2) + err2 + err1) + err1) * ROUND_UP

    def frob(tl, cs):
        return rss(tl[:, cs])

    cz_t = as_t(chebyshev_zeros(m_t))
    cz_x = as_t(chebyshev_zeros(m_x))

    grow = (1e-12 + (4e-16 * t1 / ((t1 - t0) / 2) + 1e-15) * ks(nct)[:, None] ** 2
            + (4e-16 / ((x1 - x0) / 2) + 1e-15) * ks(ncx)[None, :] ** 2)
    eval_err = (absC * grow).sum((2, 3)) * 4 + absC.sum((2, 3)) * 1e-12 + e_top
    t_nodes = as_t((ta + tb) / 2)[:, None] + as_t((tb - ta) / 2)[:, None] * cz_t[None]
    th_nodes = as_t((ha + hb) / 2)[:, None] + as_t((hb - ha) / 2)[:, None] * cz_x[None]
    th_nodes = th_nodes.clamp(min=1e-300)


    near = L0 * t0 / (1 - t0) * x0 < Z_NEAR
    largest_level = int(L_TORUS) if ((near and share_low > THRESHOLD_NEAR) or share_low > THRESHOLD_FAR) else 0
    sampled = np.where(np.abs(beta[:, 1]) <= largest_level)[0]
    by_j1 = sampled[np.argsort(-np.abs(beta[sampled, 0] - beta[sampled, 1]), kind='stable')]
    by_j1 = by_j1[(beta[by_j1] != 0).any(1)]

    sampled = np.setdiff1d(sampled, by_j1[np.cumsum(share[by_j1]) <= THRESHOLD_TAIL])
    mean_at = [k for k in sampled if beta[k, 0] == 0 and beta[k, 1] == 0]
    j1max = int(np.abs(beta[sampled, 0] - beta[sampled, 1]).max()) if len(sampled) else 0
    largest_level = int(np.abs(beta[sampled, 1]).max()) if len(sampled) else 0
    n_a1 = max(int(ANGLE_FACTOR) * j1max, 1)
    n_a2 = max(int(ANGLE_FACTOR_2) * largest_level, 1)
    fac1 = ROUND_UP / math.cos(math.pi * j1max / n_a1) if j1max else 1.
    fac2 = ROUND_UP / math.cos(math.pi * largest_level / n_a2) if largest_level else 1.
    single = (largest_level == 0)
    require((n_a1 > 2 * j1max or j1max == 0) and (n_a2 > 2 * largest_level or largest_level == 0), 'N > 2J samples in each angle')
    require(m_t > n_t and m_x > n_x, 'm_i > n_i Chebyshev zeros')
    require(1 <= fac1 < 2 and 1 <= fac2 < 2 and 1 <= ez_t < 2 and 1 <= ez_x < 2, 'sampling factors in [1, 2)')
    outside = np.setdiff1d(np.arange(nh), sampled)


    node_h = {p: zero_grid(nh, ns, nx) for p in PARTS}
    rnd_h = {p: zero_grid(nh, ns, nx) for p in PARTS}
    FIELDS = ('omega', 'gradomega', 'gradomega_nonmean', 'V_plus', 'V_minus', 'W')
    at_node = {k: K.zeros() for k in FIELDS}
    at_node['lam_max'] = torch.full((ns, nx), -INF, dtype=F64, device=card)
    at_node['lam_min'] = at_node['lam_max'].clone()
    at_dev = {k: K.zeros() for k in FIELDS + ('strain',)}
    at_a2 = {p: K.zeros() for p in PARTS}
    at_centre = {k: K.zeros() for k in FIELDS}
    at_centre['lam_max'] = at_node['lam_max'].clone()
    at_centre['lam_min'] = at_node['lam_max'].clone()
    chunk = max(1, min(nx, int(MEMORY / (nh * 24 * m_t * m_x))))
    sampled_t = as_t(sampled, torch.long)
    j_one = as_t(beta[sampled, 0] - beta[sampled, 1])
    w_s = weight[sampled_t]
    lvls = sorted(set(beta[sampled, 1].tolist()))
    groups = [as_t(np.where(beta[sampled, 1] == l)[0], torch.long) for l in lvls]
    n_a1f = 8 * n_a1 if j1max else 1
    n_a2f = 4 * n_a2 if largest_level else 1
    fac_fine = ((ROUND_UP / math.cos(math.pi * j1max / n_a1f) if j1max else 1.)
                * (ROUND_UP / math.cos(math.pi * largest_level / n_a2f) if largest_level else 1.))

    def alpha2_table(N):

        if len(sampled) == 0:
            return None
        al2 = 2 * math.pi * torch.arange(N, device=card, dtype=F64) / N
        return torch.cat([torch.stack([torch.cos(l * al2) for l in lvls], 1),
                          torch.stack([-torch.sin(l * al2) for l in lvls], 1)], 1)

    tab_f = alpha2_table(n_a2f)
    tab = alpha2_table(n_a2)

    def alpha1_sums(al1, Z):

        phase = torch.exp(1j * al1[:, None] * j_one[None]) * w_s[None]
        return torch.stack([torch.einsum('aj,jc...->ac...', phase[:, grp], Z[grp]) for grp in groups])

    def torus_values(per_level, tabl):

        flat = tabl @ torch.cat([per_level.real, per_level.imag]).reshape(2 * len(lvls), -1)
        return flat.view((tabl.shape[0] * per_level.shape[1],) + tuple(per_level.shape[2:]))

    def sym_part(grad):

        return [.5 * (grad[:, 3 * u + v] + grad[:, 3 * v + u]) for u, v in SYMMETRIC_PAIRS]

    def enlarge(acc, k, ia, c0, c1, v):
        acc[k][ia, c0:c1].copy_(torch.maximum(acc[k][ia, c0:c1], v))

    def peak(v):

        return v.amax((0, 1, 3))

    def peak_rss(v):
        return peak((v ** 2).sum(1)).sqrt()

    def top_rss(v):
        return (v ** 2).sum(1).amax(0).sqrt()

    def sq3(u, v, w):
        return u ** 2 + v ** 2 + w ** 2

    s_om = PARTS['omega']
    s_go = PARTS['gradomega']
    s_gw = PARTS['gradW']
    s_w = PARTS['W']

    for ia in range(ns):
        for c0 in range(0, nx, chunk):
            c1 = min(nx, c0 + chunk)
            nc = c1 - c0
            amp, ft, fq = amplitudes(t_nodes[ia], th_nodes[c0:c1].reshape(-1))
            amp = amp.view(nh, 24, m_t, nc, m_x)
            rnd_n = (eval_err[:, :, None, None] * ft.amax(2)[:, :, None, None]
                     * fq.view(nh, 24, nc, m_x).amax(3)[:, :, None, :])
            for p, cs in PARTS.items():
                node_h[p][:, ia, c0:c1] = rss(amp[:, cs].abs()).amax((1, 3))
                rnd_h[p][:, ia, c0:c1] = rss(rnd_n[:, cs, 0])
            if len(sampled) == 0:
                continue

            amp_s = amp[sampled_t]
            tcol = t_nodes[ia][:, None, None]
            scol = 1 - tcol
            Qrow = torch.sin(th_nodes[c0:c1])[None]
            xrow = torch.cos(th_nodes[c0:c1])[None]

            yv = [L0 * tcol * Qrow / 2, L0 * tcol * Qrow * a_frame, L0 * tcol * xrow / 2]
            if mean_at:
                mean_go = amp_s[[list(sampled).index(k) for k in mean_at]][:, s_go].real.sum(0)
            else:
                mean_go = zero_grid(9, m_t, nc, m_x)
            tss = tcol * scol * scol
            with monitor.free():

                amp_c = torch.cat([amp_s, tss[None, None] * amp_s[:, s_w]], 1).mean((2, 4))
                mean_go_c = mean_go.mean((1, 3))
                yv_c = [y.expand(m_t, nc, m_x).mean((0, 2)) for y in yv]


            nfine = max(1, int(3e7 / (n_a2f * 27 * nc)))
            for b0 in (range(0, n_a1f, nfine) if single else ()):
                al = 2 * math.pi * torch.arange(b0, min(n_a1f, b0 + nfine), device=card, dtype=F64) / n_a1f
                fc = torus_values(alpha1_sums(al, amp_c), tab_f)
                enlarge(at_centre, 'omega', ia, c0, c1, top_rss(fc[:, s_om]))
                enlarge(at_centre, 'gradomega', ia, c0, c1, top_rss(fc[:, s_go]))
                enlarge(at_centre, 'gradomega_nonmean', ia, c0, c1, top_rss(fc[:, s_go] - mean_go_c))
                enlarge(at_centre, 'W', ia, c0, c1, top_rss(fc[:, s_w]))
                la, mu = extreme_eigenvalues(sym_part(fc[:, s_gw]))
                enlarge(at_centre, 'lam_max', ia, c0, c1, la.amax(0))
                enlarge(at_centre, 'lam_min', ia, c0, c1, (-mu).amax(0))
                for k, sgn in (('V_plus', -1.), ('V_minus', 1.)):
                    vel = sq3(fc[:, 24] + yv_c[0], fc[:, 25] + sgn * yv_c[1], fc[:, 26] + yv_c[2])
                    enlarge(at_centre, k, ia, c0, c1, vel.amax(0).sqrt())


            nbatch = max(1, min(int(ANGLE_BATCH), int(1.2e8 / (n_a2 * 24 * m_t * nc * m_x))))
            for b0 in range(0, n_a1, nbatch):
                al = 2 * math.pi * torch.arange(b0, min(n_a1, b0 + nbatch), device=card, dtype=F64) / n_a1
                per_level = alpha1_sums(al, amp_s)
                vals = torus_values(per_level, tab)
                if not single:

                    mean2 = per_level[lvls.index(0)].real if 0 in lvls else torch.zeros_like(per_level[0].real)
                    dev2 = vals.view((n_a2,) + tuple(mean2.shape)) - mean2[None]
                    for p, cs in PARTS.items():
                        at_a2[p][ia, c0:c1].copy_(torch.maximum(
                            at_a2[p][ia, c0:c1], (dev2[:, :, cs] ** 2).sum(2).amax((0, 1, 2, 4)).sqrt()))
                    del dev2, mean2
                del per_level
                if single:

                    vc = torus_values(alpha1_sums(al, amp_c), tab)[:, :, None, :, None]
                    for k, cs in (('omega', s_om), ('gradomega', s_go), ('W', s_w)):
                        enlarge(at_dev, k, ia, c0, c1, peak_rss(vals[:, cs] - vc[:, cs]))
                    enlarge(at_dev, 'gradomega_nonmean', ia, c0, c1,
                            peak_rss(vals[:, s_go] - mean_go - vc[:, s_go] + mean_go_c[None, :, None, :, None]))
                    la, mu = extreme_eigenvalues(sym_part(vals[:, s_gw] - vc[:, s_gw]))
                    enlarge(at_dev, 'strain', ia, c0, c1, peak(torch.maximum(la, -mu)))
                enlarge(at_node, 'omega', ia, c0, c1, peak_rss(vals[:, s_om]))
                enlarge(at_node, 'gradomega', ia, c0, c1, peak_rss(vals[:, s_go]))
                enlarge(at_node, 'gradomega_nonmean', ia, c0, c1, peak_rss(vals[:, s_go] - mean_go))
                enlarge(at_node, 'W', ia, c0, c1, peak_rss(vals[:, s_w]))
                la, mu = extreme_eigenvalues(sym_part(vals[:, s_gw]))
                enlarge(at_node, 'lam_max', ia, c0, c1, peak(la))
                enlarge(at_node, 'lam_min', ia, c0, c1, peak(-mu))
                wv = vals[:, s_w]
                for k, sgn in (('V_plus', -1.), ('V_minus', 1.)):
                    u0 = tss * wv[:, 0] + yv[0]
                    u1 = tss * wv[:, 1] + sgn * yv[1]
                    u2 = tss * wv[:, 2] + yv[2]
                    enlarge(at_node, k, ia, c0, c1, peak(sq3(u0, u1, u2)).sqrt())
                    if single:
                        d0 = tss * wv[:, 0] + yv[0] - vc[:, 24] - yv_c[0][None, None, :, None]
                        d1 = tss * wv[:, 1] + sgn * (yv[1] - yv_c[1][None, None, :, None]) - vc[:, 25]
                        d2 = tss * wv[:, 2] + yv[2] - vc[:, 26] - yv_c[2][None, None, :, None]
                        enlarge(at_dev, k, ia, c0, c1, peak(sq3(d0, d1, d2)).sqrt())
            del amp, amp_s, vals, wv


    bound_h = {p: ehlich_zeller(node_h[p], rnd_h[p], frob(rest_tq, cs), frob(rest_xq, cs))
               for p, cs in PARTS.items()}

    def weighted(v, grp):
        return (v[grp] * weight[grp][:, None, None]).sum(0) if len(grp) else zero_grid(ns, nx)

    out_t = as_t(outside, torch.long)
    out_sum = {p: weighted(bound_h[p], out_t) for p in PARTS}
    err = {p: (weighted(rnd_h[p], sampled_t), weighted(frob(rest_tq, cs), sampled_t),
               weighted(frob(rest_xq, cs), sampled_t))
           for p, cs in PARTS.items()}
    err_ctr = {p: weighted(node_h[p], sampled_t) * 1e-11 for p in PARTS}
    err_a2 = {p: (fac2 - 1) * (at_a2[p] * (1 + 1e-9) + err[p][0]) for p in PARTS}

    def field_bound(k, p):

        e0, e1, e2 = err[p]
        sampled_bound = ehlich_zeller(fac1 * ((at_node[k] + err_a2[p]) * (1 + 1e-11) + e0), 0., e1, e2)
        centred_bound = (fac_fine * (at_centre[k] * (1 + 1e-11) + err_ctr[p])
                         + ehlich_zeller(fac1 * (at_dev[k] * (1 + 1e-11) + e0 + err_ctr[p]), 0., e1, e2))
        if single:
            sampled_bound = torch.minimum(sampled_bound, centred_bound)
        return sampled_bound + out_sum[p]

    pot = {}
    pot['omega_sup'] = field_bound('omega', 'omega')
    pot['gradomega_sup'] = field_bound('gradomega', 'gradomega')
    pot['gradomega_nonmean_sup'] = field_bound('gradomega_nonmean', 'gradomega')
    pot['g0'] = weighted(bound_h['gradomega'], as_t(mean_at, torch.long))
    e_gw = err['gradW']
    a_gw = err_a2['gradW']

    def lam_bound(la, mu, form, extra):

        spread = 2e-7 * (la.abs() + mu.abs())
        return (la - mu) / 2 + spread + form((la + mu).clamp(min=0) / 2 * (1 + 1e-11) + spread + extra)

    lam = lam_bound(at_node['lam_max'], at_node['lam_min'],
                    lambda v: ehlich_zeller(fac1 * v, 0., e_gw[1], e_gw[2]), e_gw[0] + a_gw)
    pot['lam'] = (lam + out_sum['gradW']).clamp(min=0)
    opnorm = (torch.maximum(at_node['lam_max'], at_node['lam_min']) + a_gw) * (1 + 4e-7) + e_gw[0]
    pot['strain_opnorm'] = ehlich_zeller(fac1 * opnorm, 0., e_gw[1], e_gw[2]) + out_sum['gradW']
    pot['lam'] = torch.minimum(pot['lam'], pot['strain_opnorm'])
    if single:
        dev_s = ehlich_zeller(fac1 * (at_dev['strain'] * (1 + 4e-7) + e_gw[0] + err_ctr['gradW']), 0., e_gw[1], e_gw[2])
        lam_c = lam_bound(at_centre['lam_max'], at_centre['lam_min'], lambda v: fac_fine * v, err_ctr['gradW'])
        pot['lam'] = torch.minimum(pot['lam'], (lam_c + dev_s + out_sum['gradW']).clamp(min=0))
        opnorm_c = torch.maximum(at_centre['lam_max'], at_centre['lam_min']) * (1 + 4e-7) + err_ctr['gradW']
        pot['strain_opnorm'] = torch.minimum(pot['strain_opnorm'], fac_fine * opnorm_c + dev_s + out_sum['gradW'])

    def sub_max(g, crit):

        return as_t(np.array([max(g(u), g(v), g(crit) if u < crit < v else 0.)
                              for u, v in zip(ta, tb)]))[:, None] * ROUND_UP

    w1 = sub_max(lambda t: t * (1 - t), .5)
    w2 = sub_max(lambda t: t * (1 - t) ** 2, 1 / 3.)
    pot['W_sup'] = field_bound('W', 'W') * w1


    ts2 = ellipse_t['t_up'] * ellipse_t['s_up'] ** 2
    maj_w = maj_t[:, s_w] * ts2[None, None]
    tail_w1 = rss((2 * maj_w * geo(n_t)[None, None, :, None]).amin(2)[:, :, :, None] * fq_seg[:, s_w, None, :])
    tail_w2 = frob(rest_xq, s_w) * w2[None]
    tail_y1 = (2 * L0 * ellipse_t['t_up'] * c_frame * geo(n_t)[:, None]).amin(0)[:, None] * ROUND_UP
    q_or_x = torch.maximum(ellipse_x['q_up'], ellipse_x['x_up'])

    tail_y2 = (2 * L0 * c_frame * q_or_x * geo(n_x)[:, None]).amin(0)[None, :] * as_t(tb)[:, None] * ROUND_UP * 1.4143
    e_w = err['W']
    for k in ('V_plus', 'V_minus'):
        r1 = weighted(tail_w1, sampled_t) + tail_y1
        r2 = weighted(tail_w2, sampled_t) + tail_y2
        bound_v = ehlich_zeller(fac1 * ((at_node[k] + err_a2['W'] * w2) * (1 + 1e-11) + e_w[0] * w2 + 1e-12 * L0),
                                0., r1, r2)
        if single:
            centred = (fac_fine * (at_centre[k] * (1 + 1e-11) + err_ctr['W'] * w2 + 1e-12 * L0)
                       + ehlich_zeller(fac1 * (at_dev[k] * (1 + 1e-11) + (e_w[0] + err_ctr['W']) * w2 + 1e-12 * L0),
                                       0., r1, r2))
            bound_v = torch.minimum(bound_v, centred)
        frame = L0 * as_t(tb)[:, None] * math.sqrt(.25 + a_frame * a_frame) * ROUND_UP
        pot[k] = torch.minimum(bound_v + out_sum['W'] * w2, as_t(1 - ta)[:, None] * pot['W_sup'] + frame)


    pot['gradomega_unscaled'] = zero_grid(ns, nx)
    if t0 == 0:
        maj_t0, fq0, maj_x0, ft0 = ellipse_majorants(True)
        gt = rss((2 * maj_t0[:, s_go] * geo(n_t)[None, None, :, None]).amin(2)[:, :, :, None]
                 * fq0[:, s_go, None, :]) * ROUND_UP
        gx = rss((2 * maj_x0[:, s_go] * geo(n_x)[None, None, :, None]).amin(2)[:, :, None, :]
                 * ft0[:, s_go, :, None]) * ROUND_UP
        node_u = zero_grid(nh, ns, nx)
        rnd_u = node_u.clone()
        for ia in range(ns):
            amp, ft, fq = amplitudes(t_nodes[ia], th_nodes.reshape(-1))
            unsc = ((1 - t_nodes[ia]) ** 3 / (L0 * L0 * t_nodes[ia]))[None, None, :, None]
            amp_g = (amp[:, s_go] * unsc).view(nh, 9, m_t, nx, m_x)
            node_u[:, ia] = rss(amp_g.abs()).amax((1, 3))
            rnd_u[:, ia] = rss(eval_err[:, s_go, None] * (ft[:, s_go] * unsc[:, :, :, 0]).amax(2)[:, :, None]
                               * fq[:, s_go].view(nh, 9, nx, m_x).amax(3))
        pot['gradomega_unscaled'] = weighted(ehlich_zeller(node_u, rnd_u, gt, gx), torch.arange(nh, device=card))

    checked = ('lam', 'omega_sup', 'gradomega_sup', 'gradomega_nonmean_sup', 'g0', 'V_plus', 'V_minus')
    ok = torch.isfinite(torch.stack([pot[k] for k in checked])).all(0)
    return ({k: v.cpu().numpy() for k, v in pot.items()}, {p: v.cpu().numpy() for p, v in bound_h.items()},
            ok.cpu().numpy(), {k: v.cpu().numpy() for k, v in at_node.items()}, (n_t, n_x, m_t, m_x))


def _with_midpoints(b):

    return np.unique(np.concatenate([b, b[:-1] + (b[1:] - b[:-1]) / 2]))


def potential_grid(t_mesh, x_mesh, t_breaks, x_breaks):

    t_grid = np.unique(np.r_[_with_midpoints(t_mesh), t_breaks])
    x_grid = np.unique(np.r_[_with_midpoints(x_mesh), x_breaks[x_breaks >= 0]])
    return t_grid, x_grid


def suprema_of_rows(geometry, modes, rows, t_grid, x_grid, device):









    t_mesh, x_mesh = geometry['t_mesh'], geometry['x_mesh']
    require(x_mesh[0] == 0 and x_mesh[-1] == 1 and t_mesh[0] == 0 and t_mesh[-1] == 1,
            'mesh of [0, 1]^2')
    a = float(geometry['beta_c']) / (2 * float(geometry['m']))
    i0 = rows[0][0]
    i1 = rows[-1][0] + 1
    require([i for i, _ in rows] == list(range(i0, i1)), 'consecutive rows')
    n_x_cells = len(x_mesh) - 1
    ts = t_grid[(t_grid >= t_mesh[i0]) & (t_grid <= t_mesh[i1])]
    xs = x_grid[(x_grid >= x_mesh[0]) & (x_grid <= x_mesh[n_x_cells])]
    nt = len(ts) - 1
    nx = len(xs) - 1
    H = len(modes)

    potentials = {p: np.full((nt, nx), np.nan) for p in POTENTIALS}

    Xbar = {p: np.zeros((H, nt, nx), np.float32) for p in PARTS}
    finite = np.zeros((nt, nx), bool)
    sampled = {}
    degrees = []
    n_below = 0
    n_entries = 0
    least_positive = 1e300

    for i, row in rows:
        for j in range(n_x_cells):
            cell = row.get(j)
            P, Hb, F, S, dg = _sub_cell_suprema(geometry, modes, cell, i, j, ts, xs, a, device)
            ka = np.searchsorted(ts, t_mesh[i])
            kx = np.searchsorted(xs, x_mesh[j])
            block = (slice(ka, ka + F.shape[0]), slice(kx, kx + F.shape[1]))
            degrees.append(dg)
            for p in potentials:
                potentials[p][block] = P[p]
            if Hb is not None:
                at = (np.asarray(cell['idx']),) + block
                for p in PARTS:

                    Xbar[p][at] = Hb[p] * (1 + 1e-6)
                    n_below += int((Xbar[p][at].astype(float) < Hb[p]).sum())
                    n_entries += Hb[p].size
                    positive = Hb[p][Hb[p] > 0]
                    least_positive = min(least_positive,
                                         float(positive.min()) if positive.size else 1e300)
            finite[block] = F
            for k, v in S.items():
                sampled.setdefault(k, np.zeros((nt, nx)))[block] = v

    arrays = dict(t_grid=ts, x_grid=xs, modes=np.asarray(modes), finite=finite,
                  degrees=np.array(degrees), **potentials,
                  **{'Xbar_' + p: v for p, v in Xbar.items()},
                  **{'sampled_' + k: v for k, v in sampled.items()})
    return arrays, dict(float32_below=n_below, float32_entries=n_entries,
                        smallest_positive_harmonic_bound=least_positive)


PER_SUB_CELL = POTENTIALS + ('finite',)


def merge_rows(parts):

    parts = sorted(parts, key=lambda q: q['t_grid'][0])
    require(parts[0]['t_grid'][0] == 0 and parts[-1]['t_grid'][-1] == 1
            and all(later['t_grid'][0] == earlier['t_grid'][-1]
                    for earlier, later in zip(parts, parts[1:])),
            'the row ranges cover t in [0, 1] once: they start at 0, abut and end at 1')
    if len(parts) > 1:
        t_joined = np.r_[parts[0]['t_grid'], np.concatenate([q['t_grid'][1:] for q in parts[1:]])]
    else:
        t_joined = parts[0]['t_grid']
    out = dict(t_grid=t_joined)
    for k in parts[0]:
        if k == 't_grid':
            continue
        if k.startswith('Xbar_'):
            out[k] = np.concatenate([q[k] for q in parts], 1)
        elif k in PER_SUB_CELL or k.startswith('sampled_') or k == 'degrees':
            out[k] = np.concatenate([q[k] for q in parts], 0)
        else:
            require(all(np.array_equal(q[k], parts[0][k]) for q in parts), 'one ' + k + ' for all rows')
            out[k] = parts[0][k]

    at_zero = out['t_grid'][:-1] == 0
    out['gradomega_unscaled_max'] = np.array(
        np.nanmax(out['gradomega_unscaled'][at_zero]) if at_zero.any() else np.nan)
    return out


def check_suprema(arrays, counts, events, ops):

    require(ops > 0 and events == 0,
            'no product, quotient, power, exp, modulus or library value below 2^-1000 in a monitored operation')
    require(counts['float32_below'] == 0,
            'the float32 copies of the bounds of single harmonics are not below the bounds')
    smallest = float(np.maximum(arrays['sampled_lam_max'], arrays['sampled_lam_min']).min())
    require(smallest >= 1e-100,
            'max(lambda_max, -lambda_min) >= 1e-100 on every sub-cell (the eigenvalue formula errs by <= 2e-7 of it)')
    return smallest
