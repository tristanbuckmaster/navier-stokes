








import math

from nsorbit.data import require

UP = 1 + 1e-12
DOWN = 1 / UP


def raise_(v):

    return v + 1e-12 * abs(v) + 1e-300


def top(a, b):

    require(not (math.isnan(a) or math.isnan(b)), 'both operands of a maximum are numbers')
    return max(a, b)


def low(a, b):

    require(not (math.isnan(a) or math.isnan(b)), 'both operands of a minimum are numbers')
    return min(a, b)


def lower_difference(a, b):

    return a - b - 1e-11 * (abs(a) + abs(b))


def _radial_factors(box):

    r1, r2 = box[0], box[1]
    return (1., 1.) if r1 == 0 else (r1, r2)


def _radial_eigenvalue(j, box):

    r1, r2 = box[0], box[1]
    s = int(r1 == 0)
    return j * (j + 1 + s) * 4 / (r2 - r1) ** 2


def _vertical_eigenvalue(j, box):

    z1, z2 = box[2], box[3]
    return j * (j + 1) * 4 / (z2 - z1) ** 2


def tail_budgets(box, k, Q, e, e_omega, a_omega, a_s, a_v, C, ell=None,
                 shares=(.4, .4, .1, .1, 0., 0.), extra=(0., 0.)):










    r_near, r_far = _radial_factors(box)
    r2 = box[1]

    mu = r_near * low(_radial_eigenvalue(Q + 1, box), _vertical_eigenvalue(Q + 1, box))
    Lambda = (mu + max(abs(k) - 2, 0) ** 2 / r2) * DOWN
    Lambda_omega = (mu + max(abs(k) - 1, 0) ** 2 / r2) * DOWN
    Lambda_v = low(_radial_eigenvalue(Q, box), _vertical_eigenvalue(Q, box)) * DOWN
    ell = ell or Lambda_v ** -.5
    kappa = C['kappa']
    lambda_bound = C['lambda']
    g_total = C['g0'] + C['g_prime']
    allowance = r_far * (abs(a_s) + abs(a_v) + abs(a_omega) + abs(lambda_bound)) * 1e-13
    A_v = raise_(max(r * (.5 * kappa * g_total / ell - a_v) for r in (r_near, r_far))) + allowance
    A_omega = raise_(max(r * (lambda_bound - a_omega) for r in (r_near, r_far))) + allowance
    A_s = raise_(max(-r * (a_s - .5 * kappa * g_total * ell) for r in (r_near, r_far))) + allowance
    alpha_s = raise_(A_s + 2 * top(0., A_omega - e_omega * Lambda_omega) + extra[0])
    alpha_v = raise_(A_v + extra[1])
    room = (e * Lambda - alpha_s - max(alpha_v, 0) / Lambda_v) * (1 - 1e-9)
    require(sum(shares) <= 1 + 1e-15, 'the shares of the room sum to at most 1')
    if not room > 0:
        return None
    positive_part = max(-alpha_v, 0) / 2 * DOWN
    g_prime = C['g_prime']
    budgets = {
        'A_omega': A_omega,
        'A_s': A_s,
        'A_v': A_v,
        'alpha_s': alpha_s,
        'alpha_v': alpha_v,
        'a_own_s': raise_(r_far * (2 * C['lambda_prime'] + .5 * kappa * g_prime * ell)),
        'a_own_v': raise_(.5 * r_far * kappa * g_prime / ell),
        'beta_s': shares[0] * room,
        'lambda_s': shares[1] * room,
        'beta_v': shares[2] * room * Lambda_v + positive_part,
        'lambda_v': shares[3] * room * Lambda_v + positive_part,
        'gamma_s': shares[4] * room,
        'gamma_v': shares[5] * room * Lambda_v,
        'Lambda': Lambda,
        'Lambda_v': Lambda_v,
        'ell': ell,
        'room': room,
    }
    budgets['a_v_K'] = raise_(max(alpha_v + budgets['beta_v'] + budgets['lambda_v']
                                  + budgets['gamma_v'], 0.))
    require(e * Lambda >= (alpha_s + budgets['beta_s'] + budgets['lambda_s'] + budgets['gamma_s']
                           + budgets['a_v_K'] / Lambda_v) + 1e-11 * room,
            '(M2): e Lambda >= alpha^s + beta^s + lambda^s + gamma^s + a^v / Lambda^v')
    return budgets


def band_weights(box, k, e, e_omega, a_omega, a_s, a_v, C, ell, add=(0., 0., 0.)):








    r2 = box[1]
    k = abs(k)
    kappa = C['kappa'] * UP
    lambda_bound, g0, g_prime = C['lambda'], C['g0'], C['g_prime']
    a_omega = lower_difference(a_omega, add[0])
    a_s = lower_difference(a_s, add[1])
    a_v = lower_difference(a_v, add[2])
    if k >= 2:

        gain = e * (k - 2) ** 2 / r2 ** 2 / UP + a_s
        vorticity = -lower_difference(a_omega + e_omega * (k - 1) ** 2 / r2 ** 2 / UP, lambda_bound)
        velocity = -lower_difference(a_v, .5 * kappa * g_prime / ell)
        cost = (.5 * kappa * g_prime * ell + 2 * top(0., vorticity)
                + kappa * g0 * r2 / (k - 1)
                + top(0., velocity) * r2 ** 2 / (k - 1) ** 2 * UP)
        Lambda_s = lower_difference(gain, cost)
        return (Lambda_s, None) if Lambda_s > 0 else None
    g_total = g0 + g_prime
    Lambda_s = lower_difference(
        a_s, .5 * kappa * g_total * ell + 2 * top(0., -lower_difference(a_omega, lambda_bound)))
    Lambda_v = lower_difference(a_v, .5 * kappa * g_total / ell)
    return (Lambda_s, Lambda_v) if low(Lambda_s, Lambda_v) > 0 else None
