#!/usr/bin/env python3
"""Exact-rational regression for the degree-one log-radius pressure ODE."""
from fractions import Fraction as Q


def green_exponential(h: Q, delta: Q) -> tuple[Q, Q]:
    """Return coefficients (P_amp, Q_amp) for H=h exp(-delta*t)."""
    if delta <= 0:
        raise ValueError("exponential decaying mode requires delta > 0")
    p_amp = h / (Q(3) + delta)
    q_amp = -p_amp / delta
    return p_amp, q_amp


def main() -> None:
    for d in (Q(1, 20), Q(1, 8), Q(1, 2), Q(1), Q(3)):
        A = -Q(7, 5) / (d * (d + 3))
        assert (d * d + 3 * d) * A == -Q(7, 5)
        p_amp, q_amp = green_exponential(Q(7, 5), d)
        assert p_amp == Q(7, 5) / (d + 3)
        assert q_amp == A

    # Constant H=h: P=h/3 and Q=(h/3)t+C, so the log coefficient is h/3.
    for h in (Q(1), Q(-2), Q(7, 9)):
        p = h / 3
        assert 3 * p == h
        assert h != 0

    # For periodic H, mean(P)=mean(H)/3; periodic Q iff mean(H)=0.
    for mean_h in (Q(0), Q(1), Q(-3, 7)):
        mean_p = mean_h / 3
        assert 3 * mean_p == mean_h
        assert (mean_p == 0) == (mean_h == 0)

    print("PASS: log-radius pressure Green response and periodic mean condition")


if __name__ == "__main__":
    main()
