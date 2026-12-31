






















import functools

import torch
from flint import arb

from ..arith.balls import Ball, FusedKernel
from ..arith.checks import require
from ..arith.fma_products import known_answer_fp64
from ..arith.precision import working_precision
from ..arith.residue_product import raise_if_fault
from ..orbit.box import (bytes_per_node, join_parts, node_symbols,
                         plan_families, rounded_rule, slot_values, sweep,
                         upper_end)
from ..orbit.cell_grid import on_card
from ..orbit.defect_program import LEAF_DEGREE
from ..orbit.polynomials import join_degrees
from ..orbit.suprema import cell_suprema, plan_suprema
from ..orbit.tables import PRECISION

CURL_SLOT = 3
CURL_CURL_SLOT = 15


def difference(base_state, second):





    require(second['par'] == base_state['par'],
            'the two states share m, beta_c, L0, r_c')
    families = {signature: family
                for signature, family in base_state['families'].items()
                if signature[0] != 'pressure'}
    for signature, family in second['families'].items():
        name = signature[0]
        if name == 'pressure':
            continue
        family.sig = (name, signature[1] + ('s',)) + signature[2:]
        family.host[3] = -family.host[3]
        families[family.sig] = family
    return dict(par=base_state['par'], families=families)


@functools.lru_cache
def _square_program(divide_by_r2):

    a = Ball('symbol', (('a',),), True, (3, 5))
    r = Ball('symbol', (('r',),), False, (3, 1))
    w = Ball('symbol', (('w',),), False, (3, 1))
    inverse_r = r.inv()
    energy = (a.real * a.real + a.imag * a.imag) * w
    integrand = energy * (inverse_r * inverse_r) if divide_by_r2 else energy
    return FusedKernel([Ball('real', (integrand,), False, (3, 5))])


def _integrand_degree(slot_deg, first_slot):


    total = None
    for (slot, _), degree in slot_deg.items():
        if not first_slot <= slot < first_slot + 3:
            continue
        lateral = LEAF_DEGREE['q'] if slot > first_slot else (0,) * 7
        r_shift = [-2 * e if first_slot == CURL_SLOT else 0
                   for e in LEAF_DEGREE['r']]
        term = tuple(2 * d + q + s for d, q, s in zip(degree, lateral, r_shift))
        total = join_degrees(total, term)
    require(total is not None, 'the slots of an integrand are present')
    return total


def _plan(grid, delta):

    families = plan_families(grid, [delta], 'RA', False)
    if not families['slot_deg']:
        return None
    degree = {first_slot: _integrand_degree(families['slot_deg'], first_slot)
              for first_slot in (CURL_SLOT, CURL_CURL_SLOT)}
    nodes_needed = [max(grid.weight_rule(d)[2][axis] for d in degree.values())
                    for axis in (0, 1)]
    return dict(fam=families, deg=degree,
                nodes=rounded_rule(grid, nodes_needed), torus=(1, 1), cost=1,
                row_bytes=bytes_per_node(families))


def _cell(grid, cell_layout, cell_sums):


    weight = {first_slot: grid.weights(d)[0]
              for first_slot, d in cell_layout['deg'].items()}
    values = slot_values(grid, cell_layout['fam'])
    if grid.dry:
        return None
    symbols = node_symbols(grid)
    key_columns = on_card(cell_layout['fam']['vel_keys'])
    for (slot, _), pieces in values.items():
        if slot < CURL_SLOT:
            continue
        first_slot = CURL_SLOT if slot < 6 else CURL_CURL_SLOT
        if slot > first_slot:
            w = (weight[first_slot] * symbols['q', ]).evaluate()
        else:
            w = weight[first_slot]
        kernel = _square_program(first_slot == CURL_SLOT)
        if cell_sums.get(first_slot) is None:
            cell_sums[first_slot] = torch.zeros(
                (len(grid.t_cells), len(grid.x_cells), len(grid.keys)),
                dtype=torch.float64, device='cuda')
        table = cell_sums[first_slot]
        for start, ball in pieces:
            width = ball[0].shape[2]
            bindings = {('a',): Ball.leaf(*[part[:, 0] for part in ball]),
                        ('w',): w, ('r',): symbols['r', ]}
            result = kernel.run(
                (len(ball[0]), width),
                {symbol: value for symbol, value in bindings.items()
                 if symbol in kernel.symbols})[0][0]
            table[grid.i, grid.j, key_columns[start:start + width]] += \
                upper_end(result).sum(0)
    cell_sums['keys'] = grid.keys
    return []


def _ignore(*args, **kwargs):
    return None


def _upper_decimal(x):

    return '%.17e' % (float(x.upper()) * (1 + 1e-14))


def second_model_distance(base_state, second, w0, nodes_per_worker=8,
                          extra=0, cover_ratio=3.):







    with working_precision(PRECISION):
        known_answer_fp64()
        delta = difference(base_state, second)
        cell_sums = {}
        integrals = sweep(base_state['par'], [delta], None,
                          lambda g: _plan(g, delta),
                          lambda g, layout: _cell(g, layout, cell_sums),
                          (0, 1), _ignore,
                          nw=nodes_per_worker, extra=extra)
        join_parts([integrals])
        raise_if_fault()



        keys = cell_sums['keys']
        group = on_card(keys.sum(1))
        key_weight = on_card(2. - (keys == 0).all(1))
        group_indicator = (
            group[:, None]
            == torch.arange(int(group.max()) + 1, device='cuda')[None]
        ).to(torch.float64) * torch.where(group == 0, key_weight, 1.)[:, None]
        group_weight = torch.full((group_indicator.shape[1],), 2.0,
                                  dtype=torch.float64, device='cuda')
        group_weight[0] = 1

        four_pi = 4 * arb.pi()
        norms = {}
        for first_slot, name in ((CURL_SLOT, 'grad'), (CURL_CURL_SLOT, 'lap')):
            per_cell = cell_sums[first_slot]
            require(bool(torch.isfinite(per_cell).all())
                    and bool((per_cell >= 0).all()),
                    'the sums per cell are finite and non-negative')
            sup_square = float(
                ((per_cell.sqrt() @ group_indicator) ** 2 @ group_weight).sum())
            mean_square = float((per_cell @ key_weight).sum())


            norms[name] = (four_pi
                           * arb(sup_square * (1 + 1e-8) + 1e-290)).sqrt()
            norms[name + '_mean'] = (four_pi
                                     * arb(mean_square * (1 + 1e-8) + 1e-290)
                                     ).sqrt()

        suprema = {}
        moduli = sweep(base_state['par'], [delta], None,
                       lambda g: plan_suprema(g, [delta], 'v', False, 0,
                                              cover_ratio),
                       lambda g, layout: cell_suprema(g, layout, suprema, 0),
                       (0, 1), _ignore, ratio=1.2)
        join_parts([moduli])
        raise_if_fault()

        largest = float(suprema[False, (), 0].max())
        require(largest == largest and abs(largest) != float('inf'),
                'the supremum of the sum of moduli is finite')

        agmon = (norms['grad'] * norms['lap'] / (2 * arb.pi())).sqrt()
        d_0 = arb(agmon.upper()).min(arb(largest))
        w_0 = arb(w0)
        l_1 = (2 * arb.pi()).rsqrt() * (2 * w_0.sqrt()).rsqrt()
        gradient_part = l_1 * norms['grad']
        return dict(
            d_grad=_upper_decimal(norms['grad']),
            d_laplacian=_upper_decimal(norms['lap']),
            d_0=_upper_decimal(d_0),
            d_0_agmon=_upper_decimal(agmon),
            grad_mean=_upper_decimal(norms['grad_mean']),
            laplacian_mean=_upper_decimal(norms['lap_mean']),
            eps=_upper_decimal(gradient_part + d_0 / w_0.sqrt()),
            eps_half=_upper_decimal(gradient_part + d_0 / (2 * w_0.sqrt())))
