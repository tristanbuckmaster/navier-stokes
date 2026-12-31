




import re
from fractions import Fraction

from ..arith.checks import require

_HEX_DOUBLE = re.compile(r"[+-]?(0x[0-9a-fA-F]+(\.[0-9a-fA-F]*)?p[+-]?[0-9]+|inf|nan)")


def double_value(s):

    require(isinstance(s, str) and _HEX_DOUBLE.fullmatch(s) is not None, "a double is written as a hexadecimal string")
    return float.fromhex(s)


def doubles(values):

    return [double_value(s) for s in values]


def rational_text(q):

    q = Fraction(q)
    return "%d/%d" % (q.numerator, q.denominator)


def rational_value(s):

    if isinstance(s, bool):
        raise TypeError("a truth value is not a number")
    if isinstance(s, (int, float)):
        require(s == s and abs(s) != float("inf"), "a number must be finite")
        return Fraction(s)
    require(isinstance(s, str), "a number is an integer, a double or a string")
    t = s.strip()
    if t.lstrip("+-")[:2].lower() == "0x":
        return Fraction(double_value(t))
    return Fraction(t)


def double_nearest(s):

    return float(rational_value(s))
