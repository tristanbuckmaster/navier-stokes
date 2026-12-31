











from fractions import Fraction

from ..arith.checks import require
from ..holds.covers import (
    DISC_FLOOR,
    DISC_INFLATION,
    GRID_TABLE,
    ellipse_boundary,
    ellipse_fill,
    ellipse_full,
    segment,
)

UNIT_ROUNDOFF = Fraction(1, 2**53)
INFLATION = Fraction(DISC_INFLATION)
TEN_TO_13 = Fraction(10**13)


def arctan_inverse(k, terms):

    total = Fraction(0)
    for n in range(terms):
        total += Fraction((-1) ** n, (2 * n + 1) * k ** (2 * n + 1))
    return total



PI = 16 * arctan_inverse(5, 60) - 4 * arctan_inverse(239, 20)


def cos_sin(t, terms=60):

    cosine = Fraction(0)
    sine = Fraction(0)
    power_over_factorial = Fraction(1)
    for j in range(terms):
        if j > 0:
            power_over_factorial = power_over_factorial * t / j
        cosine += power_over_factorial * (1, 0, -1, 0)[j % 4]
        sine += power_over_factorial * (0, 1, 0, -1)[j % 4]
    return cosine, sine


def semi_axes(rho):

    rho = Fraction(rho)
    return (rho + 1 / rho) / 2, (rho - 1 / rho) / 2


def radius_lower_bound(table_radius, center_x, center_y):





    u = UNIT_ROUNDOFF
    grown = (Fraction(float(table_radius)) * (1 - 2 * u)
             + INFLATION * max(abs(center_x), abs(center_y)) * (1 - 10 * u))
    return grown * (1 + INFLATION) * (1 - 4 * u)


class CornerMargin:


    def __init__(self):
        self.value = None

    def inside(self, point, center, radius):

        distance_squared = (point[0] - center[0]) ** 2 + (point[1] - center[1]) ** 2
        radius_squared = radius * radius
        relative = float(1 - distance_squared / radius_squared)
        if self.value is None or relative < self.value:
            self.value = relative
        return distance_squared <= radius_squared


def midpoint_cuts(points, first, last):

    inner = [(points[i] + points[i + 1]) / 2 for i in range(len(points) - 1)]
    return [first] + inner + [last]


def check_filling(margin, rho, nx, ny):





    centers, radii = ellipse_fill(rho, nx, ny)
    a, b = semi_axes(rho)
    abscissae = sorted({Fraction(float(c.real)) for c in centers})
    ordinates = sorted({Fraction(float(c.imag)) for c in centers})
    kept = {(Fraction(float(c.real)), Fraction(float(c.imag))) for c in centers}
    require(len(abscissae) == nx and len(ordinates) == ny and ordinates[0] > 0
            and len(kept) == len(centers),
            'each row and column of the grid keeps a disc')
    x_cuts = midpoint_cuts(abscissae, -a, a)
    y_cuts = midpoint_cuts(ordinates, Fraction(0), b)
    require(x_cuts == sorted(x_cuts) and y_cuts == sorted(y_cuts), 'ordered grid')
    for i, center_x in enumerate(abscissae):
        left, right = x_cuts[i], x_cuts[i + 1]
        for j, center_y in enumerate(ordinates):
            low, high = y_cuts[j], y_cuts[j + 1]
            if (center_x, center_y) not in kept:

                nearest = 0 if left <= 0 <= right else min(abs(left), abs(right))
                require((nearest / a) ** 2 + (low / b) ** 2 > 1,
                        'a dropped rectangle lies outside the ellipse')
                continue
            radius = radius_lower_bound(radii[0], center_x, center_y)
            center = (center_x, center_y)
            corners_inside = [margin.inside(corner, center, radius)
                              for corner in ((left, low), (left, high),
                                             (right, low), (right, high))]
            require(all(corners_inside), 'a kept rectangle lies in its disc')


def check_segment(margin, n):

    centers, radii = segment(n)
    for k in range(n):
        center = (Fraction(float(centers[k].real)), Fraction(0))
        radius = radius_lower_bound(radii[k], center[0], center[1])
        left_end = Fraction(2 * k, n) - 1
        right_end = Fraction(2 * k + 2, n) - 1
        left_inside = margin.inside((left_end, Fraction(0)), center, radius)
        right_inside = margin.inside((right_end, Fraction(0)), center, radius)
        require(centers[k].imag == 0 and left_inside and right_inside,
                'the discs cover [-1, 1]')


def check_boundary(rho, n):





    centers, radii = ellipse_boundary(rho, n)
    a, b = semi_axes(rho)
    half_step = PI / (2 * n)
    require(len(centers) == n and half_step < Fraction(1, 10)
            and half_step ** 2 / 25 > Fraction(3) / TEN_TO_13,
            'n arcs, each short enough')
    for k in range(n):
        cosine, sine = cos_sin((2 * k + 1) * half_step)
        offset = ((Fraction(float(centers[k].real)) - a * cosine) ** 2
                  + (Fraction(float(centers[k].imag)) - b * sine) ** 2)
        require(offset <= (a / TEN_TO_13) ** 2
                and Fraction(float(radii[k])) >= a * half_step * (1 - 1 / TEN_TO_13),
                'the discs cover the boundary arc')


def check_full(rho, n):

    whole, whole_radii = ellipse_full(rho, n)
    upper, upper_radii = ellipse_boundary(rho, n)
    k = len(upper)
    require(len(whole) == 2 * k
            and all(whole[i] == upper[i] and whole[k + i] == upper[i].conjugate()
                    and whole_radii[i] == upper_radii[i] == whole_radii[k + i]
                    for i in range(k)),
            'the whole boundary = the upper arc and its mirror image')


def check_disc_tables():







    require(DISC_FLOOR >= 0 and DISC_INFLATION == 4e-15,
            'the discs are grown as the radius bound below assumes')
    margin = CornerMargin()
    for kind, rho, sizes in GRID_TABLE:
        if kind in ('fill', 'fill_mirrored'):
            check_filling(margin, rho, *sizes)
        elif kind == 'boundary':
            check_boundary(rho, *sizes)
        elif kind == 'segment':
            check_segment(margin, *sizes)
        elif kind == 'full':
            check_boundary(rho, *sizes)
            check_full(rho, *sizes)
        else:
            require(False, 'a disc table of a known kind')
    return margin.value


def nonzero_modulus_range(numbers):

    moduli = [abs(v) for v in numbers if v != 0]
    return min(moduli), max(moduli)


def check_geometry(L0, rc, beta_c, t_mesh, x_mesh, boxes):








    t = [Fraction(float(v)) for v in t_mesh]
    x = [Fraction(float(v)) for v in x_mesh]
    inner_t = [v for v in t if 0 < v < 1]
    inner_x = [v for v in x if 0 < v < 1]
    require(t[0] == 0 and x[0] == 0 and t[-1] == 1 and x[-1] == 1
            and len(inner_t) + 2 == len(t) and len(inner_x) + 2 == len(x),
            'meshes of [0, 1]')
    widths = ([t[i + 1] - t[i] for i in range(len(t) - 1)]
              + [x[i + 1] - x[i] for i in range(len(x) - 1)])
    require(min(widths) > 0, 'increasing meshes')
    length = Fraction(float(L0))
    constants = [length, Fraction(float(rc)), Fraction(float(beta_c))] + widths
    for v in inner_t:
        constants += [v, 1 - v, length * v / (1 - v)]
    for v in inner_x:
        constants += [v, 1 - v]
    sides = []
    for box in boxes:
        r1, r2, z1, z2 = (Fraction(float(v)) for v in box)
        require(0 <= r1 < r2 and 0 <= z1 < z2, 'a box in z >= 0')
        sides += [r1, r2, z1, z2, r2 - r1, z2 - z1]
    ranges = [nonzero_modulus_range(constants), nonzero_modulus_range(sides)]
    lower, upper = Fraction(1, 10**12), Fraction(10**12)
    require(all(lower <= v <= upper for pair in ranges for v in pair),
            'geometry numbers in [1e-12, 1e12]')
    return ranges
