





from fractions import Fraction
from itertools import combinations

from nsorbit.arith.checks import require


def certified(cls, f, f0, bound):

    fn, fl = Fraction(f[0]), Fraction(f[1])
    if fn == 0 and fl == 0:
        return Fraction(f0) >= bound
    for an, al, b in cls:
        lam = fn / an if an else fl / al
        if lam >= 0 and lam * an == fn and lam * al == fl and f0 - bound + lam * b >= 0:
            return True
    for (an, al, b), (cn, cl, e) in combinations(cls, 2):
        det = an * cl - al * cn
        if not det:
            continue
        x = (fn * cl - fl * cn) / det
        y = (an * fl - al * fn) / det
        if x >= 0 and y >= 0 and x * an + y * cn == fn and x * al + y * cl == fl \
                and f0 - bound + x * b + y * e >= 0:
            return True
    return False


def inside(cls, target):

    return all(certified(cls, (an, al), 0, b) for an, al, b in target)


def apart(cls, target):

    return any(certified(cls, (-an, -al), 0, 1 - b) for an, al, b in target)


def reflected(cls):

    return [(-an, -al, b) for an, al, b in cls]


def translated(cls, beta):

    return [(an, al, b + an * beta[0] + al * beta[1]) for an, al, b in cls]


def tail_classes(levels, form, harmonics):








    value = lambda beta: form[0] * beta[0] + form[1] * beta[1]
    witness = {}
    for beta in sorted(harmonics):
        witness.setdefault(value(beta), beta)
    keys = sorted(witness)
    doubled = (2 * form[0], 2 * form[1])
    last = levels[-1]
    classes = []
    for v in range(last + 2):
        cls = [(form[0], form[1], v)]
        if v <= last:
            cls.append((-form[0], -form[1], -v))
        per_level = []
        for L in levels:
            level_set = [(form[0], form[1], L + 1)]
            status = (inside(cls, level_set), inside(cls, reflected(level_set)),
                      apart(cls, level_set) and apart(cls, reflected(level_set)))
            require(sum(status) == 1 and not status[1],
                    f"the class phi = {v} lies inside the set phi >= {L + 1} or apart from it and from its reflection")
            member = int(status[0])
            N = 0
            if member:
                N = 2 * v
                require(certified(cls, doubled, 0, N) and N >= 2 * (L + 1),
                        f"2 phi >= 2({L} + 1) is certified on the class phi = {v} inside the set")

            def leaves(c, beta):
                return 0 if (inside(c, level_set) or apart(translated(c, beta), level_set)) else 1

            forward = {k: leaves(cls, witness[k]) + leaves(reflected(cls), witness[k]) for k in keys}
            backward = {k: 0 if (member == 0 or inside(translated(cls, (-witness[k][0], -witness[k][1])), level_set)) else 1
                        for k in keys}
            per_level.append(dict(member=member, N=N, forward=forward, backward=backward))
        classes.append(per_level)
    return classes, value
