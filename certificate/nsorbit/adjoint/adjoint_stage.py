





from fractions import Fraction

import numpy
from flint import arb

from ..arith import balls
from ..arith.checks import require
from ..arith.precision import working_precision
from ..orbit.box import require_float64_products
from ..orbit.families import PRESSURE, field_on_card
from ..orbit.tables import PRECISION, exact_arb, table_pool
from .adjoint_defect import dual_norm_bounds, run as run_cells

PARTS = 16
MEMORY = 4e9
NODES_PER_WORKER = 8


def prepare_process():

    balls.configure(keep_low_parts=True)
    table_pool()


def without_pressure(field):

    return dict(field, families=[family for family in field['families']
                                 if family['f'] != PRESSURE])


def field_names(prefix, k):

    return [prefix + '_%02d' % (index + 1) for index in range(k)]


def common_params(ctx):

    params = ctx.params
    k = params['k']
    radius = [Fraction(value) for value in params['radius']]
    require(len(radius) == k and min(radius) > 0, 'k positive radii')
    return params, k, radius


def inputs(ctx):


    params, k, radius = common_params(ctx)
    data = ctx.data
    base_state = field_on_card(without_pressure(data.half_domain('state', 0)))
    par = base_state['par']
    tangents = [field_on_card(without_pressure(data.half_domain(name, 0)))
                for name in field_names('tangent', k)]
    adjoints = [field_on_card(data.half_domain(name, 2))
                for name in field_names('adjoint', k)]
    pins = [field_on_card(data.half_domain(name, 2))
            for name in field_names('generator', k)]
    potentials = [data.potentials(name) for name in field_names('potentials', k)]
    chi = base_state['chi']
    require(bool(chi) and all(tangent['chi'] == chi for tangent in tangents),
            'the tangents share the cut-off chi_m of the centre')
    require(all(field['par'] == par for field in tangents + adjoints + pins)
            and all(potential['par'] == par and pressure['par'] == par
                    for potential, pressure in potentials),
            'all fields, potentials and their pressures share m, beta_c, L0, r_c')
    require(par['m'] == params['m'],
            'the fields have the symmetry order m of the parameters')
    require(not any(signature[0] == PRESSURE
                    for field in [base_state] + tangents + adjoints + pins
                    for signature in field['families']),
            'no pressure in the centre, the tangents, the adjoints and the pins')
    require(list(params['J_a']) == list(range(k)),
            'the adjoints are those of the rows J_a, in order')
    w0 = Fraction(params['w0'])
    rho = [Fraction(value) for value in params['rho_shape']]
    require(len(rho) == k and min(rho) > 0 and w0 > 0, 'weights rho_i > 0 and w0 > 0')
    return dict(
        base_state=base_state,
        tangents=tangents,
        adjoints=adjoints,
        pins=pins,
        potentials=[field_on_card(potential) for potential, _ in potentials],
        potential_pressures=[field_on_card(pressure) for _, pressure in potentials],
        couplings=params['c_pins'],
        radius=radius,
        rho=rho,
        w0=w0,
        chi=chi,
        m=par['m'],
        dbeta=[2 * par['m'] * Fraction(params['d_a'][index]) for index in range(k)],
        kappa_bound=Fraction(params['kappa_bound_adjoint']),
        n_sharp=int(params['rows_with_sharper_drift']),
    )


def units(ctx):
    return [str(index) for index in range(PARTS)]


def run(ctx, unit):

    prepare_process()
    with working_precision(PRECISION):
        D = inputs(ctx)
        require_float64_products()
        result = run_cells(D, part=(int(unit), PARTS), memory=MEMORY,
                           nodes_per_worker=NODES_PER_WORKER, recheck=97)
    ctx.store.put('sums',
                  arrays=dict(S=result['S'],
                              cells=numpy.asarray(result['cells'], dtype=numpy.int64).reshape(-1, 2)),
                  summary=dict(n_rechecked=result['n_rechecked'],
                              n_cells=result['n_cells'],
                              t_breaks=list(result['t_breaks']),
                              x_breaks=list(result['x_breaks']),
                              m=D['m']))


def _decimal_up(a):

    if a == 0:
        return Fraction(0)
    value = float(a.upper() if isinstance(a, arb) else a)
    return Fraction('%.17e' % (value * (1 + 1e-14) + 1e-300))


def _ball(value):

    if isinstance(value, (list, tuple)):
        mid, rad = value
        return exact_arb(mid) + arb(0, 1) * exact_arb(rad)
    return exact_arb(value)


def _upper_sqrt(v):

    return arb(v.upper()).sqrt()


def _upper_square(v):

    return arb(v.abs_upper()) ** 2


def _midpoint_and_error(v):

    t = v.mid().str(30, radius=False)
    return [Fraction(t), _decimal_up(abs(v - arb(t)))]


def merge(ctx):


    with working_precision(PRECISION):
        params, k, radius = common_params(ctx)
        parts = []
        for unit in sorted(units(ctx)):
            arrays, summary = ctx.store.get('adjoint', unit, 'sums')
            parts.append(dict(
                S=arrays['S'],
                cells=[tuple(row) for row in arrays['cells'].tolist()],
                t_breaks=[float.fromhex(value) for value in summary['t_breaks']],
                x_breaks=[float.fromhex(value) for value in summary['x_breaks']],
                n_rechecked=summary['n_rechecked'],
                m=summary['m'],
            ))
        m = parts[0]['m']
        require(all(part['n_rechecked'] > 0 for part in parts)
                and all(part['m'] == m for part in parts) and m >= 3,
                'every part rechecked some cells with a longer rule; one m >= 3')
        require(m == params['m'], 'the parts ran with the symmetry order m of the parameters')
        D = dict(
            adjoints=[0] * k,
            radius=radius,
            rho=[Fraction(value) for value in params['rho_shape']],
            w0=Fraction(params['w0']),
            m=m,
            n_sharp=int(params['rows_with_sharper_drift']),
            dbeta=[2 * m * Fraction(params['d_a'][index]) for index in range(k)],
        )
        require(sum(abs(D['dbeta'][index]) * radius[index] for index in range(k))
                <= Fraction(params['kappa_bound_adjoint']),
                'kappa bound >= sum |dbeta_i| r_i')
        bounds, norms, _ = dual_norm_bounds(parts, D)
        pairing = ctx.store.summary('defect')

        J_a = list(params['J_a'])
        U = [[_ball(value) for value in row] for row in params['U']]
        s = [_ball(value) for value in params['s']]
        lambda_bar = {(): [_ball(value) for value in params['lambda_bar_0']]}
        for i in range(k):
            lambda_bar[(i,)] = [_ball(value) for value in params['lambda_bar'][i]]
        zero = arb(0)

        def combination(j, alpha):

            if alpha not in lambda_bar:
                return zero
            return sum((U[l][j] * lambda_bar[alpha][l] for l in range(k)), zero)

        J_s = [j for j in range(k) if j not in J_a]
        epsilon_s = _ball(params['eps_s'])

        def column(alpha):
            return [combination(j, alpha) - (s[j] if alpha == (j,) else 0) for j in J_s]

        if J_s:
            delta_Ms = (_upper_sqrt(sum((_upper_square(v) for v in column(())), zero))
                        + sum((_ball(radius[i])
                               * _upper_sqrt(sum((_upper_square(v) for v in column((i,))), zero))
                               for i in J_a), zero)
                        + epsilon_s * _upper_sqrt(sum((_upper_square(v / s[i])
                                                       for i in J_s for v in column((i,))), zero)))
        else:
            delta_Ms = zero

        couplings = params['c_pins_exact']
        return dict(
            delta_adj=[_decimal_up(bound['delta']) for bound in bounds],
            parts=bounds,
            norms=norms.tolist(),
            c_norm=[_decimal_up(_upper_sqrt(sum((_upper_square(_ball(v)) for v in row), zero)))
                    for row in couplings],
            c_sup=[[_decimal_up(abs(_ball(v))) for v in row] for row in couplings],
            e_row=[_decimal_up(_upper_sqrt(sum((_upper_square(_ball(pairing['pair_b'][n][l]) - U[l][j])
                                                for l in range(k)), zero)))
                   for n, j in enumerate(J_a)],
            m0=[_midpoint_and_error(combination(j, ()) - _ball(pairing['pair_F0'][n]))
                for n, j in enumerate(J_a)],
            m1=[[_midpoint_and_error(combination(j, (i,)) - _ball(pairing['pair_Fe'][n][i])) for i in range(k)]
                for n, j in enumerate(J_a)],
            m2=pairing['m2'],
            res=pairing['res'],
            d_sup=Fraction(0),
            delta_Ms=_decimal_up(delta_Ms),
            pin_norms=[Fraction(1)] * k,
            n_rechecked=sum(part['n_rechecked'] for part in parts),
            passed=True,
        )
