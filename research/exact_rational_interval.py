"""Exact rational intervals with fail-closed comparison semantics."""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt


def _dyadic_to_fraction(mantissa, exponent):
    mantissa, exponent = int(mantissa), int(exponent)
    if exponent >= 0:
        return Fraction(mantissa << exponent, 1)
    return Fraction(mantissa, 1 << (-exponent))


def _sqrt_dyadic_bounds(x: Fraction, bits: int):
    if x < 0:
        raise ValueError("square root requires a nonnegative rational")
    if type(bits) is not int or bits < 1:
        raise ValueError("bits must be a positive integer")
    scale = 1 << bits
    scaled_floor = (x.numerator << (2 * bits)) // x.denominator
    k = isqrt(scaled_floor)
    lower = Fraction(k, scale)
    if k * k * x.denominator == x.numerator * scale * scale:
        return lower, lower
    return lower, Fraction(k + 1, scale)


@dataclass(frozen=True, eq=False)
class RationalInterval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        lo = self._fraction(self.lo)
        hi = self._fraction(self.hi)
        if lo > hi:
            raise ValueError("interval lower endpoint exceeds upper endpoint")
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)

    @staticmethod
    def _fraction(value):
        if isinstance(value, bool) or isinstance(value, float):
            raise TypeError("float/bool endpoints are forbidden; use exact integers or Fractions")
        if isinstance(value, (int, Fraction, str)):
            return Fraction(value)
        raise TypeError(f"unsupported endpoint type: {type(value).__name__}")

    @classmethod
    def point(cls, value):
        x = cls._fraction(value)
        return cls(x, x)

    @staticmethod
    def _coerce(value):
        if isinstance(value, RationalInterval):
            return value
        return RationalInterval.point(value)

    def __eq__(self, other):
        raise TypeError("interval equality is ambiguous; use same_enclosure or exact_point_equal")

    __hash__ = None

    def __bool__(self):
        raise TypeError("interval has no truth value; use explicit sign/order predicates")

    def __repr__(self):
        return f"RationalInterval({self.lo!r}, {self.hi!r})"

    def same_enclosure(self, other):
        other = self._coerce(other)
        return self.lo == other.lo and self.hi == other.hi

    def exact_point_equal(self, other):
        other = self._coerce(other)
        return self.lo == self.hi == other.lo == other.hi

    def definitely_lt(self, other):
        other = self._coerce(other)
        return self.hi < other.lo

    def definitely_le(self, other):
        other = self._coerce(other)
        return self.hi <= other.lo

    def definitely_gt(self, other):
        other = self._coerce(other)
        return self.lo > other.hi

    def definitely_ge(self, other):
        other = self._coerce(other)
        return self.lo >= other.hi

    @property
    def contains_zero(self):
        return self.lo <= 0 <= self.hi

    @property
    def is_positive(self):
        return self.lo > 0

    @property
    def is_nonnegative(self):
        return self.lo >= 0

    @property
    def is_negative(self):
        return self.hi < 0

    @property
    def is_nonpositive(self):
        return self.hi <= 0

    @property
    def is_singleton(self):
        return self.lo == self.hi

    @property
    def width(self):
        return self.hi - self.lo

    @property
    def midpoint(self):
        return (self.lo + self.hi) / 2

    def relation(self, other):
        other = self._coerce(other)
        if self.same_enclosure(other):
            return "same_enclosure"
        if self.hi < other.lo:
            return "strictly_before"
        if self.hi == other.lo:
            return "touching_before"
        if other.hi < self.lo:
            return "strictly_after"
        if other.hi == self.lo:
            return "touching_after"
        return "overlap"

    def __add__(self, other):
        other = self._coerce(other)
        return RationalInterval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return RationalInterval(-self.hi, -self.lo)

    def __sub__(self, other):
        other = self._coerce(other)
        return RationalInterval(self.lo - other.hi, self.hi - other.lo)

    def __rsub__(self, other):
        return self._coerce(other).__sub__(self)

    def __mul__(self, other):
        other = self._coerce(other)
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return RationalInterval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self):
        if self.contains_zero:
            raise ZeroDivisionError("cannot invert an interval containing zero")
        return RationalInterval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other):
        return self * self._coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return self._coerce(other) * self.reciprocal()

    def __pow__(self, exponent):
        if isinstance(exponent, bool) or not isinstance(exponent, int):
            raise TypeError("only integer interval powers are supported")
        if exponent == 0:
            if self.contains_zero:
                raise ValueError("zero exponent on an interval containing zero is ambiguous")
            return RationalInterval.point(1)
        if exponent < 0:
            return self.reciprocal() ** (-exponent)
        if exponent % 2 == 1:
            return RationalInterval(self.lo**exponent, self.hi**exponent)
        upper = max(self.lo**exponent, self.hi**exponent)
        lower = Fraction(0) if self.contains_zero else min(self.lo**exponent, self.hi**exponent)
        return RationalInterval(lower, upper)

    def sqrt(self, bits=128):
        if self.lo < 0:
            raise ValueError("square root interval crosses negative values")
        lo, _ = _sqrt_dyadic_bounds(self.lo, bits)
        _, hi = _sqrt_dyadic_bounds(self.hi, bits)
        return RationalInterval(lo, hi)



def arb_ball_to_interval(ball):
    """Convert a finite python-flint Arb ball to exact rational endpoint bounds.

    Arb.lower()/upper() return exact floating-point Arb values. man_exp()
    exposes each endpoint as an exact integer mantissa times a power of two.
    No decimal or binary64 conversion is performed.
    """
    try:
        lower = ball.lower()
        upper = ball.upper()
        if not lower.is_exact() or not upper.is_exact():
            raise ValueError("Arb endpoint operation did not return exact bounds")
        lo_m, lo_e = lower.man_exp()
        hi_m, hi_e = upper.man_exp()
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("input is not a finite Arb ball with exact bounds") from exc
    return RationalInterval(
        _dyadic_to_fraction(lo_m, lo_e),
        _dyadic_to_fraction(hi_m, hi_e),
    )



def _arb_ordered_endpoint_bounds(lower_endpoint_ball, upper_endpoint_ball):
    """Return endpoint enclosures only when every represented interval is ordered."""
    lower = arb_ball_to_interval(lower_endpoint_ball)
    upper = arb_ball_to_interval(upper_endpoint_ball)
    # Every possible lower endpoint must be <= every possible upper endpoint.
    # Overlapping endpoint balls cannot certify this ordering and fail closed.
    if lower.hi > upper.lo:
        raise ValueError(
            "cannot certify lower endpoint <= upper endpoint for all Arb values"
        )
    return lower, upper


def arb_endpoint_interval_to_rational(lower_endpoint_ball, upper_endpoint_ball):
    """Return the exact rational hull of all intervals represented by two Arb balls.

    If L=[l-,l+] encloses the lower endpoint and U=[u-,u+] encloses the
    upper endpoint, require l+ <= u-. The returned [l-,u+] then contains
    every point in every admissible interval [l,u].
    """
    lower, upper = _arb_ordered_endpoint_bounds(
        lower_endpoint_ball, upper_endpoint_ball
    )
    return RationalInterval(lower.lo, upper.hi)


def arb_interval_certifiably_nonzero(lower_endpoint_ball, upper_endpoint_ball):
    """Prove that every value in every represented interval is strictly nonzero."""
    interval = arb_endpoint_interval_to_rational(
        lower_endpoint_ball, upper_endpoint_ball
    )
    return interval.is_positive or interval.is_negative


def arb_intervals_have_equal_exact_endpoints(
    a_lower_endpoint_ball,
    a_upper_endpoint_ball,
    b_lower_endpoint_ball,
    b_upper_endpoint_ball,
):
    """Compare two interval endpoint pairs only when all four Arb balls are exact.

    Identical or overlapping non-point enclosures do not prove equality of the
    represented real endpoints. Such cases return False rather than treating
    equality of enclosures as equality of the enclosed values.
    """
    a_lower, a_upper = _arb_ordered_endpoint_bounds(
        a_lower_endpoint_ball, a_upper_endpoint_ball
    )
    b_lower, b_upper = _arb_ordered_endpoint_bounds(
        b_lower_endpoint_ball, b_upper_endpoint_ball
    )
    if not all(
        endpoint.is_singleton
        for endpoint in (a_lower, a_upper, b_lower, b_upper)
    ):
        return False
    return a_lower.lo == b_lower.lo and a_upper.lo == b_upper.lo


def arb_interval_product_hull(a_lo_ball, a_hi_ball, b_lo_ball, b_hi_ball):
    """Rigorous exact-rational hull for products of two ordered Arb-endpoint intervals."""
    a = arb_endpoint_interval_to_rational(a_lo_ball, a_hi_ball)
    b = arb_endpoint_interval_to_rational(b_lo_ball, b_hi_ball)
    return a * b



def interval_matrix_determinant(matrix):
    """Return a rigorous rational interval enclosing an interval matrix determinant.

    Uses subset dynamic programming for the Leibniz expansion, O(n*2^n).
    This is intended for small certificate matrices; dependency overestimation
    can make the result inconclusive, but never makes a zero-containing result
    a proof of singularity.
    """
    rows = [tuple(RationalInterval._coerce(value) for value in row) for row in matrix]
    n = len(rows)
    if any(len(row) != n for row in rows):
        raise ValueError("matrix must be square")
    if n == 0:
        return RationalInterval.point(1)

    partial = {0: RationalInterval.point(1)}
    for _row_index in range(n):
        next_partial = {}
        for mask, subtotal in partial.items():
            for column in range(n):
                bit = 1 << column
                if mask & bit:
                    continue
                # Appending this column creates one inversion for each prior
                # column larger than it.
                inversions = sum(1 for prior in range(column + 1, n) if mask & (1 << prior))
                term = subtotal * rows[_row_index][column]
                if inversions % 2:
                    term = -term
                new_mask = mask | bit
                if new_mask in next_partial:
                    next_partial[new_mask] = next_partial[new_mask] + term
                else:
                    next_partial[new_mask] = term
        partial = next_partial
    return partial[(1 << n) - 1]


def interval_matrix_certifiably_invertible(matrix):
    """True only when the exact determinant enclosure excludes zero."""
    determinant = interval_matrix_determinant(matrix)
    return determinant.hi < 0 or determinant.lo > 0

def _floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def _ceil_fraction(value: Fraction) -> int:
    return -((-value.numerator) // value.denominator)


def _nearest_even_integer(value: Fraction) -> int:
    sign = -1 if value < 0 else 1
    quotient, remainder = divmod(abs(value.numerator), value.denominator)
    twice_remainder = 2 * remainder
    if twice_remainder > value.denominator or (
        twice_remainder == value.denominator and quotient % 2
    ):
        quotient += 1
    return sign * quotient


def _power_of_two(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent, 1)
    return Fraction(1, 1 << (-exponent))


def _floor_log2_positive(value: Fraction) -> int:
    if value <= 0:
        raise ValueError("log2 requires a positive rational")
    numerator, denominator = value.numerator, value.denominator
    exponent = numerator.bit_length() - denominator.bit_length()
    if exponent >= 0:
        if numerator < (denominator << exponent):
            exponent -= 1
    elif (numerator << (-exponent)) < denominator:
        exponent -= 1
    return exponent


def is_dyadic(value) -> bool:
    value = RationalInterval._fraction(value)
    denominator = value.denominator
    return denominator > 0 and (denominator & (denominator - 1)) == 0


def dyadic_significand_bits(value) -> int:
    value = RationalInterval._fraction(value)
    if value == 0:
        return 0
    if not is_dyadic(value):
        raise ValueError("value is not dyadic")
    numerator = abs(value.numerator)
    while numerator % 2 == 0:
        numerator //= 2
    return numerator.bit_length()


@dataclass(frozen=True)
class DyadicContext:
    """Unbounded-exponent, p-significant-bit outward dyadic rounding."""

    precision: int

    def __post_init__(self):
        if type(self.precision) is not int or self.precision < 2:
            raise ValueError("precision must be an integer of at least two bits")

    def quantum(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value == 0:
            return _power_of_two(1 - self.precision)
        exponent = _floor_log2_positive(abs(value))
        return _power_of_two(exponent - self.precision + 1)

    def round_down(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value == 0:
            return Fraction(0)
        quantum = self.quantum(value)
        return Fraction(_floor_fraction(value / quantum)) * quantum

    def round_up(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value == 0:
            return Fraction(0)
        quantum = self.quantum(value)
        return Fraction(_ceil_fraction(value / quantum)) * quantum

    def round_nearest(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value == 0:
            return Fraction(0)
        quantum = self.quantum(value)
        return Fraction(_nearest_even_integer(value / quantum)) * quantum

    def _sqrt_quantum(self, value: Fraction) -> Fraction:
        root_exponent = _floor_log2_positive(value) // 2
        return _power_of_two(root_exponent - self.precision + 1)

    def sqrt_down(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value < 0:
            raise ValueError("sqrt requires a nonnegative rational")
        if value == 0:
            return Fraction(0)
        quantum = self._sqrt_quantum(value)
        scaled_floor = _floor_fraction(value / (quantum * quantum))
        return Fraction(isqrt(scaled_floor)) * quantum

    def sqrt_up(self, value) -> Fraction:
        value = RationalInterval._fraction(value)
        if value < 0:
            raise ValueError("sqrt requires a nonnegative rational")
        lower = self.sqrt_down(value)
        if lower * lower == value:
            return lower
        return lower + self._sqrt_quantum(value)

    def enclose(self, lower, upper) -> RationalInterval:
        lower = RationalInterval._fraction(lower)
        upper = RationalInterval._fraction(upper)
        if lower > upper:
            raise ValueError("reversed exact interval")
        return RationalInterval(self.round_down(lower), self.round_up(upper))


@dataclass(frozen=True)
class RationalBall:
    """Midpoint-radius enclosure with exact rational data."""

    midpoint: Fraction
    radius: Fraction

    def __post_init__(self):
        midpoint = RationalInterval._fraction(self.midpoint)
        radius = RationalInterval._fraction(self.radius)
        if radius < 0:
            raise ValueError("ball radius must be nonnegative")
        object.__setattr__(self, "midpoint", midpoint)
        object.__setattr__(self, "radius", radius)

    @classmethod
    def from_interval(cls, interval: RationalInterval, context: DyadicContext):
        if not isinstance(interval, RationalInterval):
            raise TypeError("interval must be a RationalInterval")
        if not isinstance(context, DyadicContext):
            raise TypeError("context must be a DyadicContext")
        midpoint = context.round_nearest(interval.midpoint)
        exact_radius = max(midpoint - interval.lo, interval.hi - midpoint)
        radius = context.round_up(exact_radius)
        return cls(midpoint, radius)

    @classmethod
    def point(cls, value, context: DyadicContext):
        return cls.from_interval(RationalInterval.point(value), context)

    def as_interval(self) -> RationalInterval:
        return RationalInterval(self.midpoint - self.radius, self.midpoint + self.radius)

    def contains_interval(self, interval: RationalInterval) -> bool:
        if not isinstance(interval, RationalInterval):
            raise TypeError("interval must be a RationalInterval")
        return self.midpoint - self.radius <= interval.lo and interval.hi <= self.midpoint + self.radius

    def add(self, other, context: DyadicContext):
        if not isinstance(other, RationalBall):
            raise TypeError("other must be a RationalBall")
        return RationalBall.from_interval(self.as_interval() + other.as_interval(), context)

    def multiply(self, other, context: DyadicContext):
        if not isinstance(other, RationalBall):
            raise TypeError("other must be a RationalBall")
        return RationalBall.from_interval(self.as_interval() * other.as_interval(), context)
