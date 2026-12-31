














import numpy as np
import torch

from nsorbit.arith.checks import require
from nsorbit.cells.leaf_data import cell_suprema
from nsorbit.cells.leaf_setup import (
    UP,
    binary32,
    leaf_options_for_block,
    remainder_charges_of,
)
from nsorbit.cells.mode_weights import ModeWeights
from nsorbit.data.read import open_data
from nsorbit.driver.ranks import run_ranks


BLOCK_OF_OPTIONS = 1


def _cost_order(cells):

    return sorted(
        cells,
        key=lambda cell: -len(cells[cell]['DL']) * 99
        - cells[cell]['J'] * cells[cell]['coupled'],
    )


def _on_card(rank, world, rendezvous, data_root, cell_order, oversampling):

    torch.cuda.set_device(rank)
    data = open_data(data_root)
    cells = data.cells()['cells']
    results = []
    for cell in cell_order[rank::world]:
        constants, suprema, deactivated = cell_suprema(
            cells[cell]['box'], data.model(cell), oversampling, True)
        results.append(
            (cell, constants, sorted(suprema.items()), sorted(deactivated.items())))
        torch.cuda.empty_cache()
    return results


def charges_table(constants, cells, Q, beta, ups, remainder, harmonics_of):






    cell_order = sorted(constants)

    ell = np.array([
        binary32((cells[cell]['box'][1] - cells[cell]['box'][0]) / 2
                 / np.sqrt(Q * (Q + 1)))
        for cell in cell_order
    ])
    rows = []
    for cell, half_width in zip(cell_order, ell):
        deactivated = [x for d, x in constants[cell][2]]
        first = sum(x[0] / beta + 2 * ups * x[2] ** 2 for x in deactivated)
        second = sum(.5 * x[4] * x[1] * half_width / beta for x in deactivated)
        third = sum(.5 * x[4] * x[1] / half_width / beta + 2 * ups * x[3] ** 2
                    for x in deactivated)
        rows.append([first, second, third])
    up_squared = UP ** 2
    charges = np.array(rows) * up_squared
    field_constants = [
        remainder.field_constants(cell, constants[cell][0], harmonics_of(cell))
        for cell in cell_order
    ]
    remainder_charges = np.array(
        [remainder.deactivated_charges(cell)[0] for cell in cell_order])
    charges = (charges + remainder_charges) * UP
    return cell_order, ell, charges, field_constants


def units(ctx):
    return ['all']


def run(ctx, unit):

    options = leaf_options_for_block(ctx, BLOCK_OF_OPTIONS)
    mode_weights = ModeWeights(ctx.data.weights())
    require(mode_weights.beta is not None and mode_weights.upsilon is not None,
            'the mode-rule table gives beta and upsilon')
    cells = ctx.data.cells()['cells']
    cost_order = _cost_order(cells)
    world = torch.cuda.device_count()
    constants_by_cell = {}
    for card_results in run_ranks(_on_card, world, ctx.store.open_dir(),
                                  ctx.data.root, cost_order, options.oversampling):
        for cell, constants, suprema, deactivated in card_results:
            constants_by_cell[cell] = (constants, suprema, deactivated)
    require(set(constants_by_cell) == set(cells), 'constants for every cell, once')
    remainder = remainder_charges_of(ctx, options)
    cell_order, ell, charges, field_constants = charges_table(
        constants_by_cell, cells, options.Q, mode_weights.beta,
        mode_weights.upsilon, remainder, lambda cell: list(ctx.data.model(cell)))
    ctx.store.put('cell_constants', summary=dict(
        cells=[list(cell) for cell in cell_order],
        constants=[
            [constants_by_cell[cell][0],
             [[d, x] for d, x in constants_by_cell[cell][1]],
             [[d, x] for d, x in constants_by_cell[cell][2]]]
            for cell in cell_order
        ],
        oversampling=options.oversampling,
        ball=1,
        traceless_rounding=0,
        without_shifts=0,
    ))
    ctx.store.put('deactivated_charges', arrays=dict(
        cell=np.array(cell_order, dtype=np.int64),
        box=np.array([cells[cell]['box'] for cell in cell_order]),
        ell=ell,
        charges=charges,
        lam=np.array([x['lambda'] for x in field_constants]),
        g0=np.array([x['g0'] for x in field_constants]),
        gp=np.array([x['g_prime'] for x in field_constants]),
    ))


def merge(ctx):

    summary = ctx.store.get('cell_suprema', 'all', 'cell_constants')[1]
    return dict(
        oversampling=summary['oversampling'],
        ball=summary['ball'],
        traceless_rounding=summary['traceless_rounding'],
        without_shifts=summary['without_shifts'],
        n_cells=len(summary['cells']),
        passed=True,
    )
