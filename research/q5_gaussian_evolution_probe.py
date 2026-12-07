#!/usr/bin/env python3
"""Bounded exploratory periodic NS probe; never a whole-space certificate.

Original rotational-form Galerkin implementation, NumPy/SciPy FFT kernels.
No code is copied from spectralDNS. All FFT calls explicitly use one worker.
Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 and a one-CPU affinity.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.fft import fftfreq, irfftn, rfftfreq, rfftn


@dataclass(frozen=True)
class Config:
    n: int = 48
    length: float = 12.0
    viscosity: float = 1.0
    strain: float = 512.0
    swirl: float = 128.0
    beta: float = 1.0
    end_time: float = 1 / 120
    cfl: float = 0.18
    max_steps: int = 1000
    wall_seconds: float = 120.0
    sample_every: int = 2

    def validate(self):
        if type(self.n) is not int or not 12 <= self.n <= 128 or self.n % 2:
            raise ValueError("even grid size must be between 12 and 128")
        for name in ("length", "viscosity", "strain", "swirl", "beta", "end_time", "cfl", "wall_seconds"):
            value = getattr(self, name)
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be finite and positive")
        if self.cfl > 0.3 or self.end_time > 0.02 or self.wall_seconds > 600:
            raise ValueError("bounded probe limits exceeded")
        if not 1 <= self.max_steps <= 10000 or not 1 <= self.sample_every <= 100:
            raise ValueError("invalid step/sample budget")


class PeriodicProbe:
    """A torus surrogate, with strict componentwise 2/3 dealiasing."""

    def __init__(self, config: Config):
        config.validate()
        self.config = config
        n, length = config.n, config.length
        self.dx = length / n
        coordinate = (np.arange(n) - n // 2) * self.dx
        self.x, self.y, self.z = np.meshgrid(coordinate, coordinate, coordinate, indexing="ij", sparse=True)
        self.r2 = self.x**2 + self.y**2
        k = 2 * np.pi * fftfreq(n, self.dx)
        kz = 2 * np.pi * rfftfreq(n, self.dx)
        self.k = np.array(np.broadcast_arrays(k[:, None, None], k[None, :, None], kz[None, None, :]))
        self.k2 = np.sum(self.k**2, axis=0)
        inverse = np.zeros_like(self.k2)
        np.divide(1, self.k2, out=inverse, where=self.k2 > 0)
        self.inverse_k2 = inverse
        # Strict inequality also removes boundary modes when n is divisible by 3.
        self.mask = np.all(np.abs(self.k) < (2 * np.pi / length) * n / 3, axis=0)
        self.high_mask = np.any(np.abs(self.k) >= (2 * np.pi / length) * n / 4, axis=0)
        self.parseval_weights = np.ones(n // 2 + 1)
        self.parseval_weights[1:-1] = 2

    def fft(self, physical):
        return rfftn(physical, axes=(-3, -2, -1), workers=1)

    def physical(self, spectral):
        return irfftn(spectral, s=(self.config.n,) * 3, axes=(-3, -2, -1), workers=1)

    def project(self, spectral):
        return (spectral - self.k * (np.sum(self.k * spectral, axis=0) * self.inverse_k2)) * self.mask

    def initial(self):
        c = self.config
        gaussian = np.exp(-c.beta * (self.r2 + self.z**2))
        a = -0.5 * c.strain * (1 - 2 * c.beta * self.z**2) * gaussian
        eta = c.swirl * gaussian
        uz = c.strain * self.z * (1 - c.beta * self.r2) * gaussian
        velocity = np.array(np.broadcast_arrays(self.x * a - self.y * eta, self.y * a + self.x * eta, uz))
        return self.project(self.fft(velocity))

    def rhs(self, spectral):
        velocity = self.physical(spectral)
        curl = 1j * np.cross(self.k, spectral, axisa=0, axisb=0, axisc=0)
        vorticity = self.physical(curl)
        nonlinear = np.cross(velocity, vorticity, axisa=0, axisb=0, axisc=0)
        return self.project(self.fft(nonlinear)) - self.config.viscosity * self.k2 * spectral

    def rk4(self, spectral, step):
        k1 = self.rhs(spectral)
        k2 = self.rhs(spectral + 0.5 * step * k1)
        k3 = self.rhs(spectral + 0.5 * step * k2)
        k4 = self.rhs(spectral + step * k3)
        return self.project(spectral + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4))

    def moment(self, velocity, velocity_t):
        def components(v):
            a = np.zeros_like(v[0])
            eta = np.zeros_like(v[0])
            np.divide(self.x * v[0] + self.y * v[1], self.r2, out=a, where=self.r2 > 0)
            np.divide(self.x * v[1] - self.y * v[0], self.r2, out=eta, where=self.r2 > 0)
            return a, eta
        a, eta = components(velocity)
        a_t, eta_t = components(velocity_t)
        weight = self.r2 * eta**4
        denominator = float(np.sum(weight))
        if not math.isfinite(denominator) or denominator <= 0:
            raise FloatingPointError("quartic diagnostic denominator is not positive finite")
        numerator = float(np.sum(a * weight))
        denominator_t = float(np.sum(4 * self.r2 * eta**3 * eta_t))
        numerator_t = float(np.sum(self.r2 * (a_t * eta**4 + 4 * a * eta**3 * eta_t)))
        m = -numerator / denominator
        m_prime = -numerator_t / denominator + numerator * denominator_t / denominator**2
        return {"m": m, "m_prime": m_prime, "riccati_excess": m_prime - m * m,
                "quartic_denominator_3d": denominator * self.dx**3}

    def diagnostic(self, spectral, when, step_number):
        velocity = self.physical(spectral)
        derivative = self.rhs(spectral)
        out = self.moment(velocity, self.physical(derivative))
        energy_density = np.sum(np.abs(spectral)**2, axis=0) * self.parseval_weights
        total = float(np.sum(energy_density))
        divergence = self.physical(1j * np.sum(self.k * spectral, axis=0))
        out.update(time=when, step=step_number,
                   energy=float(0.5 * np.sum(velocity**2) * self.dx**3),
                   energy_rate=float(np.sum(velocity * self.physical(derivative)) * self.dx**3),
                   max_velocity=float(np.max(np.sqrt(np.sum(velocity**2, axis=0)))),
                   divergence_rms=float(np.sqrt(np.mean(divergence**2))),
                   high_mode_energy_fraction=float(np.sum(energy_density[self.high_mask]) / total))
        if not all(math.isfinite(v) for v in out.values()):
            raise FloatingPointError("nonfinite diagnostic")
        return out


def whole_space_launch(config):
    c, b, nu, beta = config.strain, config.swirl, config.viscosity, config.beta
    m = c / 2 * (4 / 5) ** 3.5
    factor = (2 / 3) ** 2.5
    excess = (1063 * c*c / 1008 - b*b / 5) * factor - 7 * m*m - 14 * nu * beta * m
    return {"m": m, "m_prime": excess + m*m, "riccati_excess": excess,
            "scope": "floating evaluation of independently derived exact whole-space initial formulas"}


def run(config):
    started = time.monotonic()
    probe = PeriodicProbe(config)
    spectral = probe.initial()
    samples = [probe.diagnostic(spectral, 0.0, 0)]
    when, steps, reason = 0.0, 0, "target_time"
    while when < config.end_time:
        if time.monotonic() - started >= config.wall_seconds:
            reason = "wall_budget"
            break
        if steps >= config.max_steps:
            reason = "step_budget"
            break
        velocity = probe.physical(spectral)
        max_speed_l1 = float(np.max(np.sum(np.abs(velocity), axis=0)))
        advective = config.cfl * probe.dx / max(max_speed_l1, 1e-100)
        diffusive = 0.4 / (config.viscosity * float(np.max(probe.k2[probe.mask])))
        step = min(advective, diffusive, config.end_time - when)
        spectral = probe.rk4(spectral, step)
        when += step
        steps += 1
        if steps % config.sample_every == 0 or when >= config.end_time:
            samples.append(probe.diagnostic(spectral, when, steps))
    if samples[-1]["step"] != steps:
        samples.append(probe.diagnostic(spectral, when, steps))
    return {"schema": "q5.periodic_launch_probe.v1", "evidence": "R0 exploratory periodic surrogate",
            "whole_space_pde_validated": False, "blowup_proved": False,
            "persistence_certified": False, "configuration": asdict(config),
            "stop_reason": reason, "elapsed_seconds": time.monotonic() - started,
            "cpu_affinity": sorted(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "fft_workers": 1, "python": platform.python_version(), "numpy": np.__version__,
            "scipy": scipy.__version__, "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "whole_space_initial_reference": whole_space_launch(config), "samples": samples,
            "sampled_min_excess": min(s["riccati_excess"] for s in samples),
            "sampled_max_high_mode_fraction": max(s["high_mode_energy_fraction"] for s in samples),
            "limitations": ["periodic cube differs from R3 and breaks continuous axial symmetry",
                            "finite Galerkin truncation, floating arithmetic and time discretization",
                            "samples do not bound between-sample trajectories or PDE error",
                            "pressure is periodic Leray projection, not whole-space canonical pressure",
                            "no worker lease, deployment, or Zig speedup is represented"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=48)
    parser.add_argument("--length", type=float, default=12)
    parser.add_argument("--cfl", type=float, default=0.18)
    parser.add_argument("--end-time", type=float, default=1/120)
    parser.add_argument("--wall-seconds", type=float, default=120)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(Config(n=args.n, length=args.length, cfl=args.cfl, end_time=args.end_time,
                        wall_seconds=args.wall_seconds))
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({k: result[k] for k in ("stop_reason", "elapsed_seconds", "sampled_min_excess", "sampled_max_high_mode_fraction")}))
    print(json.dumps({"initial": result["samples"][0], "final": result["samples"][-1]}))


if __name__ == "__main__":
    main()
