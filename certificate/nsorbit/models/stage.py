











import math
import sys
from fractions import Fraction

import numpy as np

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require

NAME = 'cell_models'
SOURCE = 'bounds_second_model'
CELLS_PER_UNIT = 28
VERIFIED_UP = 1 + 1e-9
PIN_WEIGHT = Fraction(39, 50)
QUANTITY_KEYS = ('eW', 'eO', 'eS', 'eG')
HOLD_ERRORS = ('eb', 'eX', 'xD')

_loaded_cell_models = {}


def _as_float(value):

    return float.fromhex(value) if isinstance(value, str) else float(value)


def _models(monitored):

    parent = __package__.rsplit('.', 1)[0]
    module_names = [parent + '.holds.fields', parent + '.holds.covers',
                    __package__ + '.cell_models']
    if monitored not in _loaded_cell_models:
        if monitored:
            require(not any(name in sys.modules for name in module_names),
                    'the cell models are compiled with the operator test before any other import')
            monitor.install(module_names, monitor.Policy())
        from . import cell_models
        _loaded_cell_models[monitored] = cell_models
    if monitored:
        require(set(module_names) <= set(monitor.loaded_modules()),
                'the cell models run compiled with the operator test')
    return _loaded_cell_models[monitored]


def _state(ctx):

    from ..bounds import cell_polynomials
    row_units = [('rows-%d-%d' % (first, end), first, end)
                 for (first, end) in cell_polynomials.row_ranges(ctx)]
    arrays, summary = ctx.store.get(SOURCE, row_units[0][0], 'cell_polynomials')
    meta = dict(L0=_as_float(summary['L0']), r_c=_as_float(summary['rc']),
                m=int(summary['m']), a=_as_float(summary['a']),
                beta_c=_as_float(summary['beta_c']),
                t_mesh=arrays['tb'], x_mesh=arrays['xb'])

    def row(i):
        containing = [unit for unit in row_units if unit[1] <= i < unit[2]]
        require(len(containing) == 1, 'row %d of the cell polynomials lies in one unit' % i)
        row_arrays, _ = ctx.store.get(SOURCE, containing[0][0], 'row_%d' % i)
        by_column = {}
        for stored_name in row_arrays:
            j, field = stored_name.split(':', 1)
            by_column.setdefault(int(j), {})[field] = row_arrays[stored_name]
        return {j: dict(idx=c['mode'], ex=c['exponents'], C=c['coefficients'],
                        e=c['err_sum'], de=c['err_coef'], deg=c['degrees'])
                for (j, c) in by_column.items()}

    return meta, arrays['modes'], arrays['w'], row


def _cells_in_order(cell_data):

    return sorted(cell_data, key=lambda k: math.hypot(cell_data[k]['box'][0], cell_data[k]['box'][2]))


def units(ctx):
    count = len(ctx.data.cells()['cells'])
    return ['cells-%d' % first for first in range(0, count, CELLS_PER_UNIT)]


def _hold_modes(ctx, key, J):

    hold_data = ctx.data.hold(key)
    if hold_data is None:
        return {'present': False}
    mode_pairs = [pair for part in ('b', 'Xb', 'Xc') for pair in hold_data[part]]
    column_counts = {hold_data[part][pair].shape[0]
                     for part in ('b', 'Xb', 'Xc') for pair in hold_data[part]}
    return dict(present=True,
                largest_n=max((abs(n) for (n, l) in mode_pairs), default=0),
                smallest_l=min((l for (n, l) in mode_pairs), default=0),
                largest_l=max((l for (n, l) in mode_pairs), default=0),
                columns=sorted(column_counts),
                within_J=all(abs(n) <= J for (n, l) in mode_pairs))


def run(ctx, unit):
    models = _models(True)
    meta, modes, w, row = _state(ctx)
    state = models.StatePolynomials(meta, modes, w, row)
    cell_data = ctx.data.cells()['cells']
    first = int(unit[len('cells-'):])
    keys = _cells_in_order(cell_data)[first:first + CELLS_PER_UNIT]
    totals = []
    operation_count = 0
    event_count = 0
    events_by_place = {}
    monitor.start()
    try:
        for key in keys:
            with monitor.free():
                model = ctx.data.model(key)
            deviation, _ = models.cell_deviation(state, tuple(map(float, cell_data[key]['box'])), model)
            totals.append(deviation['tot'])
            cell_operations, cell_events, places = monitor.report()
            operation_count += cell_operations
            event_count += cell_events
            for (place, count) in places.items():
                events_by_place[place] = events_by_place.get(place, 0) + count
            require(cell_operations > 0, 'the monitor saw the operations of every cell')
    finally:
        monitor.stop()
    hold_extent = [_hold_modes(ctx, key, cell_data[key]['J']) for key in keys]
    ctx.store.put(NAME, arrays=dict(cells=np.array(keys, np.int64), tot=np.array(totals)),
                  summary=dict(range_ops=operation_count, range_events=event_count,
                              range_sites=events_by_place, hold_modes=hold_extent))


def _cell_key(key):

    if isinstance(key, str):
        return tuple(int(v) for v in key.split(','))
    return tuple(int(v) for v in key)


def _budget_entry(budgets, k):
    label = '%d,%d,%d' % k
    return budgets[label] if label in budgets else budgets[k]


def _hold_checks(cell_data, budgets, errors, holds, hold_extent):

    l_hold = int(holds['hold_lmax'])
    require(holds.get('hold_format') is True and holds.get('range_events') == 0,
            'hold format established by the holds stage, without range events')
    require(l_hold <= int(errors['lb']), 'no mode of a hold above l_b')
    require(len(holds['b']) == len(holds['generators']) == len(holds['pin_N']),
            'one force, one generator, one pin normalisation per hold')
    chi_bound, Xi_bound, rounding = (Fraction(holds['eps_chi']), Fraction(holds['eps_Xi']),
                                     Fraction(holds['round_Xh']))
    require(chi_bound > rounding and (chi_bound - rounding) ** 2 >= PIN_WEIGHT * Xi_bound ** 2,
            'eps_chi >= w_0^(1/2) eps_Xi + rounding, w_0 = 39/50')
    enclosed = {tuple(int(v) for v in key.split(',')): v for (key, v) in holds['cells'].items()}
    require(set(enclosed) <= set(cell_data), 'hold enclosures only on cells of the count')
    require(all(_as_float(_budget_entry(budgets, k).get(q, 0.)) >= _as_float(v[q]) >= 0
                for (k, v) in enclosed.items() for q in HOLD_ERRORS),
            'the numbers eb, eX, xD that the leaves use are >= the enclosed ones')
    hold_count = len(holds['b'])
    for (k, extent) in hold_extent.items():
        if extent['present']:
            require(k in enclosed, 'every cell with hold data has enclosed hold errors')
            require(extent['within_J'] and extent['smallest_l'] >= 0
                    and extent['largest_l'] <= l_hold and extent['columns'] == [hold_count],
                    'no mode of a hold file is cut: |n| <= J_K, 0 <= l <= hold_lmax; one column per hold')
            require(all(q in _budget_entry(budgets, k) for q in HOLD_ERRORS),
                    'the budgets carry eb, eX, xD for every cell with hold data')
    return dict(hold_format=True, pin_weight='39/50')


def merge(ctx):
    cells = ctx.data.cells()
    cell_data = cells['cells']
    errors = ctx.data.errors()
    budgets = errors['cells']
    holds = ctx.store.summary('holds')
    meta, modes, _, _ = _state(ctx)

    totals = {}
    event_count = 0
    operations_seen = True
    hold_extent = {}
    for unit in units(ctx):
        arrays, summary = ctx.store.get(NAME, unit, NAME)
        unit_cells = [tuple(int(v) for v in k) for k in arrays['cells']]
        for (k, total) in zip(unit_cells, arrays['tot']):
            totals[k] = total
        event_count += summary['range_events']
        operations_seen &= summary['range_ops'] > 0
        hold_extent.update(zip(unit_cells, summary['hold_modes']))
    require(operations_seen and event_count == 0,
            'no product, quotient, power, exp, modulus or library value below 2^-1000 in a monitored operation')
    require(len(cell_data) > 0, 'the count has at least one cell')
    require(set(totals) == set(cell_data) == {_cell_key(key) for key in budgets},
            'the cells of the count, of the models and of the budgets are the same')

    harmonics = ({(int(n), int(l)) for (n, l) in modes}
                 | {(-int(n), -int(l)) for (n, l) in modes})
    require(harmonics == {tuple(x) for x in errors['W']} and len(harmonics) == 2 * len(modes) - 1,
            'harmonics of the cell polynomials = harmonics of the budgets')
    surrogate_harmonics = set()
    for scalar in ctx.data.field_index('surrogate')['scalars']:
        j1, j2 = (int(v) for v in scalar['key'])
        if j1 + j2 != 0:
            surrogate_harmonics.add((j1 + j2, j2))
            surrogate_harmonics.add((j1 + j2, j1))
        else:
            surrogate_harmonics.add((0, j2))
    surrogate_harmonics |= {(-n, -l) for (n, l) in surrogate_harmonics}
    require(surrogate_harmonics == harmonics,
            'harmonics of W^s (its stored pairs (j1, j2)) = harmonics of the cell polynomials')
    require(float(cells['a']) == meta['a'] and int(cells['m']) == meta['m'],
            'a and m of the cells file are those of W^s')

    nonzero_harmonics = {x for x in harmonics if x[0] != 0}
    verified = {}
    largest_ratio = 0.
    smallest_bound = math.inf
    for (k, total) in totals.items():
        require(total.shape == (3, 3, 4) and np.isfinite(total).all() and (total >= 0).all()
                and (total[:, 2] > 0).all(),
                'finite non-negative bounds, positive totals')
        entry = _budget_entry(budgets, k)
        if 'hi' in entry:
            split_part = entry['hi']
            require(len(split_part) == 1 and split_part[0]['N'] == 0
                    and {tuple(int(v) for v in n) for n in split_part[0]['al']} == nonzero_harmonics,
                    'the split part of a far cell is one part with N = 0 over all harmonics n != 0')
            parts = [(total[1][2] * VERIFIED_UP, entry), (total[2][2] * VERIFIED_UP, split_part[0])]
        else:
            parts = [(total[0][2] * VERIFIED_UP, entry)]
        verified[k] = [p[0] for p in parts]
        for (bound, used) in parts:
            used_bound = np.array([_as_float(used[q]) for q in QUANTITY_KEYS])
            require(np.isfinite(bound).all() and (bound > 0).all() and (bound <= used_bound).all(),
                    'verified deviation <= the number the leaves use, entry by entry')
            largest_ratio = max(largest_ratio, float((bound / used_bound).max()))
            smallest_bound = min(smallest_bound, float(bound.min()))
    require(smallest_bound >= 1e-100, 'smallest verified deviation >= 1e-100 (the floors add < 1e-136)')

    hold_summary = _hold_checks(cell_data, budgets, errors, holds, hold_extent)

    from . import exact_checks
    margin = exact_checks.check_disc_tables()
    geometry = exact_checks.check_geometry(meta['L0'], meta['r_c'], meta['beta_c'], meta['t_mesh'],
                                           meta['x_mesh'], [cell_data[k]['box'] for k in sorted(cell_data)])
    result = dict(m=int(cells['m']), within_budgets=True, cells=len(totals), range_events=event_count,
                  largest_verified_over_used=largest_ratio, smallest_verified=smallest_bound,
                  disc_margin=margin, geometry_state=[float(v) for v in geometry[0]],
                  geometry_boxes=[float(v) for v in geometry[1]],
                  verified={'%d,%d,%d' % k: [[float(x) for x in v] for v in bounds]
                            for (k, bounds) in verified.items()})
    result.update(hold_summary)

    budgets_verified = {}
    for (k, bounds) in verified.items():
        entry = dict(_budget_entry(budgets, k))
        entry.update(zip(QUANTITY_KEYS, map(float, bounds[0])))
        if 'hi' in entry:
            entry['hi'] = [dict(entry['hi'][0], **dict(zip(QUANTITY_KEYS, map(float, bounds[1]))))]
        budgets_verified['%d,%d,%d' % k] = entry
    budget_file = {key: v for (key, v) in errors.items() if key not in ('cells', 'fold')}
    budget_file['fold'] = {'%d,%d,%d' % k: v for (k, v) in errors['fold'].items()}
    budget_file['cells'] = budgets_verified
    ctx.store.put('errors_verified', summary=budget_file)
    result['passed'] = True
    return result
