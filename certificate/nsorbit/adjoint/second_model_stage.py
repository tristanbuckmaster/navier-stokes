
from fractions import Fraction

from ..orbit.families import field_on_card
from .adjoint_stage import prepare_process, without_pressure
from .second_model import second_model_distance


def units(ctx):
    return ['all']


def run(ctx, unit):
    prepare_process()
    data = ctx.data
    base_state = field_on_card(without_pressure(data.half_domain('state', 0)))
    second = field_on_card(without_pressure(data.half_domain('surrogate', 0)))
    distances = second_model_distance(base_state, second, str(float(Fraction(ctx.params['w0']))))
    ctx.store.put('distance', summary={name: Fraction(value) for name, value in distances.items()})


def merge(ctx):
    _, summary = ctx.store.get('second_model', 'all', 'distance')
    return dict(summary, passed=True)
