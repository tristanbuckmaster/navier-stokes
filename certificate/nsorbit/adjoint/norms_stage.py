

import math
from fractions import Fraction

import numpy

from ..arith.checks import require
from ..arith.precision import working_precision
from ..orbit.box import require_float64_products
from ..orbit.families import PRESSURE, field_on_card
from ..orbit.tables import PRECISION
from .adjoint_defect import UP
from .adjoint_stage import (NODES_PER_WORKER, common_params, field_names,
                            prepare_process, without_pressure)
from .norms import norm_bounds, run as run_cells

PARTS = 16
MEMORY = 4e9


def _with_second(params):

    return params.get('M_route') == 'S0'


def inputs(ctx):


    params, k, radius = common_params(ctx)
    data = ctx.data
    base_state = field_on_card(without_pressure(data.half_domain('state', 0)))
    par, chi = base_state['par'], base_state['chi']
    require(chi, 'the centre carries the cut-off chi_m')
    tangents = [field_on_card(without_pressure(data.half_domain(name, 0)))
                for name in field_names('tangent', k)]
    require(all(tangent['chi'] == chi for tangent in tangents),
            'the tangents share the cut-off chi_m of the centre')
    if _with_second(params):
        require('surrogate' in data.field_names(), 'the route (S0) needs the second model W^s')
    second = ([field_on_card(without_pressure(data.half_domain('surrogate', 0)))]
              if _with_second(params) else [])
    require(list(params['J_a']) == list(range(k)),
            'the adjoints are those of the rows J_a, in order')
    test_fields = ([data.half_domain(name, 2) for name in field_names('adjoint', k)]
                   + [data.half_domain(name, 1) for name in field_names('force', k)])
    require(not any(family['f'] == PRESSURE
                    for field in test_fields for family in field['families']),
            'the adjoints and the forces carry no pressure')
    test_fields = [field_on_card(field) for field in test_fields]
    dbeta = [2 * par['m'] * Fraction(params['d_a'][index]) for index in range(k)]
    D = dict(
        base_state=base_state,
        tangents=tangents + second,
        test_fields=test_fields,
        n_adjoints=k,
        radius=radius + [Fraction(0)] * len(second),
        dbeta=dbeta + [Fraction(0)] * len(second),
        chi=chi,
        kappa_bound=Fraction(params['kappa_bound_adjoint']),
    )
    require(all(field['par'] == par for field in D['tangents'] + D['test_fields']),
            'all fields share m, beta_c, L0, r_c')
    return D, len(second)


def units(ctx):
    return [str(index) for index in range(PARTS)]


def run(ctx, unit):

    prepare_process()
    with working_precision(PRECISION):
        D, _ = inputs(ctx)
        require_float64_products()
        result = run_cells(D, part=(int(unit), PARTS), memory=MEMORY,
                           nodes_per_worker=NODES_PER_WORKER)
    arrays = dict(
        tangent_l3=result['tangent_l3'],
        keys=numpy.asarray(result['keys'], dtype=numpy.int64),
        cells=numpy.array(result['cells'], dtype=numpy.int64).reshape(-1, 2),
    )
    for name, values in result['S'].items():
        arrays['S_' + name] = values
    ctx.store.put('sums', arrays=arrays,
                  summary=dict(kappa_bound=result['kappa_bound'],
                              R_m=result['R_m'],
                              n_adjoints=result['n_adjoints'],
                              n_cells=result['n_cells'],
                              t_breaks=list(result['t_breaks']),
                              x_breaks=list(result['x_breaks']),
                              dbeta=[Fraction(value) for value in D['dbeta']]))


def _decimal_up(a):

    require(math.isfinite(a) and a >= 0, 'a bound is finite and non-negative')
    return Fraction('%.17e' % (float(a) * (1 + 1e-14) + 1e-300))


def merge(ctx):


    params, k, radius = common_params(ctx)
    n_second = 1 if _with_second(params) else 0
    parts = []
    for unit in units(ctx):
        arrays, summary = ctx.store.get('norms', unit, 'sums')
        parts.append(dict(
            S={name[len('S_'):]: values for name, values in arrays.items() if name.startswith('S_')},
            tangent_l3=arrays['tangent_l3'],
            keys=arrays['keys'],
            cells=[tuple(row) for row in arrays['cells'].tolist()],
            kappa_bound=float.fromhex(summary['kappa_bound']),
            R_m=float.fromhex(summary['R_m']),
            n_adjoints=summary['n_adjoints'],
            t_breaks=[float.fromhex(value) for value in summary['t_breaks']],
            x_breaks=[float.fromhex(value) for value in summary['x_breaks']],
            dbeta=summary['dbeta'],
        ))
    require(all(part['dbeta'] == parts[0]['dbeta'] for part in parts), 'the parts share dbeta')
    y = norm_bounds(parts)
    dbeta = [Fraction(value) for value in parts[0]['dbeta']]
    require(sum(abs(dbeta[index]) * radius[index] for index in range(k))
            <= Fraction(params['kappa_bound_adjoint']),
            'kappa bound >= sum |dbeta_i| r_i')

    tangent_l3 = numpy.concatenate([part['tangent_l3'] for part in parts], axis=0)
    r = numpy.array([float(radius[index]) * UP for index in range(k)] + [0.0] * n_second)
    y['g3'] = ((4 * math.pi * (1 + 1e-6) * ((tangent_l3 @ r) ** 3).sum()) ** (1 / 3) * UP
               + y['far']) * UP
    out = {name: ([_decimal_up(v) for v in value] if numpy.ndim(value) > 0 else _decimal_up(value))
           for name, value in y.items()}
    out['gradWs_L3'] = _decimal_up(y['T3'][k]) if n_second else None
    out['passed'] = True
    return out
