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
- `research/PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md` derives a sharp trace-free 3x3 matrix bound for the cubic stretching integrand and a conditional peak-gradient threshold. Combining the exact matrix factor with the Talenti scalar Sobolev constant and Kato's inequality gives the explicit necessary bound `max_s ||grad W(s)||_2 >= 2 sqrt(3) pi nu^(3/4)`. `research/AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md` records the minimization and constant reduction; companion scripts check the matrix algebra, exact minimizer, and high-precision constant simplification. These are necessary conditions, not a blow-up construction.
- `research/PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md` derives a necessary period-averaged enstrophy balance for smooth, decaying, periodic self-similar profiles, including the exact positive `1/4 ||grad W||_2^2` drift contribution in three dimensions. `research/check_periodic_profile_enstrophy_balance.py` checks the dimension-dependent drift coefficient with exact rational arithmetic. This is a conditional identity and candidate-profile diagnostic, not a blow-up theorem.
- `research/PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md` extends the cutoff proof to the polynomial decay bounds in the formal profile hypothesis, tracking every annular boundary term and the pressure normalization. `research/check_periodic_profile_enstrophy_cutoff.py` checks the exact drift coefficient and cutoff powers with rational arithmetic.
- `research/PERIODIC_PROFILE_RMS_HOLDER_AUDIT.md` corrects an invalid attempt to control a third-order time moment using only second moments. It gives an explicit concentration counterexample and states additional hypotheses under which a replacement estimate is valid. `research/check_periodic_profile_rms_holder_audit.py` verifies the counterexample exactly.
- `research/PERIODIC_PROFILE_PEAK_STRAIN_EIGENVALUE_OBSTRUCTION.md` derives the necessary strict lower bound `ess sup lambda_max(S) > 1/4` from the period-averaged vorticity identity, with the sharper `1/4 + nu A/B` bound. The exact-rational companion checks the algebra, not a numerical profile.
- research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md extends the profile enstrophy and maximum-amplitude arguments from strict periodicity to relative periodicity under a fixed proper rotation. The exact Fourier regression in research/check_relative_periodic_profile_invariance.py checks the stretching sign, Betchov identity, curl/gradient norm identities and SO(3) covariance using rational coefficients. This is a conditional symmetry/identity result, not a profile-existence or blow-up theorem.


## New DSS-profile constraint: Betchov strain-form peak threshold

The periodic-profile enstrophy identity can be sharpened using the integrated
Betchov identity and the sharp three-dimensional Sobolev inequality. Under
the stated smoothness and polynomial-tail hypotheses, every nonzero periodic
profile must satisfy

\[
\max_s\|\nabla W(s)\|_{L^2(\mathbb R^3)}
\ge 3\sqrt6\,\pi\,\nu^{3/4}.
\]

This is a necessary condition on a candidate profile, not a blowup
construction. The derivation and tail assumptions are recorded in
\`research/PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md\`. A deterministic
manufactured-field and constant regression is available as

\`python3 -B research/check_betchov_strain_peak_threshold.py\`.
