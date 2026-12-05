# Finite-time blow-up for the Navier–Stokes equations

This repository holds the paper *Finite-time blow-up for the Navier–Stokes equations* by L. Alpöge and
T. Buckmaster and the Lean 4 formalization that accompanies it.

## Contents

- `paper/finite-time-blow-up-navier-stokes.pdf`: the paper (79 pages, version of 20 November 2026).
- `lean/`: the Lean package (Lean v4.33.1 with Mathlib, at the revision pinned in `lean/lakefile.toml`).
  - `lean/README.md` explains how the formal statements relate to Theorem 1.1, Theorem 7.1, Corollary 7.2
    and Appendix B of the paper, and where the formal proofs differ from the proofs of the paper.
  - `lean/NOTICE` says in words what each statement file contains and what is proved.

## The Lean package

The statement files at the top of `lean/` give the definitions and state the theorems with `sorry` in
place of their proofs; `Solution.lean` proves them from the library `lean/Breakdown/`. Each
`comparator*.json` pairs a statement file with `Solution.lean`, names the theorems whose statements must agree,
and permits only the axioms `propext`, `Quot.sound` and `Classical.choice`.

To build, from `lean/`:

```bash
lake exe cache get
```

```bash
lake build
```

The library is large (about 2,270 files and 600,000 lines), and a full build needs a great deal of memory and
time.

## What is and is not here

The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the
paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by
a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through
FLINT), which is not part of the formalization and is not in this repository either.

The source of the paper is not in this repository.

## State of the Lean text

The package is the one of the paper's working repository, with one patch of 20 November 2026 applied to the
cell-layer statements and to the library proofs that depend on them: the weight of one bound becomes
$(|m|+\tfrac12)^2$ in place of $m^2+\tfrac14$, one constant of a cell may be zero, and the set of the harmonics
of the model in a cell is restricted to those that do not vanish there. Appendix B of the paper states the
conditions in this patched form. The patched package was not rebuilt when this repository was assembled.

## Independent research notes

The `research/` directory contains supplementary audit notes that do not alter the paper or Lean proofs:

- `research/INTERFACE_JUMP_AUDIT.md` derives the distributional Hessian surface term for continuous piecewise-C2 multipliers and gives an explicit compactly supported divergence-free witness.
- `research/FORMAL_JOIN_REQUIREMENTS.md` records the join predicates found in the Lean cell-layer input schema and lists the remaining paper/certificate/verifier reconciliation steps.

These notes are diagnostics, not claims that the announced theorem is false or independently verified.
- `research/INDEPENDENT_VERIFIER_AUDIT.md` statically audits a separately published Arb/FLINT certificate verifier. It records coverage limitations and interval-arithmetic concerns; it does not evaluate the unavailable proof certificate.
- `research/CRITICAL_MIXED_NORM_SCALING_AUDIT.md` derives the mixed space-time norm scaling of discretely self-similar profiles, identifies the critical Serrin line and distinguishes the `L^3` endpoint. `research/check_critical_mixed_norm_scaling.py` provides exact-rational regression checks for the exponents and integrability thresholds.
- `research/DERIVATIVE_MIXED_NORM_SCALING_AUDIT.md` extends self-similar mixed-norm scaling to arbitrary spatial derivative order; `research/check_derivative_mixed_norm_scaling.py` checks the exponents and terminal-time integrability thresholds with exact rational arithmetic, including rejection of non-Banach spatial exponents below one. This is a scaling audit, not a regularity theorem.
- `research/PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md` derives the explicit conditional peak bound `max_s ||grad W||_2 >= sqrt(2) pi nu^(3/4)` using the sharp Sobolev constant and Kato's inequality; its companion checker verifies the optimization and constant algebra. The pointwise identity is justified under the formal polynomial-tail bounds by the cutoff audit. This is a necessary profile constraint, not a profile construction or blow-up theorem.
- `research/AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md` records the equivalent one-variable minimization in terms of a general Gagliardo–Nirenberg constant; `research/check_amplitude_threshold_simplification.py` checks the algebra exactly.
- `research/PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md` derives a necessary period-averaged gradient-enstrophy balance, including the exact positive `1/4 ||grad W||_2^2` drift contribution in three dimensions; `research/check_periodic_profile_enstrophy_balance.py` checks the dimension-dependent coefficient.
- `research/VORTICITY_PROFILE_ENSTROPHY_BALANCE.md` independently derives the curl-form identity and the required positive mean vortex stretching; `research/check_vorticity_profile_balance.py` checks the drift and equivalence coefficients.

- `research/STRAIN_ENERGY_LOWER_BOUND_FROM_PERIODIC_PROFILE.md` derives a conditional lower bound on the uniform-in-s strain norm; `research/check_strain_energy_lower_bound.py` verifies the optimization algebra exactly.
- `research/PERIODIC_SELF_SIMILAR_ENERGY_BALANCE.md` derives the L2 profile energy identity. For a homogeneous 1/|y| tail, `research/CUTOFF_DRIFT_CANCELLATION.md` shows that the leading truncated energy and dilation terms cancel; a full renormalized identity still requires control of the subleading tail and the remaining terms.
- `research/CUTOFF_DILATION_FLUX_COEFFICIENT_AUDIT.md` computes the leading quintic-cutoff dilation flux as `-643/462` times the angular tail mass; `research/check_cutoff_dilation_flux_coefficient.py` verifies the coefficient exactly.
- `research/CUTOFF_DRIFT_CANCELLATION.md` proves the leading energy/dilation cancellation for a homogeneous power-law tail and identifies the residual renormalized-energy question; `research/check_cutoff_drift_cancellation.py` verifies the dimension and decay coefficients.
- `research/PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md` proves both pointwise and period-averaged enstrophy identities under the polynomial decay bounds in the formal profile hypothesis, including the C1-in-time enstrophy argument, every annular boundary term, and pressure normalization. `research/check_periodic_profile_enstrophy_cutoff.py` checks the drift coefficient, cutoff powers, and uniform derivative-tail rates with rational arithmetic.
- `research/PERIODIC_PROFILE_RMS_HOLDER_AUDIT.md` corrects an invalid attempt to control a third-order time moment using only second moments. It gives an explicit concentration counterexample and states additional hypotheses under which a replacement estimate is valid. `research/check_periodic_profile_rms_holder_audit.py` verifies the counterexample exactly.
- `research/PERIODIC_PROFILE_PEAK_STRAIN_EIGENVALUE_OBSTRUCTION.md` derives the necessary strict lower bound `ess sup lambda_max(S) > 1/4` from the period-averaged vorticity identity, with the sharper `1/4 + nu A/B` bound. The exact-rational companion checks the algebra, not a numerical profile.
- `research/DIMENSION_DECAY_CUTOFF_THRESHOLD.md` generalizes the period-averaged enstrophy cutoff audit to dimension `d` and velocity decay `|∇^j W|=O(r^{-α-j})`; it identifies the strict absolute-convergence threshold `α>(d-2)/2`, including the borderline 3D case `α=1/2`. `research/check_dimension_decay_cutoff_threshold.py` verifies the cutoff exponents and drift/amplitude coefficient with exact rational arithmetic. This is a sufficient cutoff condition, not a necessary condition for every possible formulation or a blow-up theorem.
- `research/VORTICITY_WEIGHTED_STRAIN_TAIL_BOUND.md` derives the vorticity-weighted high-strain tail fraction from the averaged vorticity identity and a global strain cap; `research/check_vorticity_weighted_strain_tail.py` checks the bound exactly. `research/STRAIN_SUPERLEVEL_BOUND_SHARPNESS.md` proves the first-moment bound is sharp from mean/cap data and shows the q-moment route alone cannot improve it.
- `research/SOBOLEV_STRAIN_MOMENT_CLOSURE.md` combines the optimized second-moment lower bound with the trace-free strain decomposition and sharp Sobolev interpolation, yielding `nu^2 A^2/B <= (4/(9 sqrt(3) pi^2)) X_* Y_*^3`; the exact-rational checker validates the algebraic ingredients.
- `research/CUBIC_STRAIN_MOMENT_SOBOLEV_CLOSURE.md` derives the cap-free cubic strain-excess moment lower bound and closes it with L5 Sobolev interpolation, yielding a necessary constraint involving `nu^3 A^3/B^2` and `X_*^(1/2) Y_*^(9/2)`; `research/check_cubic_strain_moment_closure.py` verifies the optimization and interpolation exponents exactly.
- `research/QUARTIC_STRAIN_MOMENT_SOBOLEV_CLOSURE.md` derives a cap-free quartic strain-excess lower bound and closes it at the Sobolev L6 endpoint, yielding `nu^4 A^4/B^3 <= 128 Y_*^6/(243 pi^4)` without an `X_*` factor; `research/check_quartic_strain_moment_closure.py` checks the optimization and coefficient factors.
- `research/LOGARITHMIC_ENDPOINT_DECAY_AUDIT.md` extends the cutoff identity to the critical power-decay endpoint with a logarithmic correction, requiring `beta>1/2`; `research/check_logarithmic_endpoint_decay.py` verifies the radial and cutoff exponents using exact rational arithmetic.

- `research/PRESSURE_GRADIENT_NO_LOG_MOMENT_CANCELLATION.md` sharpens the canonical DSS pressure-gradient estimate from `O(r^-3 log r)` to `O(r^-3)` by exploiting a bounded derivative moment; `research/check_pressure_gradient_no_log_moment_cancellation.py` checks the decay exponents. This is conditional on smooth-profile derivative bounds and canonical pressure normalization, not a blow-up proof.

- research/DSS_LP_UNIQUENESS_AND_GRADIENT_FLOOR.md extends the DSS zero-slice uniqueness argument from L4 to every finite p>3, proves a positive period-uniform profile-gradient floor, and identifies the exact p=3 endpoint obstruction and gives explicit contraction time steps for p=4 and p=6; research/check_dss_lp_uniqueness_gradient_floor.py verifies the exponents with exact rational arithmetic. This is conditional on the smooth profile and decay hypotheses, not a blow-up proof.

- research/DSS_WEIGHTED_STRAIN_ONE_PERIOD_BOUND.md derives explicit uniform enstrophy and palinstrophy bounds from the smooth DSS derivative tails and gives an explicit sharp-Sobolev-constant bound for the weighted-strain second moment over one DSS period; research/check_dss_weighted_strain_one_period_bound.py checks the radial constants exactly and the sharp constant numerically. This is conditional on the smooth-profile predicate and does not claim all-time integrability.

- research/DSS_ENSTROPHY_STRAIN_COMPATIBILITY.md derives the periodic similarity-enstrophy identity and a necessary lower bound on the weighted strain second moment, giving a certificate-audit compatibility inequality against the explicit sharp-Sobolev upper bound; research/check_dss_enstrophy_strain_compatibility.py checks the drift coefficient and exact rational algebra. Conditional on the smooth unforced DSS profile hypotheses.
