#!/usr/bin/env python3
"""Finite-difference regression check for the Navier--Stokes similarity chain rule.

This checks a manufactured smooth profile only. It is not a PDE solver, proof,
or validation of any proposed blow-up profile.
"""
from math import cos, exp, sin


def profile(s, y):
    y1, y2, y3 = y
    return exp(-0.3 * s) * sin(y1) * cos(y2) * exp(-(y3 * y3))


def profile_derivatives(s, y):
    y1, y2, y3 = y
    w = profile(s, y)
    decay = exp(-0.3 * s - y3 * y3)
    grad = (
        decay * cos(y1) * cos(y2),
        -decay * sin(y1) * sin(y2),
        -2.0 * y3 * w,
    )
    ws = -0.3 * w
    return w, ws, grad


def velocity(t, x, terminal_time):
    tau = terminal_time - t
    s = -__import__("math").log(tau)
    y = tuple(xi / tau**0.5 for xi in x)
    return tau**-0.5 * profile(s, y)


def check_case(terminal_time, t, x):
    tau = terminal_time - t
    s = -__import__("math").log(tau)
    y = tuple(xi / tau**0.5 for xi in x)
    w, ws, grad = profile_derivatives(s, y)

    predicted_dt = tau**-1.5 * (
        ws + 0.5 * w + 0.5 * sum(yi * gi for yi, gi in zip(y, grad))
    )
    h = 1e-6 * min(1.0, tau)
    measured_dt = (
        velocity(t + h, x, terminal_time)
        - velocity(t - h, x, terminal_time)
    ) / (2.0 * h)
    dt_scale = max(1.0, abs(predicted_dt), abs(measured_dt))
    assert abs(predicted_dt - measured_dt) / dt_scale < 2e-8

    for j in range(3):
        xp = list(x)
        xm = list(x)
        xp[j] += h
        xm[j] -= h
        measured_dx = (
            velocity(t, tuple(xp), terminal_time)
            - velocity(t, tuple(xm), terminal_time)
        ) / (2.0 * h)
        predicted_dx = tau**-1 * grad[j]
        dx_scale = max(1.0, abs(predicted_dx), abs(measured_dx))
        assert abs(predicted_dx - measured_dx) / dx_scale < 2e-8


def main():
    cases = [
        (2.0, 0.4, (0.2, -0.7, 0.5)),
        (2.0, 1.2, (-0.8, 0.3, 1.1)),
        (2.0, 1.8, (0.4, 0.9, -0.6)),
    ]
    for case in cases:
        check_case(*case)
    print(f"PASS: {len(cases)} manufactured-profile cases")
    print("PASS: time derivative, drift sign, and three spatial derivatives")


if __name__ == "__main__":
    main()
