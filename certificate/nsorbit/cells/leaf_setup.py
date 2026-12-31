








from dataclasses import dataclass, field
from fractions import Fraction
from typing import Optional

import numpy

from nsorbit.cells import closing
from nsorbit.cells.charges import ChargeOptions, RemainderCharges
from nsorbit.data import require


UP = 1 + 1e-12


def binary32(v):

    return float(numpy.float32(v))


def shade_down(x):

    return float(x) - 1e-15 * abs(float(x))


@dataclass
class LeafOptions:
    c: Fraction
    w0: Fraction
    theta: Fraction = Fraction(4, 5)
    Q: int = 9
    oversampling: int = 10
    l_star: int = 78
    eta_floor: float = .35
    eta_gain: float = 0.
    eta_margin: float = .006
    eta_cap: Optional[tuple] = None
    upsilon_gain: float = 20.
    upsilon_strain: float = 2.5
    shares: tuple = (.4, .4, .1, .1, 0., 0.)
    shares_low: Optional[tuple] = None
    l_shares_low: int = 3
    theta_B: float = .5
    beta_max: float = .04
    beta_gain: float = .01
    beta_add: float = 0.
    port_reach: int = 2
    port_reach_low: int = 3
    l_ports_low: int = -1
    band_ports: int = 0
    c_raise: Fraction = Fraction(0)
    l_raise: int = 35
    lowering_reach: int = -1
    closing_far: Optional[tuple] = None
    closing_far_root: int = 0
    row_weights: Optional[list] = None
    runs: list = field(default_factory=list)
    closing_base_from: int = 0
    common_part: bool = True
    volume_retries: int = 1
    split_large: Optional[tuple] = None



FIXED = (
    ('ball', '1'), ('fixtr', '0'), ('nsh', '1'), ('clo', '2'), ('s', '1'),
    ('sa', '1'), ('dop', '0'), ('elv', '0'), ('nout', '0'), ('nox', '0'),
    ('xk', 'diag'), ('lc', '0'), ('gb', '0,1'), ('bp', '0'), ('sub', ''),
    ('win', ''), ('one', ''), ('pre', ''), ('stage', ''), ('tree', ''),
    ('maps', '0'), ('pipe', '0'),
)
NUMERIC_FIXED = ('s', 'sa', 'dop', 'elv')
IGNORED = ('tau', 'fp', 'joint')

SCALARS = (
    ('c', 'c', Fraction), ('w0', 'w0', Fraction), ('the', 'theta', Fraction),
    ('Q', 'Q', int), ('os', 'oversampling', int), ('ls', 'l_star', int),
    ('ely', 'eta_floor', float), ('elf', 'eta_gain', float),
    ('els', 'eta_margin', float), ('upc', 'upsilon_gain', float),
    ('P0', 'upsilon_strain', float), ('lh', 'l_shares_low', int),
    ('thB', 'theta_B', float), ('b0', 'beta_max', float),
    ('b1', 'beta_gain', float), ('b2', 'beta_add', float),
    ('dp', 'port_reach', int), ('dp3', 'port_reach_low', int),
    ('lp3', 'l_ports_low', int), ('bp', 'band_ports', int),
    ('dc', 'c_raise', Fraction), ('ldc', 'l_raise', int),
    ('cbud', 'lowering_reach', int), ('p3r', 'closing_far_root', int),
    ('mref', 'closing_base_from', int),
    ('com', 'common_part', lambda s: bool(int(s))),
    ('xqm', 'volume_retries', int),
)


def _floats(s):
    return tuple(float(x) for x in s.split(','))


def _level_pair(s):
    x, L = s.split(':')
    return (float(x), int(L))


def _row_table(s):
    table = []
    for item in s.split(','):
        a, t = item.split(':')
        table.append((int(a), float(t)))
    return table


def _ints(s):
    return [int(x) for x in s.split(',')]


def _splitting(s):
    J, cuts = s.split(':', 1)
    return (int(J), tuple(int(x) for x in cuts.split(',')))


STRUCTURED = (
    ('sh', 'shares', _floats), ('shh', 'shares_low', _floats),
    ('elc', 'eta_cap', _level_pair), ('pd3', 'closing_far', _level_pair),
    ('tlo', 'row_weights', _row_table), ('lref', 'runs', _ints),
    ('lsp', 'split_large', _splitting),
)


def leaf_options(text):

    for key, value in FIXED:
        if key in text:
            given = text[key]
            require(str(given) == value
                    or (key in NUMERIC_FIXED and float(given) == float(value)),
                    'the option ' + key + ' has the value ' + value)
    known = ({k for k, _ in FIXED} | set(IGNORED)
             | {k for k, _, _ in SCALARS} | {k for k, _, _ in STRUCTURED})
    require(set(text) <= known, 'every option is one the leaves know')
    values = {}
    for key, name, kind in SCALARS:
        if key in text:
            values[name] = kind(text[key])
    for key, name, kind in STRUCTURED:
        if text.get(key, ''):
            values[name] = kind(text[key])
    return LeafOptions(**values)


def remainder_charges(opt, cells, bounds, last_block, run_of, charge_options=None):

    tau_max = max(closing.row_weight(l) for l in range(opt.l_star + 1))
    return RemainderCharges(bounds, cells['cells'],
                            options=charge_options or ChargeOptions(),
                            tau_max=tau_max, Q=opt.Q, l_star=opt.l_star,
                            last_block=last_block, mode_rule=True,
                            block_run=run_of)


class BlockRules:


    def __init__(self, opt, cells, mode_rule):
        self.opt = opt
        self.cells = cells
        self.q, self.m, self.a = cells['q'], cells['m'], cells['a']
        self.rule = mode_rule
        rule = mode_rule
        require(tuple(Fraction(x).limit_denominator(1000)
                      for x in (rule.c, rule.w0, rule.theta))
                == (opt.c, opt.w0, opt.theta),
                'the mode rule is made for the c, w0, theta of the forms')
        table = opt.row_weights
        require(table is None or (table[0][0] == 0 and all(t >= 0 for _, t in table)),
                'the table of row weights starts at l = 0 and has entries >= 0')
        require(0 <= opt.c_raise < opt.c, 'the raised c stays below c')
        self.run_cuts = list(opt.runs) + [opt.l_star + 1]
        self._mode_weights = {}

    def ancestor(self, K):

        while K not in self.rule.cell_column:
            K = (K[0] - 1, K[1] >> 1, K[2] >> 1)
        return K

    def last_block(self, K):

        return min(self.opt.l_star, self.rule.last_block(self.ancestor(K)))

    def run_of(self, l):

        a = abs(l)
        cuts = self.run_cuts
        if a < cuts[0] or a >= cuts[-1]:
            r0 = r1 = a
        else:
            r0 = max(x for x in cuts if x <= a)
            r1 = min(x for x in cuts if x > a) - 1
        if l > 0:
            return (r0, r1)
        if l == 0:
            return (-r1, r1)
        return (-r0, -r1)

    def weights(self, K, n, l):

        if l < 0:
            n, l = -n, -l
        a, b = self.run_of(l)
        b = min(b, self.last_block(K))
        require(a <= l <= b, 'the block lies in its run')
        cell = self.ancestor(K)
        mode_weights = self._mode_weights
        if l == 0:
            key = (K, abs(n))
            if key not in mode_weights:
                plus, minus = ([Fraction(x) for x in self.rule.on_run(cell, s * n, 0, b)]
                               for s in (1, -1))
                w = [min(x, y) for x, y in zip(plus, minus)]
                w[1] = max(w[1], 0)
                mode_weights[key] = tuple(w)
            return mode_weights[key]
        key = (K, n, a)
        if key not in mode_weights:
            if len(mode_weights) >= 10 ** 5:
                mode_weights.clear()
            w = [Fraction(x) for x in self.rule.on_run(cell, n, a, b)]
            w[1] = max(w[1], 0)
            mode_weights[key] = tuple(w)
        return mode_weights[key]

    def row_weight_nominal(self, l):
        return closing.row_weight(l)

    def row_weight(self, l):

        table = self.opt.row_weights
        if table is None:
            return closing.row_weight(l)
        tau = None
        for a, t in table:
            if abs(l) >= a:
                tau = t
        return tau if tau != 0 else self.row_weight_nominal(l)

    def ports_near(self, a, b):

        d = abs(a - b)
        return d <= self.opt.port_reach or (
            d <= self.opt.port_reach_low and max(abs(a), abs(b)) <= self.opt.l_ports_low)


class LeafSetup(BlockRules):


    def __init__(self, opt, cells, q_of_cell, mode_rule, bounds, suprema,
                 columns=None, models=None, smw=1.5e8):
        super().__init__(opt, cells, mode_rule)
        self.Q_of = q_of_cell
        self.suprema = suprema
        self.eps = remainder_charges(opt, cells, bounds, self.last_block, self.run_of)
        self.columns = columns
        self.models = models
        from nsorbit.cells.columns import ColumnIndex
        self.column_index = ColumnIndex(self)
        self.lowering_memo = {}
        self.engine = dict(smw=smw)
        self.units_read = []


class DataColumns:


    def __init__(self, data, port_sets):
        import torch
        self.data = data
        self.port_sets = port_sets
        self._tensor = torch.from_numpy
        self._cells_of_name = {}

        self.index_cache = {}

    def cells_of(self, name):

        if name not in self._cells_of_name:
            self._cells_of_name[name] = set(self.data.port_cells(name))
        return self._cells_of_name[name]

    def holds(self, K):
        h = self.data.hold(K)
        if h is None:
            return None
        t = self._tensor
        return dict(k=self.data.hold_count(K),
                    b={s: t(v) for s, v in h['b'].items()},
                    Xl={s: t(v) for s, v in h['Xb'].items()},
                    Xh={s: t(v) for s, v in h['Xc'].items()})

    def hold_keys(self, K):

        if hasattr(self.data, 'hold_index'):
            members = self.data.hold_index(K)
        else:
            members = self._hold_members(K)
        if members is None:
            return None
        return dict(k=self.data.hold_count(K),
                    b=dict.fromkeys(members['b']),
                    Xl=dict.fromkeys(members['Xb']),
                    Xh=dict.fromkeys(members['Xc']))

    def _hold_members(self, K):

        import os
        from nsorbit.data.read import COUNT, cell_name
        file_name = cell_name(K) + '.npz'
        require('/' not in file_name and '\\' not in file_name and '..' not in file_name,
                'the hold file of a cell lies in the holds folder')
        path = self.data._path(COUNT, 'holds', file_name)
        if not os.path.exists(path):
            return None
        members = {'b': [], 'Xb': [], 'Xc': []}
        with numpy.load(path, allow_pickle=False) as archive:
            for member in archive.files:
                part, n, l = member.rsplit('_', 2)
                members[part].append((int(n), int(l)))
        return members

    def port_folders(self, K):
        t = self._tensor
        for name in self.port_sets:
            if K not in self.cells_of(name):
                continue
            x = self.data.port(name, K)
            if x is not None:
                yield dict(ids=x['ids'],
                           w={s: (t(M), pos) for s, (M, pos) in x['w'].items()},
                           u={s: (t(M), pos) for s, (M, pos) in x['u'].items()})

    def port_ids(self, K):

        for name in self.port_sets:
            if K not in self.cells_of(name):
                continue
            if (name, K) in self.index_cache:
                x = self.index_cache.pop((name, K))
            else:
                x = self.data.port_index(name, K)
            yield dict(ids=x['ids'],
                       w={s: (None, pos) for s, pos in x['wcol'].items()},
                       u={s: (None, pos) for s, pos in x['ucol'].items()})


def option_sets(ctx):

    first = []
    previous = None
    for l in range(ctx.params['l_star'] + 1):
        options = ctx.data.block_options(l)
        if l == 0 or options != previous:
            first.append(l)
        previous = options
    return first


def _double(v):
    return float.fromhex(v) if isinstance(v, str) else v


def leaf_setup_of(ctx, first_block, with_columns=True):

    from nsorbit.cells.mode_weights import ModeWeights
    data = ctx.data
    run = data.block_options(first_block)
    opt = leaf_options(run['options'])
    cells = data.cells()
    q_of_cell = {K: entry['Q'] for K, entry in cells['cells'].items()}
    summary = ctx.store.get('cell_suprema', 'all', 'cell_constants')[1]
    require(summary['oversampling'] == opt.oversampling
            and summary.get('ball', 0) >= 1
            and summary['traceless_rounding'] == 0
            and summary['without_shifts'] == 0,
            'the cell constants are made as the leaves need them')
    suprema = {}
    for K, (constants, sup, classes) in zip(summary['cells'], summary['constants']):
        suprema[tuple(K)] = ({k: _double(v) for k, v in constants.items()},
                             {int(d): [_double(v) for v in vs] for d, vs in sup},
                             {int(d): [_double(v) for v in vs] for d, vs in classes})
    n_ports = int(run['port_folders'])
    folders = data.port_folders()
    require(len(folders) >= n_ports,
            'the count has a port folder for each port of the run')
    names = folders[:n_ports]
    require(all(name == '%03d' % i for i, name in enumerate(names)),
            'the port folders of the run are 000, 001, ... in this order')
    if run['hold_folders'] > 0:
        import os
        from nsorbit.data.read import COUNT
        require(os.path.isdir(data._path(COUNT, 'holds')),
                'the count has a holds folder when the run has held parts')
    columns = (DataColumns(data, names)
               if with_columns and (n_ports or run['hold_folders']) else None)
    S = LeafSetup(opt, cells, q_of_cell, ModeWeights(data.weights()), data.errors(),
                  suprema, columns, models=data.model)
    S.units_read = ctx.store.units_read()
    return S


def leaf_options_for_block(ctx, block):
    return leaf_options(ctx.data.block_options(block)['options'])


def remainder_charges_of(ctx, opt):

    from nsorbit.cells.mode_weights import ModeWeights
    data = ctx.data
    cells = data.cells()
    rules = BlockRules(opt, cells, ModeWeights(data.weights()))
    return remainder_charges(opt, cells, data.errors(), rules.last_block, rules.run_of)
