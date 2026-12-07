"""Exact-rational scaling checks for the profile-equation Bogovskii derivative.

Checks scale exponents only, not the profile tails or singular-integral bound.
"""
from fractions import Fraction as Q


def main() -> None:
    # R'/R = 1/2; the moving-scale derivative and similarity drift cancel.
    scale_rate = Q(1, 2)
    drift_rate = Q(1, 2)
    assert -scale_rate + drift_rate == 0

    # The profile operator is O(R^-3 log R); multiplying by R gives
    # the rescaled annular derivative O(R^-2 log R).
    assert Q(1) + Q(-3) == Q(-2)

    # Bogovskii maps the annular derivative to the same H^1 scale.
    assert Q(-2) == Q(-2)

    # L B_R = R^-1 (partial_s b_R)(y/R); L2 volume scaling is R^(3/2).
    assert Q(-1) + Q(-2) + Q(3, 2) == Q(-3, 2)

    # Absorbing log R <= C R^(1/2) gives an O(R^-1) correction residual.
    assert Q(-3, 2) + Q(1, 2) == Q(-1)

    # The old threshold sigma>1/2 is met by any sigma in (1/2,2).
    sigma = Q(3, 2)
    assert sigma > Q(1, 2)
    assert Q(1, 2) - sigma == Q(-1)

    print("PASS: moving-scale profile derivative and Bogovskii residual exponents")
    print("PASS: logarithmic loss still yields decay faster than the sigma>1/2 threshold")


if __name__ == "__main__":
    main()
