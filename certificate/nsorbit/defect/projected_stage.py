






from fractions import Fraction

import numpy as np

from ..arith.precision import working_precision
from ..data import require
from ..orbit import box as orbit_box
from ..orbit.tables import PRECISION, table_pool
from .projected import projected_bound, projected_defect, require_few_nodes

CENTRE_UNITS = 8
L_PROJ = 12
DEGREE_MAX = 52
BITS = 64
MEMORY = 4e9


def _cells(ctx):


    given = ctx.data.certificate_cells()
    box = np.asarray(given['box'], float)
    table = np.asarray(given['tl'], float)
    n_max, weight, q = np.asarray(given['J']), np.asarray(given['fac'], float), given['q']
    count = len(box)
    require(box.ndim == 2 and box.shape[1] == 4 and len(box) == count, 'cells K: an array of boxes')
    require(bool(np.isfinite(box).all()) and bool((box >= 0).all()), 'cells K: finite boxes in rho, z >= 0')
    require(bool((box[:, 0] < box[:, 1]).all()) and bool((box[:, 2] < box[:, 3]).all()), 'cells K: rho0 < rho1 and z0 < z1')
    require(n_max.shape == (count,) and weight.shape == (count,) and n_max.dtype.kind == 'i', 'cells K: one n_max and one weight each')
    require(bool((n_max >= 0).all()) and bool(np.isfinite(weight).all()) and bool((weight > 0).all()), 'cells K: n_max >= 0, weight > 0')
    require(table.ndim == 1 and len(table) >= 1 and bool(np.isfinite(table).all()) and bool((table >= 0).all()), 'table of the rows: finite, >= 0')
    require(int(q) == q >= 2, 'Legendre degree q >= 2')
    rho_in = np.maximum.outer(box[:, 0], box[:, 0]) < np.minimum.outer(box[:, 1], box[:, 1])
    z_in = np.maximum.outer(box[:, 2], box[:, 2]) < np.minimum.outer(box[:, 3], box[:, 3])
    require(int((rho_in & z_in).sum()) == count, 'the cells K do not overlap')
    cells = dict(box=box, n_max=n_max, weight=weight * (1 + 2. ** -22), q=int(q), l_max=len(table) - 1,
                 table=lambda l: table[l])
    return cells, table, weight


def _state(ctx):
    from ..orbit.families import field_on_card
    return field_on_card(ctx.data.half_domain('state', 0))


def units(ctx):
    return ['part_%d' % i for i in range(CENTRE_UNITS)]


def _options():

    return dict(units=CENTRE_UNITS, l_proj=L_PROJ, degree_max=DEGREE_MAX, bits=BITS, memory=MEMORY)


def run(ctx, unit):
    with working_precision(PRECISION):
        _run(ctx, unit)


def _run(ctx, unit):
    table_pool()
    orbit_box.require_float64_products()
    cells, _, _ = _cells(ctx)
    require(all(Fraction(v) == 0 for v in ctx.params['lambda_bar_0']), 'lambda_bar^0 = 0: F_0 is formed without the forcing fields')
    W0 = _state(ctx)
    require(W0['form'] in ('rot', 'conv'), 'form of the state')
    R = projected_defect(W0, cells, min(L_PROJ, cells['l_max']), DEGREE_MAX, W0['form'] == 'rot', BITS, MEMORY,
                         (int(unit.split('_')[1]), CENTRE_UNITS))
    ctx.store.put('moments', arrays={k: R[k] for k in ('m', 'em', 'fit_residual2', 'other_rows2', 'unfitted2', 'torus_error2',
                                                        'nodes_per_cell')},
                  summary=dict(options=_options(), conditions=R['conditions'], underflow=R['underflow'], m_order=R['m_order'], rows=R['rows'], cells=R['cells'], all=R['all'],
                              acc=[[list(k), [v[0], v[1]]] for k, v in R['acc'].items()]))


def _load(ctx, unit):
    arrays, rec = ctx.store.get('defect_projected', unit, 'moments')
    acc = {(k[0], tuple(k[1])): [Fraction(v[0]), Fraction(v[1])] for k, v in rec['acc']}
    conditions = {k: float.fromhex(v) if isinstance(v, str) else v for k, v in rec['conditions'].items()}
    options = {k: float.fromhex(v) if isinstance(v, str) else v for k, v in rec['options'].items()}
    underflow = {k: float.fromhex(v) if isinstance(v, str) else v for k, v in rec['underflow'].items()}
    read = ctx.store.get('defect_projected', unit, 'read')[1]['read']
    return dict(arrays, options=options, read=read, conditions=conditions, underflow=underflow, m_order=rec['m_order'], rows=[tuple(h) for h in rec['rows']],
                cells=[tuple(c) for c in rec['cells']], all=[tuple(c) for c in rec['all']], acc=acc)


def require_same_inputs(parts):

    require(all(p['options'] == _options() for p in parts), 'every part was computed with the options of this stage')
    require(all(p['read'] == parts[0]['read'] for p in parts), 'every part read the same data files')


def merge(ctx):
    with working_precision(PRECISION):
        return _merge(ctx)


def _merge(ctx):
    cells, tl, fac = _cells(ctx)
    parts = [_load(ctx, u) for u in units(ctx)]
    require_same_inputs(parts)
    bound = projected_bound(parts, cells)
    conditions = {k: max(p['conditions'][k] for p in parts) for k in parts[0]['conditions']}
    nodes_per_cell = sum(p['nodes_per_cell'] for p in parts)
    require_few_nodes(nodes_per_cell)
    low = ('h_min', 'numbers_min')
    underflow = {k: (min if k in low else max)(p['underflow'][k] for p in parts) for k in parts[0]['underflow']}
    underflow['nodes_per_cell_max'] = float(nodes_per_cell.max())
    require(np.isfinite(bound['xN']) and bound['xN'] >= 0, 'x_pi finite and >= 0')
    box = cells['box']
    return dict(x_pi=Fraction('%.17e' % (bound['xN'] * (1 + 1e-15))),
                R_rows=Fraction(repr(float(np.hypot(box[:, 1], box[:, 3]).max()) * (1 + 1e-12))),
                tau=max(Fraction(float(v)) for v in tl) * max(Fraction(float(v)) for v in fac),
                tl=[Fraction(repr(float(v))) for v in tl], lambda_bar_0=[Fraction(v) for v in ctx.params['lambda_bar_0']],
                terms={k: float(v) for k, v in bound.items()}, allowance_conditions=conditions, underflow_conditions=underflow, passed=True)
