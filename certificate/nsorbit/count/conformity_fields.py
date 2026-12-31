

import random
from flint import arb, fmpq, fmpq_poly

X = fmpq_poly([0, 1])


def _random_monomials(rng, q, r_from, z_parity, z_step):

    n_z = q // 2 + 3 if z_step == 2 else q + 4
    poly = {}
    for a in range(q + 4):
        for b in range(n_z):
            size = rng.randint(1, 99)
            sign = rng.choice((1, -1))
            poly[a + r_from, z_step * b + z_parity] = fmpq(size * sign, 7 ** a * 5 ** b)
    return poly


def _d_r(p):
    return {(i - 1, j): c * i for (i, j), c in p.items() if i}


def _d_z(p):
    return {(i, j - 1): c * j for (i, j), c in p.items() if j}


def _over_r(p, sign):
    return {(i - 1, j): sign * c for (i, j), c in p.items()}


def _restrict(p, value, fixed_axis):

    coeffs = [fmpq(0)] * 20
    free = 1 - fixed_axis
    for exps, c in p.items():
        coeffs[exps[free]] += c * value ** exps[fixed_axis]
    return fmpq_poly(coeffs)


class TraceFields:



    def __init__(self, q, unit):
        self.q, self.u = q, unit
        rng = random.Random(5)
        psi = _random_monomials(rng, q, 2, 1, 2)
        axisym = (_over_r(_d_z(psi), -1), _random_monomials(rng, q, 1, 1, 2), _over_r(_d_r(psi), 1),
                  _random_monomials(rng, q, 0, 0, 1), psi)
        generic = tuple(_random_monomials(rng, q, 0, 0, 1) for _ in range(4)) + ({},)
        self.fields = {}
        for t, (v_r, v_th, v_z, p, stream) in ((0, axisym), (1, generic)):
            self.fields[t] = {
                'R': (v_r, v_th, v_z, _d_r(v_th), _d_r(v_z), p),
                'Z': (v_r, v_th, v_z, _d_z(v_r), _d_z(v_th), p),
                'V': (v_r, v_th, v_z, stream),
            }
        self._legendre, self._data = {}, {}

    def legendre(self, l, a, b):

        key = (l, a, b)
        if key not in self._legendre:
            u = self.u
            self._legendre[key] = fmpq_poly.legendre_p(l)((2 * X - (a + b) * u) / ((b - a) * u))
        return self._legendre[key]

    def data(self, key, t):

        if (key, t) not in self._data:
            self._data[key, t] = self._corner(key, t) if len(key) == 2 else self._side(key, t)
        return self._data[key, t]

    def _corner(self, key, t):
        u = self.u
        return [arb(_restrict(f, key[0] * u, 0)(key[1] * u)) for f in self.fields[t]['V']]

    def _side(self, key, t):


        q, u = self.q, self.u
        radial = key[0] == 'R'
        lo, hi = key[2] * u, key[3] * u
        n_v = q + 1 if radial else q + 2
        counts = [n_v] * 3 + [q + 1] * 2 + [q]
        out = []
        for i, (f, count) in enumerate(zip(self.fields[t][key[0]], counts)):
            if radial:
                g = _restrict(f, key[1] * u, 0)
            else:
                g = (X if i > 2 else 1) * _restrict(f, key[1] * u, 1)
            for l in range(count):
                prim = (g * self.legendre(l, key[2], key[3])).integral()
                out.append(arb(prim(hi) - prim(lo)) * (arb(2 * l + 1) / arb(hi - lo)).sqrt())
        return out
