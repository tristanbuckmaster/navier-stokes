








def advection_pair(w, z, x, q):


    def along(f, g, c):
        return f[0] * g[3 * c + 1] - q * (f[3] * g[3 * c + 2]) + f[6] * g[9 + c]
    wr, wt, wp = w[0], w[3], w[6]
    zr, zt, zp = z[0], z[3], z[6]
    w12, w13, w14 = w[12], w[13], w[14]
    first = along(z, w, 0) - along(w, z, 0) - q * (w13 * zp - w14 * zt)
    second = along(z, w, 1) - along(w, z, 1) + zt * wr - wt * zr - (w14 * zr - w12 * zp)
    third = along(z, w, 2) - along(w, z, 2) + zp * wr - wp * zr - (w12 * zt - w13 * zr)
    return [first, second, third]


def square_norm(w, q):

    return w[0] * w[0] + q * (w[3] * w[3] + w[6] * w[6])


def _square(v):
    return v * v


def _gradient_rows(w, x, q):
    rad, rad_D, rad_x, pol, pol_D, pol_x, azi, azi_D, azi_x, _, pol_p, azi_p = w[:12]
    return rad, rad_D, rad_x, pol, pol_D, pol_x, azi, azi_D, azi_x, pol_p, azi_p, w[15]


def gradient_square(w, x, q):

    rad, rad_D, rad_x, pol, pol_D, pol_x, azi, azi_D, azi_x, pol_p, azi_p, w15 = _gradient_rows(w, x, q)
    inner = _square(pol_D) + _square(azi_D) + _square(rad_x + pol) + _square(w15 - azi)
    return (_square(rad_D) + q * inner + _square(x * pol + rad - q * pol_x) + _square(x * azi - q * azi_x)
            + _square(pol_p - x * azi) + _square(azi_p + rad + x * pol))


def gradient_transpose(w, z, x, q):

    rad, rad_D, rad_x, pol, pol_D, pol_x, azi, azi_D, azi_x, pol_p, azi_p, w15 = _gradient_rows(w, x, q)
    z0, z1, z2 = z[0], z[1], z[2]
    return [rad_D * z0 + q * (pol_D * z1 + azi_D * z2),
            (x * pol + rad - q * pol_x) * z1 + (x * azi - q * azi_x) * z2 - (rad_x + pol) * z0,
            (w15 - azi) * z0 + (pol_p - x * azi) * z1 + (azi_p + rad + x * pol) * z2]
