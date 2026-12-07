# A bounded periodic evolution probe of the positive Gaussian launch

Task: `NS-11-GAUSSIAN-EVOLUTION-PROBE-20261207-0624`.
Date: 2026-12-07 UTC. Evidence: **R0 exploratory computation**.
Initial branch base: `da7d1ed3d02162be60f40d2a3ec99fa5e8667b91`.

## Finding and research decision

The explicit whole-space Gaussian datum in [PR1630](https://github.com/MatthewUtzig/navier-stokes/pull/1630)
has rigorously positive initial excess `f=m'-m²>1281`, and that inequality
persists for some unquantified positive interval on its actual local solution.
This experiment asks whether the same-width candidate is promising for the
much longer sufficient target `f>=1281` through `t=1/120`.

**The finite periodic surrogate loses positive excess early.** At
`t=0.0003`, grid, time-step, and box checks all give approximately `f=-4755`.
That time is only 3.6% of the conditional target. The observation is strong
enough to redirect exploratory shape search; it is not a whole-space PDE
exclusion theorem and does not contradict the qualitative launch theorem.
It also says nothing decisive about a later recovery of excess or a different
blowup mechanism.

## What is evolved

The original implementation in `q5_gaussian_evolution_probe.py` evolves a
finite Fourier Galerkin approximation on a periodic cube of side `L`. It uses
the rotational projected equation

```
du_hat/dt = P FFT(u cross curl(u)) - nu |k|² u_hat,
P(v_hat) = v_hat - k (k dot v_hat)/|k|².
```

At zero frequency `P` is the identity. Strict componentwise `|index|<N/3`
dealiasing removes quadratic aliases, including boundary modes. Classical
RK4 uses an advective CFL cap based on the maximum sum of velocity component
magnitudes, plus a conservative viscous step cap. Projection and the retained
mode mask are reapplied after each complete step. Fourier transforms use
SciPy with `workers=1`; the actual runs additionally pinned the process to
one CPU. There is no MPI, worker dispatch, or network transfer.

The wall guard is cooperative between steps. It is not an operating-system
hard deadline or memory limit. The M1 metadata runtime's 256 MiB/60 second
ceilings do not automatically cover every permitted probe configuration;
peak RSS was not measured in these seven receipts. A future admitted task
needs its own measured configuration and enforced launcher limits.

The sampled initial velocity is the Cartesian polynomial Gaussian

```
g = exp(-(x²+y²+z²))
A = -256 (1-2z²) g
eta = 128 g
u = (x A-y eta, y A+x eta, 512 z (1-x²-y²) g).
```

Its discrete Fourier data are projected and truncated before evolution.
Although boundary values are tiny for these boxes, this **changes the
mathematical problem**. The periodic pressure is not the whole-space Riesz
pressure, and a periodic cube does not preserve continuous axial symmetry.
Neither this initialization nor any later state is an exact whole-space
Navier--Stokes solution or a rigorously enclosed approximation to one.

The diagnostic therefore differentiates its actual discrete functional; it
does not import the axisymmetric whole-space moment identity into the torus.
On the centered Cartesian grid, let

```
r² = x²+y²
A = (x u_x+y u_y)/r²
eta = (x u_y-y u_x)/r²
Z3 = sum(r² eta^4) dx³
N3 = sum(r² A eta^4) dx³
m = -N3/Z3.
```

Axis nodes have zero weight and are set to zero in these two quotients. The
same linear formulas applied to the computed right-hand side give `A_t` and
`eta_t`. The diagnostic retains both numerator and normalization derivatives:

```
Z3' = sum(4r² eta³ eta_t) dx³
N3' = sum(r²[A_t eta^4+4A eta³ eta_t]) dx³
m' = -N3'/Z3 + N3 Z3'/Z3².
```

For an axisymmetric whole-space initial field, the lift contributes the same
factor `pi` to numerator and denominator, so it cancels. After the periodic
evolution breaks that symmetry the formula is only the stated torus
diagnostic. The five-dimensional pressure/variance decomposition is not
asserted there.

## Refinement results

All rows below reach exactly `t=0.0003` within their specified step and wall
budgets. Each JSON file records every sampled diagnostic, parameters, source
SHA256, NumPy/SciPy versions, CPU affinity, and explicit false PDE/certificate
flags. Values in this table are rounded observations, not interval bounds.

| Grid | Box L | CFL | Initial f | f at 0.0003 | m at 0.0003 | High-mode energy fraction at 0.0003 |
|---|---:|---:|---:|---:|---:|---:|
| 64³ | 12 | 0.18 | 1281.252007 | -4755.034629 | 120.9672359 | 2.606e-8 |
| 64³ | 12 | 0.09 | 1281.252007 | -4755.037326 | 120.9672350 | 2.606e-8 |
| 96³ | 12 | 0.18 | 1281.252266 | -4754.827113 | 120.9672551 | 2.202e-12 |
| 96³ | 16 | 0.18 | 1281.552916 | -4754.581750 | 120.9673422 | 3.489e-9 |

The whole-space initial reference is `m=117.2343607787` and
`f=1281.64533181`. Enlarging the box moves the initial pressure-sensitive
excess toward that value. The remaining domain difference is much smaller
than the negative early-time signal, but no rigorous truncation or domain
error bound is supplied. Halving the CFL changes the final excess by about
0.0027; raising the grid changes it by about 0.21. These are observed
differences, not a posteriori PDE error estimates.

The 64³/96³ initial energy agrees numerically with
`E0=32768(pi/2)^(3/2)=64510.4023376790`. The initial energy derivative agrees
with the independently integrated whole-space dissipation

```
E'(0) = -(pi/2)^(3/2)[(63/32)512²+(5/2)128²]
      = -1096676.8397405434.
```

Across all recorded runs the sampled energy rate is negative, energy decreases,
and divergence RMS stays below `1.5e-15`. These are consistency checks, not
evidence of a singularity. The high-mode fraction uses modes with any
component index at least `N/4`, with correct real-FFT Parseval multiplicities.
It is a resolution warning indicator, not an error certificate.

Longer exploratory runs at 32³, 48³ and 64³ also reach `t=1/120`. Their final excesses
are approximately `-9060`, `-9723`, and `-9618`, respectively. Their maximum
high-mode energy fractions are 0.0951, 0.0221 and 0.00362. The 32³ grid even gives
the wrong initial excess sign and is explicitly **underresolved**. The late
time curves have appreciable resolution dependence. The robust decision in
this note rests on the early-time refinement table, not on converged late
dynamics or an inferred singularity.

## Independent controls and resource measurements

Six tests cover mathematical properties with independent expectations:

1. The two-dimensional Taylor--Green field has exact projected RHS `-2nu*u`
   and agrees with its analytic viscous decay after an RK4 step.
2. A nonzero nonlinear triad `u=(sin y,sin z,sin x)` agrees with the separately
   differentiated advective form `-P(u dot grad u)+Delta u`. This checks the
   nonlinear sign, which energy and Taylor--Green alone would not determine.
3. Projection removes divergence and the dealiased inviscid term has zero
   discrete energy production for an independent random field.
4. A centered finite difference of the normalized functional agrees with its
   direct directional derivative, including `Z3'`.
5. Strict two-thirds boundary modes are excluded.
6. Invalid grid, CFL, duration, and wall budgets are rejected.

All six tests pass. The mathematics subagent independently reviewed the
complete solver, derived the triad control, checked raw initial quadrature
against `Z/pi`, and compared strict masks to integer mode predicates for
six grids and three box lengths. The solver source was written originally
for this task; no external solver code was copied.

The seven stored runs took approximately 1.06, 5.74, 18.33, 1.20, 2.27, 7.79 and 5.35
seconds, sequentially and on one CPU. There was no cluster saturation caused
by this work. An additional 64³ early-time profile took 1.130 seconds:
native PocketFFT inverse/forward calls consumed 0.241/0.072 seconds; the
remaining large entries were vectorized NumPy projection, initialization,
cross products and moment reductions. This establishes no Zig or assembly
speedup. No trusted Zig compiler was available locally; no benchmark or
architecture-specific code is claimed. A future fused native diagnostic or
projection kernel should be evaluated against these measured costs only if
large-scale repeated runs become necessary.

## Reproduction and next question

Dependencies: Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 were observed in the
recorded environment; exact version strings in each receipt are authoritative.
Run from the repository root with an explicit one-CPU affinity selected from
the process's allowed set:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s research -p test_q5_gaussian_evolution_probe.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 - <<'PY'
import os, sys, json
from pathlib import Path
os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
sys.path.insert(0, 'research')
from q5_gaussian_evolution_probe import Config, run
result = run(Config(n=64, length=12, end_time=0.0003))
Path('research/reproduced_gaussian_probe.json').write_text(
    json.dumps(result, indent=2, allow_nan=False) + '\n')
PY
```

The launcher pins affinity before importing numerical libraries and the
solver sets FFT workers to one internally. The full and early-run parameters
are in their seven receipts.
Exact source-file SHA256 equality can be checked before rerunning; elapsed
time and low floating digits are environment-dependent.

Next work separates the meridional and swirl Gaussian widths and recomputes
the actual initial canonical pressure before selecting another candidate.
Increasing amplitude alone does not repair this observed shape evolution:
for fixed shape and `b/c`, scaled time is `tau=c*t` and effective viscosity
is `nu*beta/c`. The original sufficient target has `tau=64/15`, whereas the
early negative observation is already at `tau=0.1536`. This scaling remark
is not an exclusion of other amplitudes or a later mechanism.

Primary numerical-method references:

- [SciPy1.17 rfftn documentation](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.fft.rfftn.html)
  specifies transform axes, normalization and the worker cap.
- Mortensen and Langtangen, [High performance Python for direct numerical simulations of turbulent flows](https://arxiv.org/abs/1602.03638),
  describes rotational pseudo-spectral NS methods. It motivates method
  context, not correctness certification of this independent implementation.

Every receipt states `whole_space_pde_validated=false`,
`persistence_certified=false`, and `blowup_proved=false`. Samples neither
certify the entire interval nor prove failure of the whole-space target.
