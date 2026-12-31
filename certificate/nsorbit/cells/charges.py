














import math
from fractions import Fraction
from typing import NamedTuple

import numpy

from nsorbit.arith.checks import require
from nsorbit.cells import budgets

RAISE = 1 + 1e-12
KAPPA_7 = 3.5 ** 0.5 * (1 + 1e-15)
KAPPA_9 = 3 / 8 ** 0.5 * RAISE

PI_BELOW = Fraction(314159265358979, 10 ** 14)

BULK = ('eS', 'eW', 'eG', 'eO')
CLASS_BOUNDS = ('dW', 'dO', 'dS', 'dG')
PERP = ('pG', 'pS', 'pO', 'pW')
HOLD = ('xD', 'eX', 'pX', 'eb')
PART_WEIGHTS = ('beta', 'upL', 'upH')


def single(v):

    return float(numpy.float32(v))


def upward(v):

    return v * RAISE + (1e-300 if v else 0.0)


def below(a, b):

    return a - b * RAISE - 1e-13 * (abs(a) + abs(b))


def admissible(v):

    return isinstance(v, float) and (v == 0 or 1e-100 < v < 1e100)


def pairs(seq):

    return [tuple(map(int, t)) for t in seq]


def symmetric(S):

    return set(S) == {(-p, -q) for (p, q) in S}


def tail_perp(X):

    return (
        upward(X['pS'] / X['beta1'] + 2 * X['upsilon_perp'] * X['pW'] ** 2),
        upward(KAPPA_9 * X['pG'] / X['beta2']),
        upward(KAPPA_9 * X['pG'] / X['beta3'] + 2 * X['upsilon_perp'] * X['pO'] ** 2),
    )


class ChargeOptions(NamedTuple):
    upsilon_cap: float = 40.0
    upsilon_share: float = 0.07
    length_base: float = 1.0
    length_slope: float = 0.1
    second_length: bool = True
    beta: float = 0.3
    gamma_o: float = 0.004
    gamma_T_factor: float = 0.02
    upsilon_b_factor: float = 5.0
    class_beta: float = 0.5
    class_upsilon_share: float = 0.05
    gamma_D: float = 0.01
    frequency_share: float = 0.02


SCALAR_FREE_NUMBERS = ('upsilon', 'upsilon_perp', 'upsilon_b', 'gamma_o', 'gamma_T', 'gamma_D',
                       'beta1', 'beta2', 'beta3', 'ell', 'L')


class FreeNumbers(NamedTuple):

    upsilon: float
    upsilon_perp: float
    upsilon_b: float
    gamma_o: float
    gamma_T: float
    gamma_D: float
    beta1: float
    beta2: float
    beta3: float
    ell: float
    L: float
    classes: tuple

    def items(self):
        return [(name, getattr(self, name)) for name in SCALAR_FREE_NUMBERS] + [('classes', list(self.classes))]


class RemainderCharges:


    def __init__(self, bounds, cells, *, options, tau_max, Q, l_star, last_block, mode_rule, block_run):
        require(set(bounds['cells']) == set(cells), "the bounds cover exactly the cells")
        W = {tuple(map(int, a)) for a in bounds['W']}
        require(symmetric(W) and (0, 0) in W, "the harmonics are closed under negation and contain 0")
        require(admissible(bounds['ea']) and int(bounds['lb']) >= 0, "eps_a and l_b are admissible")
        known_keys = set(BULK + PERP + HOLD) | {'cls', 'hi', 'ups', 'L'}
        for c, x in bounds['cells'].items():
            require(set(x) <= known_keys, f"unknown bound on the cell (cell {c})")
            require(all(admissible(x[k]) and x[k] > 0 for k in ('ups', 'L') if k in x),
                    f"upsilon_K, L_K > 0 (cell {c})")
            require(all(admissible(x[k]) for k in BULK), f"eps_W, eps_Om, eps_S, eps_G admissible (cell {c})")
            require(all(admissible(x.get(k, 0.0)) for k in BULK + PERP + HOLD), f"bounds admissible (cell {c})")
            class_harmonics = []
            for y in x.get('cls', []):
                a = pairs(y['al'])
                require(symmetric(a) and set(a) <= W, f"class closed under negation, inside W (cell {c})")
                require(all(admissible(y[k]) for k in CLASS_BOUNDS), f"class bounds admissible (cell {c})")
                class_harmonics += a
            require(len(class_harmonics) == len(set(class_harmonics)), f"classes are disjoint (cell {c})")
            for y in x.get('hi', []):
                a = set(pairs(y['al']))
                require(bool(a) and symmetric(a) and a <= W, f"part of long harmonics inside W (cell {c})")
                require(isinstance(y['N'], int) and y['N'] >= 0 and all(abs(p) > 2 * y['N'] for (p, q) in a),
                        f"the part has only harmonics with |n| > 2N (cell {c})")
                require(all(admissible(y[k]) for k in BULK), f"bounds of the part admissible (cell {c})")
                require(all(admissible(y[k]) and y[k] > 0 for k in PART_WEIGHTS),
                        f"beta, upsilon of the part > 0 (cell {c})")
        given = bounds.get('fold', {})
        folded = {c: set(pairs(given.get(c, []))) for c in bounds['cells']}
        require(set(given) <= set(bounds['cells']), "folded harmonics only on cells")
        require(all(symmetric(v) and v <= W for v in folded.values()),
                "folded harmonics closed under negation, inside W")
        require(not any(folded[c] and bounds['cells'][c].get('cls') for c in folded),
                "no cell has both folded harmonics and classes")

        self.bounds = bounds
        self.cells = cells
        self.W = W
        self.folded = folded
        self.eps_a = bounds['ea']
        self.l_b = bounds['lb']
        self.options = options
        self.tau_max = float(tau_max)
        self.Q = Q
        self.l_star = l_star
        self.last_block = last_block
        self.mode_rule = mode_rule
        self.block_run = block_run
        self._free_numbers_by_cell = {}
        self._model_harmonics_by_cell = {}
        self._class_region_results = {}

    def forget_free_numbers(self, cell):
        self._free_numbers_by_cell.pop(cell, None)

    def free_numbers(self, cell):

        if cell in self._free_numbers_by_cell:
            return self._free_numbers_by_cell[cell]
        o = self.options
        x = self.bounds['cells'][cell]

        def eps(k):
            return x.get(k, 0.0)

        r1, r2, z1, z2 = self.cells[cell]['box']
        Q = self.Q
        t = self.tau_max * self.cells[cell]['taufac']
        axis = int(r1 == 0)
        ell = single((r2 - r1) / 2 / math.sqrt(Q * (Q + 1)))
        L = single(o.length_base + o.length_slope * math.hypot(r2, z2))

        def upsilon_of(a, b):

            if not (a or b):
                return 0.0
            return single(min(o.upsilon_cap * t, math.sqrt(t * o.upsilon_share / (2 * (a * a + (L * b) ** 2)))))


        m1 = (1.0 if axis else r1) * min((Q + 1) * (Q + 2 + axis) * 4 / (r2 - r1) ** 2,
                                         (Q + 1) * (Q + 2) * 4 / (z2 - z1) ** 2)
        upsilon = upsilon_of(eps('eW'), eps('eO'))
        if 'ups' in x and upsilon:
            upsilon = single(x['ups'])
        class_numbers = []
        for y in x.get('cls', []):
            u = 0.0
            if y['dW'] or y['dO']:
                u = single(min(o.upsilon_cap * t, o.class_upsilon_share
                               / (2 * (y['dW'] ** 2 + (o.length_base * y['dO']) ** 2 + 1e-300))))
            class_numbers.append((single(o.class_beta), u))
        numbers = FreeNumbers(
            upsilon=upsilon,
            upsilon_perp=upsilon_of(eps('pW'), eps('pO')),
            upsilon_b=single(o.upsilon_b_factor * t) if eps('eb') else 0.0,
            gamma_o=single(o.gamma_o) if eps('eX') else 0.0,
            gamma_T=single(o.gamma_T_factor * m1) if eps('pX') else 0.0,
            gamma_D=single(o.gamma_D) if eps('xD') else 0.0,
            beta1=single(o.beta),
            beta2=single(o.beta / L),
            beta3=single(o.beta * ell),
            ell=ell,
            L=single(x['L']) if 'L' in x else (L if o.second_length else ell),
            classes=tuple(class_numbers),
        )
        require(all(v > 0 for v in (numbers.beta1, numbers.beta2, numbers.beta3, numbers.ell, numbers.L)),
                f"beta_i, ell_K, L_K > 0 (cell {cell})")
        number_and_bound = ((numbers.upsilon, eps('eW') or eps('eO')),
                            (numbers.upsilon_perp, eps('pW') or eps('pO')),
                            (numbers.upsilon_b, eps('eb')),
                            (numbers.gamma_o, eps('eX')),
                            (numbers.gamma_T, eps('pX')),
                            (numbers.gamma_D, eps('xD')))
        require(all((v > 0) == bool(b) for v, b in number_and_bound),
                f"a free number is positive exactly when its bound is not 0 (cell {cell})")
        require(all(b > 0 and (u > 0) == bool(y['dW'] or y['dO'])
                    for (b, u), y in zip(numbers.classes, x.get('cls', []))),
                f"beta_i > 0, and upsilon_i > 0 exactly for classes with eps_W or eps_Om (cell {cell})")
        self._free_numbers_by_cell[cell] = numbers
        return numbers

    def field_constants(self, cell, C, harmonics):

        x = self.bounds['cells'][cell]
        h = set(harmonics)
        covered = {tuple(t) for y in x.get('cls', []) for t in y['al']}
        require(h <= self.W and not (h & self.folded[cell]) and self.W - h - self.folded[cell] <= covered,
                f"every harmonic has a model, is folded or lies in a class (cell {cell})")
        if cell not in self._model_harmonics_by_cell:
            self._model_harmonics_by_cell[cell] = numpy.array(sorted(h))
        s = x['eS'] + x.get('pS', 0.0)
        g = x['eG'] + x.get('pG', 0.0)
        out = dict(C)
        out['lambda'] = upward(C['lambda'] + s)
        out['g0'] = upward(C['g0'] + g)
        out['g_prime'] = upward(C['g_prime'] + 2 * g)
        parts = x.get('hi', [])
        out['lambda'] = upward(out['lambda'] + sum(y['eS'] for y in parts))
        out['g_prime'] = upward(out['g_prime'] + sum(y['eG'] for y in parts))
        return out

    def in_class_region(self, cell, i, n, l):

        key = (cell, i, n, l)
        if key in self._class_region_results:
            return self._class_region_results[key]
        J = self.cells[cell]['J']
        top = self.last_block(cell)
        model = self._model_harmonics_by_cell[cell]
        a = numpy.array(self.bounds['cells'][cell]['cls'][i]['al'])
        s = numpy.array([n, l]) - a
        s = s[(numpy.abs(s[:, 0]) > J) | (numpy.abs(s[:, 1]) > top)]

        inside = ((numpy.abs(s[:, None, 0] + model[None, :, 0]) <= J)
                  & (numpy.abs(s[:, None, 1] + model[None, :, 1]) <= top))
        reached = bool(inside.any(axis=1).all())
        result = len(s) > 0 and ((self.mode_rule and bool((numpy.abs(s[:, 1]) > top).any())) or not reached)
        self._class_region_results[key] = result
        return result

    def long_harmonic_terms(self, cell, n):

        out = [0.0] * 5
        for part in self.bounds['cells'][cell].get('hi', []):
            beta, u_low, u_high = part['beta'], part['upL'], part['upH']
            high = n is None or abs(n) > part['N']
            f = upward(1 + 1 / beta) if high else beta
            if n is None:
                f = max(f, beta)
            u = upward(u_low + u_high) if high else u_high
            terms = (f * part['eS'], f * KAPPA_9 * part['eG'], 2 * u * part['eW'] ** 2,
                     2 * u * part['eO'] ** 2, 1 / (u_high if high else u_low))
            out = [upward(a + b) for a, b in zip(out, terms)]
        return out

    def _row_numbers(self, cell, l, nu, tau):
        f = self.free_numbers(cell)
        x = self.bounds['cells'][cell]
        low = abs(l) <= self.l_b
        eps_1 = upward(self.eps_a / (2 * math.pi))
        X = {k: x.get(k, 0.0) for k in BULK + PERP}
        X['eps_1'] = eps_1
        X['upsilon'] = f.upsilon
        X['upsilon_perp'] = f.upsilon_perp
        X['upsilon_freq'] = single(self.options.upsilon_cap * tau) if nu and eps_1 else 0.0
        X['upsilon_b'] = f.upsilon_b if low else 0.0
        X['gamma_o'] = f.gamma_o if low else 0.0
        X['beta1'] = f.beta1
        X['beta2'] = f.beta2
        X['beta3'] = f.beta3
        return X

    def mode_charges(self, cell, box, n, l, m, Q, weights, lower_weight, C, ell, shares, tau):

        e, e_omega, a_omega, a_s, a_v = weights
        f = self.free_numbers(cell)
        require(ell == f.ell, f"the length ell of the mode is ell_K (cell {cell})")
        nu = max(abs(2 * x - n) for x in self.block_run(l))
        X = self._row_numbers(cell, l, nu, tau)
        gamma_T = f.gamma_T if abs(l) <= self.l_b else 0.0
        r2 = 1.0 if box[0] == 0 else box[1]
        L = f.L
        g = KAPPA_9 * X['eG']
        if X['upsilon_freq']:
            k_minus = max(abs(n) * m - 1, 1)
            omega = 2 * math.pi * nu * X['eps_1']
            cap = self.options.frequency_share * k_minus ** 2 / ((box[1] ** 2 + box[3] ** 2) * omega ** 2)
            X['upsilon_freq'] = single(min(X['upsilon_freq'], cap))
        a_omega = below(lower_weight(a_omega), 2 * X['upsilon'] * X['eW'] ** 2)
        a_s = below(lower_weight(a_s), X['gamma_o'])
        a_v = below(lower_weight(a_v), 2 * X['upsilon'] * X['eO'] ** 2
                    + X['upsilon_freq'] * (2 * math.pi * nu * X['eps_1'] * RAISE) ** 2)
        T = tail_perp(X)
        H = self.long_harmonic_terms(cell, n)
        if any(H):
            a_omega = below(a_omega, H[2])
            a_v = below(a_v, H[3])
        b = budgets.tail_budgets(box, n * m, Q, lower_weight(e), lower_weight(e_omega),
                                 below(a_omega, X['eS'] + H[0]),
                                 below(a_s, (g + H[1]) * L),
                                 below(a_v, (g + H[1]) / ell),
                                 C, ell, shares,
                                 (upward(r2 * (2 * T[0] + T[1]) + gamma_T), upward(r2 * T[2])))
        if b is None:
            return (None, {})
        x_om = upward(2 * X['eS'] + X['beta1'] * X['pS'])
        x_s = upward(g * (L + ell) + KAPPA_9 * X['pG'] * X['beta3'])
        x_v = upward(2 * g / L + KAPPA_9 * X['pG'] * X['beta2'])
        ups = upward(sum(1 / X[k] for k in ('upsilon', 'upsilon_perp', 'upsilon_freq', 'upsilon_b') if X[k]))
        if any(H):
            x_om = upward(x_om + 2 * H[0])
            x_s = upward(x_s + H[1] * (L + ell))
            x_v = upward(x_v + 2 * H[1] / L)
            ups = upward(ups + H[4])
        classes = self.bounds['cells'][cell].get('cls', [])
        for i, ((beta, u), y) in enumerate(zip(f.classes, classes)):
            if self.in_class_region(cell, i, n, l):
                x_om = upward(x_om + beta * y['dS'])
                x_s = upward(x_s + beta * .5 * KAPPA_7 * y['dG'] * ell)
                x_v = upward(x_v + beta * .5 * KAPPA_7 * y['dG'] / L)
                ups = upward(ups + (1 / u if u else 0.0))
        if gamma_T:
            b['gamma_s'] = (b['gamma_s'] + gamma_T) / 2 / RAISE
        return (b, {'a_om': a_omega, 'a_s': a_s, 'a_v': a_v,
                    'x_om': x_om, 'x_s': x_s, 'x_v': x_v, 'ups': ups})

    def band_charges(self, cell, mode, ell):

        X = self._row_numbers(cell, mode[1], 0, 0.0)
        f = self.free_numbers(cell)
        require(ell == f.ell, f"the length ell of the band mode is ell_K (cell {cell})")
        T = tail_perp(X)
        H = self.long_harmonic_terms(cell, mode[0])
        return (
            upward(X['eS'] + 2 * X['upsilon'] * X['eW'] ** 2 + T[0] + H[0] + H[2]),
            upward((KAPPA_9 * X['eG'] + H[1]) * f.L + X['gamma_o'] + T[1]),
            upward((KAPPA_9 * X['eG'] + H[1]) / ell + 2 * X['upsilon'] * X['eO'] ** 2 + T[2] + H[3]),
        )

    def numbers_used(self, cell, holds=True):

        x = self.bounds['cells'][cell]
        omitted = {'cls', 'hi'} | (set() if holds else set(HOLD))
        entry = sorted((k, v) for k, v in x.items() if k not in omitted)
        parts = [sorted((k, sorted(map(tuple, v)) if k == 'al' else v) for k, v in y.items())
                 for y in x.get('hi', [])]
        classes = [(sorted(map(tuple, y['al'])),) + tuple(y[k] for k in CLASS_BOUNDS)
                   for y in x.get('cls', [])]
        free = sorted(kv for kv in self.free_numbers(cell).items()
                      if holds or kv[0] not in ('upsilon_b', 'gamma_o', 'gamma_T', 'gamma_D'))
        return (entry, parts, classes, sorted(self.folded[cell]), free,
                self.eps_a, self.l_b if holds else None, self.options.upsilon_cap, self.l_star)

    def deactivated_charges(self, cell, n=None):

        f = self.free_numbers(cell)
        out = numpy.zeros(3)
        for (beta, u), y in zip(f.classes, self.bounds['cells'][cell].get('cls', [])):
            out += numpy.array([y['dS'] / beta + 2 * u * y['dW'] ** 2,
                                .5 * KAPPA_7 * y['dG'] * f.L / beta,
                                .5 * KAPPA_7 * y['dG'] / f.ell / beta + 2 * u * y['dO'] ** 2]) * RAISE
        X = self._row_numbers(cell, 0, 0, 0.0)
        T = tail_perp(X)
        H = self.long_harmonic_terms(cell, n)
        out += numpy.array([X['eS'] + 2 * X['upsilon'] * X['eW'] ** 2 + T[0] + H[0] + H[2],
                            (KAPPA_9 * X['eG'] + H[1]) * f.L + T[1],
                            (KAPPA_9 * X['eG'] + H[1]) / f.ell + 2 * X['upsilon'] * X['eO'] ** 2 + T[2] + H[3]]) * RAISE
        return (out * RAISE, f.gamma_D)

    def global_coefficients(self, c, t, mu):

        B = Z = Fraction(0)
        for cell, x in self.bounds['cells'].items():
            f = self.free_numbers(cell)

            def eps(k):
                return Fraction(x.get(k, 0.0))

            box = self.cells[cell]['box']
            r2 = Fraction(1) if box[0] == 0 else Fraction(box[1])
            B += Fraction(f.upsilon_b) * eps('eb')
            Z += ((eps('eX') / Fraction(f.gamma_o) if eps('eX') else 0)
                  + (2 * r2 * eps('pX') / Fraction(f.gamma_T) if eps('pX') else 0)
                  + (eps('xD') / Fraction(f.gamma_D) if eps('xD') else 0))
        return (Fraction(c) * Fraction(mu) ** 2 / (4 * PI_BELOW) + B + Z / 4,
                1 / (4 * PI_BELOW * Fraction(t)) + Z, B, Z)
