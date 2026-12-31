









import math
from fractions import Fraction

import numpy as np
import torch

from ..arith.checks import require
from ..arith.fma_products import known_answer_fp64
from ..arith.precision import working_precision
from ..arith.residue_product import raise_if_fault
from ..orbit.box import node_symbols, plan_families, rounded_rule, slot_values
from ..orbit.cell_grid import CellGrid, on_card
from ..orbit.defect_program import LEAF_DEGREE, number_keys
from ..orbit.polynomials import ZERO, count_degree, is_zero
from ..orbit.tables import PRECISION
from ..orbit.torus import deal_cells, shaped_symbol
from .adjoint_defect import U, UP, amplitudes, cover, plan_slots, twiddle, with_memory_retry
from .field_algebra import gradient_square

SUMS = ('zeta_sq', 'zeta_sup_sq', 'zeta_cube', 'grad_cube', 'box_cube', 'centre_fourth')


def gradient_frame(mid, rad, x, q):








    m = mid
    frame = torch.stack((
        m[1],
        m[4],
        m[7],
        m[2] + m[3],
        m[15] - m[6],
        x * m[3] + m[0] - q * m[5],
        x * m[6] - q * m[8],
        m[10] - x * m[6],
        m[11] + m[0] + x * m[3],
    ))
    e = rad + (8 * U) * mid.abs()
    radii = torch.stack((
        e[1],
        e[4],
        e[7],
        e[2] + e[3],
        e[15] + e[6],
        e[3] + e[0] + e[5],
        e[6] + e[8],
        e[10] + e[6],
        e[11] + e[0] + e[3],
    ))
    return frame, radii * UP


def plan_cell(grid, D):

    outside = grid.chi_class[grid.i] != 0
    p = {
        'tangents': plan_slots(grid, D['tangents'], 'W', 'ball' if outside else False),
        'tests': plan_families(grid, D['test_fields'], 'v', False),
        'base_state': plan_slots(grid, [D['base_state']] if (outside and len(D['tangents']) > 0) else [],
                                 'W', 'ball'),
    }
    if outside:

        require(all(int(grid.keys[k][0]) - int(grid.keys[k][1]) == 0 for k in p['tests']['all_keys']),
                'beyond R_m only keys with w = 0 occur')
    x, q, r = shaped_symbol('x'), shaped_symbol('q'), shaped_symbol('r')
    r_inv = r.inv()
    deg = {
        'tangents': p['tangents']['slot_deg'],
        'base_state': p['base_state']['slot_deg'],
        'tests': {slot: d for ((slot, _), d) in p['tests']['slot_deg'].items()},
    }

    def V(side, s):
        return shaped_symbol(('V', side, s), (3, 5)) if s in deg[side] else ZERO

    def leaf(y):
        return deg[y[1]][y[2]] if y[0] == 'V' else LEAF_DEGREE[y[0]]

    def degree(e):
        return None if is_zero(e) else count_degree(e, leaf, {})

    grad_t = r_inv * r_inv * gradient_square([V('tangents', s) for s in range(16)], x, q)
    grad_c = r_inv * r_inv * gradient_square([V('base_state', s) for s in range(16)], x, q)
    value = V('tests', 0) * V('tests', 0) + q * (V('tests', 1) * V('tests', 1) + V('tests', 2) * V('tests', 2))
    degrees = {
        'grad_sq': degree(grad_t),
        'grad_fourth': degree(grad_t * grad_t),
        'val_sq': degree(value),
        'val_fourth': degree(value * value),
        'centre_grad_fourth': degree(r * r * (grad_c * grad_c)),
    }
    degrees = {name: d for name, d in degrees.items() if d}
    if not degrees:
        return None
    p['int_deg'] = degrees
    p['nodes'] = rounded_rule(grid, [max(grid.weight_rule(d)[2][axis] for d in degrees.values())
                                     for axis in (0, 1)])
    work = (len(p['tangents']['all_keys']) * 3 * len(D['tangents'])
            + len(p['tests']['all_keys']) * len(D['test_fields']))
    p['cost'] = p['nodes'][0] * p['nodes'][1] * work + 1e6
    return p


def _host(a):
    return a.cpu().numpy() if isinstance(a, torch.Tensor) else np.asarray(a)


def l3_bound(mid, rad, cw, keys, w2, w4, memory):






    dev = mid.device
    j = _host(keys).astype(np.int64)
    n_keys = len(j)
    nonzero = np.flatnonzero((j != 0).any(axis=1))
    modes = np.concatenate((j, -j[nonzero]))
    source = np.concatenate((np.arange(n_keys), nonzero))
    conjugate = np.arange(len(modes)) >= n_keys
    label = np.where(modes[:, 1] == 0, 0, np.where(modes[:, 0] == 0, -1, modes[:, 1]))
    place = np.where(label == -1, modes[:, 1], modes[:, 0])
    keep = (label >= 0) | (modes[:, 0] == 0)
    modes, source, conjugate, label, place = modes[keep], source[keep], conjugate[keep], label[keep], place[keep]
    labels = np.unique(label)
    group = np.searchsorted(labels, label)
    lowest = np.array([place[group == g].min() for g in range(len(labels))])
    place = place - lowest[group]
    width = int(place.max()) + 1
    N = 2 * width - 1
    n_groups = len(labels)
    n_comp, n_nodes = mid.shape[0], mid.shape[1]

    source_c = torch.as_tensor(source, device=dev)
    group_c = torch.as_tensor(group, device=dev)
    place_c = torch.as_tensor(place, device=dev)
    conjugate_c = torch.as_tensor(conjugate, device=dev)
    E = twiddle(N, torch.arange(N, device=dev), torch.arange(width, device=dev))
    I = torch.zeros((2, n_groups), dtype=torch.float64, device=dev)
    member = torch.zeros((n_keys, n_groups), dtype=torch.float64, device=dev)
    member.index_put_((source_c, group_c), torch.ones(len(source), dtype=torch.float64, device=dev),
                      accumulate=True)

    step = max(16, int(memory / (n_comp * n_groups * N * 80)))
    for a in range(0, n_nodes, step):
        s = slice(a, a + step)
        y = mid[:, s][:, :, source_c]
        y = torch.where(conjugate_c, y.conj(), y)
        coef = torch.zeros((width, n_comp, y.shape[1], n_groups), dtype=mid.dtype, device=dev)
        coef[place_c, :, :, group_c] = y.permute(2, 0, 1)

        f = (E @ coef.view(width, -1)).view(N, n_comp, y.shape[1], n_groups)
        lift = (rad[:, s] + ((4 * width + 20) * 1.1 * U) * mid[:, s].abs()) @ member
        err = lift.sum(0) * torch.sqrt(cw[:, s].amax(0))[:, None] * UP
        modulus = torch.sqrt(((f.real ** 2 + f.imag ** 2) * cw[None, :, s, None]).sum(1))
        f = (modulus * UP + err) ** 2
        I[0] += (f.mean(0) * w2[s, None]).sum(0)
        I[1] += ((f * f).mean(0) * w4[s, None]).sum(0)

    twice = torch.as_tensor(np.where(labels > 0, 2., 1.), device=dev)
    return ((torch.sqrt(I[0] * I[1]) ** (1 / 3)) * twice).sum() * UP


def centre_amplitudes(grid, slot_plan):

    kept = grid.kappa_bound
    try:
        grid.kappa_bound = 1.0
        grid.forget_kappa_ball()
        return amplitudes(grid, slot_plan, [0], 16)
    finally:
        grid.kappa_bound = kept
        grid.forget_kappa_ball()


def cell_norms(grid, p, D, S, memory):

    wts = {name: grid.weights(d)[0] for name, d in p['int_deg'].items()}
    if grid.dry:
        for side in ('tangents', 'tests', 'base_state'):
            slot_values(grid, p[side])
        return
    at = node_symbols(grid)
    x, q, r = (at[name,].args[0].reshape(-1) for name in ('x', 'q', 'r'))
    for name, w in wts.items():
        a0, a1, a2 = w.args
        wts[name] = (a0 + abs(a1) + a2).reshape(-1) * UP
    require(all(bool((w >= 0).all()) for w in wts.values()), 'the weights of the rule are non-negative')
    n_nodes = len(x)
    one = torch.ones_like(q)

    cw3 = torch.stack((one, q, q)) * UP
    cw9 = torch.stack((one, q, q, q, q, one, one, one, one)) / r ** 2 * UP

    def field_index_blocks(count, per):
        step = max(1, int(memory / (n_nodes * per * 60 + 1)))
        return [list(range(a, min(count, a + step))) for a in range(0, count, step)]

    if 'val_sq' in wts:
        ks = grid.keys[p['tests']['all_keys']]
        wave = ks[:, 0] + ks[:, 1]
        kinds = np.unique(wave)
        real_pair = (wave == 0) & (ks != 0).any(axis=1)
        to_group = on_card((wave[:, None] == kinds[None, :]) * np.where(real_pair, 2., 1.)[:, None])
        group_mult = on_card(np.where(kinds > 0, 2., 1.))
        pair = on_card(2. - (ks == 0).all(1))
        for js in field_index_blocks(len(D['test_fields']), 3 * len(ks)):
            mid, rad = amplitudes(grid, p['tests'], js, 3)
            sq = (((mid.abs() * UP + rad) ** 2 * cw3[:, None, :, None]).sum(0)
                  * wts['val_sq'][None, :, None]).sum(1)
            S['zeta_sq'][js] += (sq * pair).sum(1)
            S['zeta_sup_sq'][js] += ((torch.sqrt(sq) @ to_group) ** 2 * group_mult).sum(1)
            for n, jf in enumerate(js):
                if jf < D['n_adjoints'] and bool((sq[n] != 0).any()):
                    S['zeta_cube'][jf] += l3_bound(mid[:, n], rad[:, n], cw3, ks, wts['val_sq'],
                                                   wts['val_fourth'], memory) ** 3

    if 'grad_sq' in wts:
        ks = grid.keys[p['tangents']['all_keys']]
        total = 0.0
        D['tangent_l3'].append(on_card(np.zeros(len(D['tangents']))))
        for js in field_index_blocks(len(D['tangents']), 16 * len(ks)):
            mid, rad = amplitudes(grid, p['tangents'], js, 16)
            for n, i in enumerate(js):
                frame, radii = gradient_frame(mid[:, n], rad[:, n], x[:, None], q[:, None])
                v = l3_bound(frame, radii, cw9, ks, wts['grad_sq'], wts['grad_fourth'], memory)
                S['grad_cube'][i] += v ** 3
                D['tangent_l3'][-1][i] = v

                total = total + float(D['radius'][i]) * UP * v
        S['box_cube'] += total ** 3

    if 'centre_grad_fourth' in wts:
        mid, rad = centre_amplitudes(grid, p['base_state'])
        frame, radii = gradient_frame(mid[:, 0], rad[:, 0], x[:, None], q[:, None])
        f = ((frame.abs() * UP + radii) ** 2 * cw9[:, :, None]).sum(0)
        S['centre_fourth'][p['base_state']['all_keys']] += (f * f * (r * r * wts['centre_grad_fourth'])[:, None]).sum(0)

    raise_if_fault()


def prepare(D, part=(0, 1), nodes_per_worker=8):

    with working_precision(PRECISION):
        require(4 <= nodes_per_worker <= 64, 'options of the norms stage')
        known_answer_fp64()
        D['tangent_l3'] = []
        fields = [D['base_state']] + D['tangents'] + D['test_fields']
        grid = CellGrid(D['base_state']['par'], fields, D['chi'], 1.5, nodes_per_worker, 4)
        number_keys(grid, fields)
        if 'kappa_bound' in D:
            bound = D['kappa_bound']
        else:
            bound = sum(abs(b) * r for b, r in zip(D['dbeta'], D['radius']))
        grid.kappa_bound = float(bound) * UP
        require(grid.kappa_bound < 0.05 and (D['chi'] or grid.kappa_bound == 0),
                'kappa bound < 0.05, and a growth of beta needs chi_m')
        plans = {(i, j): plan_cell(grid.at_cell(i, j), D)
                 for i in range(len(grid.t_cells)) for j in range(len(grid.x_cells))}
        L0 = Fraction(grid.par['L0'])

        radii = [L0 * Fraction(grid.t_breaks[i]) / (1 - Fraction(grid.t_breaks[i]))
                 for i in range(len(grid.t_cells)) if grid.chi_class[i] != 0]
        R_m = min(radii) if radii else Fraction(10 ** 30)
        cost = {}
        for (i, j), p in plans.items():
            cost[(i, j % 4)] = cost.get((i, j % 4), 0) + (p['cost'] if p else 0)
        owner = deal_cells(cost, part[1])
        own = [c for c in plans if owner[(c[0], c[1] % 4)] == part[0]]
        busy = [c for c in own if plans[c]]
        for c in busy:
            cell_norms(grid.at_cell(*c, plans[c]['nodes']), plans[c], D, None, None)
        grid.fill()
        return dict(grid=grid, plans=plans, cells=own, busy=busy, R_m=R_m)


def evaluate(prepared, D, memory=3e9):

    with working_precision(PRECISION):
        grid, plans = prepared['grid'], prepared['plans']
        size = dict(zeta_sq=len(D['test_fields']), zeta_sup_sq=len(D['test_fields']),
                    zeta_cube=D['n_adjoints'], grad_cube=len(D['tangents']), box_cube=1,
                    centre_fourth=len(grid.keys))
        S = {name: on_card(np.zeros(size[name])) for name in SUMS}
        last = None
        for c in prepared['busy']:
            if c[0] != last:
                last = c[0]
                grid.cache = {k: v for k, v in grid.cache.items()
                              if not (isinstance(k[0], tuple) and k[0][0] == 't')}
            start = len(D['tangent_l3'])

            def attempt(S_, m_, c=c, start=start):
                del D['tangent_l3'][start:]
                cell_norms(grid.at_cell(*c, plans[c]['nodes']), plans[c], D, S_, m_)

            S1 = with_memory_retry(attempt, S, memory)
            for name in S:
                S[name] += S1[name]
        n = len(D['tangents'])
        rows = [_host(v) for v in D['tangent_l3']]
        l3 = np.stack(rows) if rows else np.zeros((0, n))
        return dict(S={name: _host(S[name]) for name in S}, tangent_l3=l3, keys=grid.keys,
                    kappa_bound=grid.kappa_bound, R_m=float(prepared['R_m']) * (1 - 1e-12),
                    n_adjoints=D['n_adjoints'], cells=prepared['cells'], n_cells=len(plans),
                    t_breaks=grid.t_breaks, x_breaks=grid.x_breaks)


def run(D, *, part=(0, 1), memory=3e9, nodes_per_worker=8):
    return evaluate(prepare(D, part=part, nodes_per_worker=nodes_per_worker), D, memory)


def norm_bounds(parts):

    cover(parts)
    first = parts[0]
    keys0 = _host(first['keys'])

    def agrees(P):
        if not (np.array_equal(_host(P['keys']), keys0) and P['kappa_bound'] == first['kappa_bound']
                and P['R_m'] == first['R_m'] and P['n_adjoints'] == first['n_adjoints']):
            return False
        if set(P['S']) != set(first['S']):
            return False
        for name, s in P['S'].items():
            s = np.asarray(s)
            if s.shape != np.shape(first['S'][name]) or not (np.isfinite(s).all() and (s >= 0).all()):
                return False
        l3 = np.asarray(P['tangent_l3'])
        cube = np.asarray(P['S']['grad_cube'])
        if l3.shape[1:] != cube.shape or not (np.isfinite(l3).all() and (l3 >= 0).all()):
            return False
        return bool((np.abs((l3 ** 3).sum(0) - cube) <= 1e-9 * cube).all())

    require(all(agrees(P) for P in parts),
            'the parts agree on keys, kappa bound, R_m; their sums are finite and non-negative')
    S = {name: 4 * math.pi * sum(P['S'][name] for P in parts) * (1 + 1e-6) for name in first['S']}
    require(all(np.isfinite(s).all() and (s >= 0).all() for s in S.values()),
            'the sums are finite and non-negative')


    R_m = first['R_m']
    H0 = (4 * math.pi / (3 * R_m ** 3)) ** (1 / 12)
    H1 = H0 * (math.factorial(12) / 3.0 ** 12) ** (1 / 12)
    fourth = {(int(a), int(b)): S['centre_fourth'][k] for k, (a, b) in enumerate(keys0)}
    require(all(a + b == 0 or (b, a) in fourth for (a, b) in fourth),
            'every key (a, b) with a + b != 0 has its partner (b, a)')
    X = []
    for (a, b) in ((int(a), int(b)) for a, b in keys0):
        whole = (fourth[a, b] + fourth.get((b, a), 0.0)) / 2 if a + b != 0 else fourth[a, b]
        X.append(whole ** 0.25)
    X = np.array(X)
    pair = 2 - (keys0 == 0).all(1)
    weights = pair * X * (3.01 * H0 + np.abs(keys0[:, 0] - keys0[:, 1]) * H1)
    far = first['kappa_bound'] * float(weights.sum()) * UP

    nz = first['n_adjoints']
    return dict(zeta_L2=np.sqrt(S['zeta_sq'][:nz]),
                zeta_L2_sup=np.sqrt(S['zeta_sup_sq'][:nz]),
                zeta_L3_sup=S['zeta_cube'] ** (1 / 3) * UP,
                beta=math.sqrt(S['zeta_sup_sq'][nz:].sum()),
                b_L2=np.sqrt(S['zeta_sq'][nz:]),
                T3=S['grad_cube'] ** (1 / 3) * UP,
                g3=(S['box_cube'][0] ** (1 / 3) + far) * UP,
                far=far)
