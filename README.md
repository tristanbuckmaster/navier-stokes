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

- `research/INTERFACE_JUMP_AUDIT.md` derives the distributional Hessian surface term for continuous piecewise-C2 multipliers and gives an explicit compactly supported divergence-free witness; `research/verify_interface_jump_witness.py` checks the witness reduction using exact rational arithmetic.
- `research/FORMAL_JOIN_REQUIREMENTS.md` records the join predicates found in the Lean cell-layer input schema and lists the remaining paper/certificate/verifier reconciliation steps.
- `research/SELF_SIMILAR_BLOWUP_SCALING_AUDIT.md` derives the gradient blow-up exponent and general critical-norm scaling, while recording the additional profile nonvanishing and existence obligations.
- `research/SIMILARITY_PROFILE_EQUATION_AUDIT.md` derives the rescaled unforced PDE and checks the chain-rule signs.
- `research/INDEPENDENT_VERIFIER_AUDIT.md` statically audits the separate certificate verifier and documents what it does not currently prove.

These notes are diagnostics, not claims that the announced theorem is false or independently verified. The verifier audit records coverage limitations and interval-arithmetic concerns; it does not evaluate the unavailable proof certificate.
- `research/CRITICAL_MIXED_NORM_SCALING_AUDIT.md` derives the mixed space-time norm scaling of discretely self-similar profiles, identifies the critical Serrin line and distinguishes the `L^3` endpoint. `research/check_critical_mixed_norm_scaling.py` provides exact-rational regression checks for the exponents and integrability thresholds.
- `research/PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md` derives a necessary period-averaged enstrophy balance for smooth, decaying, periodic self-similar profiles, including the exact positive `1/4 ||grad W||_2^2` drift contribution in three dimensions. `research/check_periodic_profile_enstrophy_balance.py` checks the dimension-dependent drift coefficient with exact rational arithmetic. This is a conditional identity and candidate-profile diagnostic, not a blow-up theorem.
- `research/VORTICITY_PROFILE_ENSTROPHY_BALANCE.md` derives the equivalent vorticity-stretching balance and `research/check_vorticity_profile_balance.py` checks its exact similarity-drift coefficient. `research/STRAIN_ENERGY_LOWER_BOUND_FROM_PERIODIC_PROFILE.md` derives a conditional lower bound assuming a uniform-in-s strain L2 bound; it does not infer an RMS bound from two time-L2 moments.
- `research/WEIGHTED_STRAIN_THRESHOLD.md` derives the complementary necessary condition `avg(||grad W||_infty ||grad W||_2^2) >= nu avg(||Delta W||_2^2) + 1/4 avg(||grad W||_2^2)` for smooth decaying periodic profiles. Its exact-rational matrix regression is `research/check_weighted_strain_threshold.py`; this is a distinct L-infinity strain diagnostic, not a stronger replacement for the conditional L2 strain bound above.
- `research/PROFILE_RENORMALIZED_ENERGY_IDENTITY.md` shows that the order-R truncated kinetic energy and the similarity-dilation flux cancel for a uniform r^-1 profile tail; under an O(r^-1-delta) remainder with delta>1 it derives a cutoff-independent renormalized energy identity. `research/check_profile_dilation_energy_cancellation.py` verifies the cutoff coefficients with exact rational arithmetic. This is a conditional necessary identity, not a profile-existence theorem.
