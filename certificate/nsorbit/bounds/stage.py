


import sys

import numpy as np

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require
from . import cell_polynomials, second_model_summary

STAGE = 'bounds_second_model'


POLICY = dict(numpy_names='blas_free', host_numpy_scalars=False, numpy_check=True)

_potentials_module_by_monitoring = {}


def _as_float(value):

    return float.fromhex(value) if isinstance(value, str) else float(value)


def _decoded(summary):

    return {key: float.fromhex(value) if isinstance(value, str) else value for (key, value) in summary.items()}


def _suprema(monitored):

    module_name = __package__ + '.second_model_suprema'
    if monitored not in _potentials_module_by_monitoring:
        if monitored:
            require(module_name not in sys.modules,
                    'the potentials are compiled with the operator test before any other import')
            monitor.install([module_name], monitor.Policy(**POLICY))
        from . import second_model_suprema
        _potentials_module_by_monitoring[monitored] = second_model_suprema
    if monitored:
        require(module_name in monitor.loaded_modules(), 'the potentials run compiled with the operator test')
    return _potentials_module_by_monitoring[monitored]


def units(ctx):

    return ['rows-%d-%d' % (a, b) for (a, b) in cell_polynomials.row_ranges(ctx)]


def run(ctx, unit):

    potentials = _suprema(True)
    first_row, end_row = (int(k) for k in unit[len('rows-'):].split('-'))
    mesh, rows = cell_polynomials.cell_polynomial_unit(ctx, (first_row, end_row))
    geometry = dict(L0=float(mesh['L0']), r_c=float(mesh['rc']), m=mesh['m'], beta_c=mesh['beta_c'],
                    t_mesh=mesh['tb'], x_mesh=mesh['xb'])


    weights = ctx.data.weight_functions()
    t_breaks = np.array([_as_float(z) for z in weights['ZT']], dtype=np.float64)
    x_breaks = np.array([_as_float(z) for z in weights['ZX']], dtype=np.float64)
    t_grid, x_grid = potentials.potential_grid(geometry['t_mesh'], geometry['x_mesh'], t_breaks, x_breaks)

    cells = [(i, {j: dict(idx=polynomial['mode'], ex=polynomial['exponents'], C=polynomial['coefficients'],
                          e=polynomial['err_sum'], de=polynomial['err_coef'], deg=polynomial['degrees'])
                  for (j, polynomial) in rows.get(i, {}).items()})
             for i in range(first_row, end_row)]
    del rows

    monitor.start()
    try:
        arrays, counts = potentials.suprema_of_rows(geometry, mesh['modes'], cells, t_grid, x_grid, ctx.device)
    finally:
        operation_count, event_count, event_locations = monitor.report()
        monitor.stop()


    ctx.store.put('potentials', arrays=arrays,
                  summary=dict(counts, range_ops=operation_count, range_events=event_count,
                              range_sites=event_locations, L0=geometry['L0'], r_c=geometry['r_c'],
                              m=int(geometry['m']),
                              a_frame=float(geometry['beta_c']) / (2 * float(geometry['m']))))


def merge(ctx):

    potentials = _suprema(False)
    unit_names = units(ctx)
    unit_results = [ctx.store.get(STAGE, name, 'potentials') for name in unit_names]
    unit_summaries = [summary for (_, summary) in unit_results]

    counts = dict(
        float32_below=sum(s['float32_below'] for s in unit_summaries),
        float32_entries=sum(s['float32_entries'] for s in unit_summaries),
        smallest_positive_harmonic_bound=min(_as_float(s['smallest_positive_harmonic_bound'])
                                             for s in unit_summaries))
    event_count = sum(s['range_events'] for s in unit_summaries)
    fewest_operations = min(s['range_ops'] for s in unit_summaries)

    arrays = potentials.merge_rows([unit_arrays for (unit_arrays, _) in unit_results])
    smallest_strain = potentials.check_suprema(arrays, counts, event_count, fewest_operations)

    joined = type(ctx.store)(ctx.work, STAGE, 'all')
    joined.put('potentials', arrays=arrays)
    joined.close_unit(STAGE, 'all')

    first = unit_summaries[0]
    result = dict(counts, L0=_as_float(first['L0']), r_c=_as_float(first['r_c']), m=first['m'],
                  a_frame=_as_float(first['a_frame']), range_events=event_count,
                  range_ops_smallest_unit=fewest_operations, smallest_strain_sample=smallest_strain,
                  units=len(unit_results))

    polynomial_summaries = [ctx.store.get(STAGE, name, 'cell_polynomials')[1] for name in unit_names]
    result.update(cell_polynomials.merge_stats([_decoded(s['stats']) for s in polynomial_summaries]))
    ranges = cell_polynomials.join_range_summaries([_decoded(s['ranges']) for s in polynomial_summaries])
    cell_polynomials.require_ranges(ranges)
    result['cell_polynomial_ranges'] = ranges

    result.update(second_model_summary.second_model_suprema(arrays['t_grid'], arrays['x_grid'], result['L0'],
                                                           arrays['finite'], arrays['omega_sup'],
                                                           arrays['strain_opnorm']))
    result['passed'] = True
    return result
