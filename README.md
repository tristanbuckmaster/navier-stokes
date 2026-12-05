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
- `research/interface_join_audit.py` and `research/test_interface_join_audit.py` provide exact-rational trace checks with mirrored-plane parity and fail-closed schema validation; they do not verify the unavailable numerical certificate.
- `research/SELF_SIMILAR_BLOWUP_SCALING_AUDIT.md` derives the gradient blow-up exponent and general critical-norm scaling, while recording the additional profile nonvanishing and existence obligations.
- `research/SIMILARITY_PROFILE_EQUATION_AUDIT.md` derives the rescaled unforced PDE and checks the chain-rule signs.
- `research/INDEPENDENT_VERIFIER_AUDIT.md` statically audits the separate certificate verifier and documents what it does not currently prove.

These notes are diagnostics, not claims that the announced theorem is false or independently verified. The verifier audit records coverage limitations and interval-arithmetic concerns; it does not evaluate the unavailable proof certificate.
- `research/CRITICAL_MIXED_NORM_SCALING_AUDIT.md` derives the mixed space-time norm scaling of discretely self-similar profiles, identifies the critical Serrin line and distinguishes the `L^3` endpoint. `research/check_critical_mixed_norm_scaling.py` provides exact-rational regression checks for the exponents and integrability thresholds.
- `research/PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md` derives a necessary period-averaged enstrophy balance for smooth, decaying, periodic self-similar profiles, including the exact positive `1/4 ||grad W||_2^2` drift contribution in three dimensions. `research/check_periodic_profile_enstrophy_balance.py` checks the dimension-dependent drift coefficient with exact rational arithmetic. This is a conditional identity and candidate-profile diagnostic, not a blow-up theorem.
- `research/VORTICITY_PROFILE_ENSTROPHY_BALANCE.md` derives the equivalent vorticity-stretching balance and `research/check_vorticity_profile_balance.py` checks its exact similarity-drift coefficient. `research/STRAIN_ENERGY_LOWER_BOUND_FROM_PERIODIC_PROFILE.md` derives a conditional lower bound assuming a uniform-in-s strain L2 bound; it does not infer an RMS bound from two time-L2 moments.
- `research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md` proves that the vorticity enstrophy balance and scalar norm closure remain valid when the profile recurs after a similarity-time period up to a fixed proper rotation. `research/check_relative_periodic_profile_invariance.py` checks the spatial identities and SO(3) covariance using exact Fourier coefficients; it is a regression, not a profile or blow-up proof.
- `research/PROFILE_TAIL_ERROR_BUDGET.md` gives explicit finite-radius exterior error bounds for profile enstrophy, dissipation, vorticity and cubic-gradient observables under uniform derivative-tail hypotheses; `research/check_profile_tail_error_budget.py` checks the radial exponents and coefficients exactly. It is a truncation-error tool, not a profile or blow-up theorem.
- `research/WEIGHTED_STRAIN_THRESHOLD.md` derives the complementary necessary condition `avg(||grad W||_infty ||grad W||_2^2) >= nu avg(||Delta W||_2^2) + 1/4 avg(||grad W||_2^2)` for smooth decaying periodic profiles. Its exact-rational matrix regression is `research/check_weighted_strain_threshold.py`; this is a distinct L-infinity strain diagnostic, not a stronger replacement for the conditional L2 strain bound above.
- `research/RESIDUAL_AWARE_PROFILE_ENSTROPHY_IDENTITY.md` extends the periodic profile enstrophy identity to approximate profiles with an explicit PDE residual and a space-time residual error budget. `research/check_residual_profile_identity.py` checks the residual sign, zero-residual limit, and exact drift coefficient. This is a conditional identity, not a blow-up theorem.
- `research/FINITE_WINDOW_PROFILE_ENSTROPHY_ERROR_BUDGET.md` removes the exact-periodicity assumption from the approximate-profile enstrophy estimate and retains the endpoint enstrophy defect alongside the PDE residual. `research/check_finite_window_enstrophy_budget.py` checks endpoint signs and the periodic limit with exact rational arithmetic. This is a finite-window necessary condition, not a blow-up theorem.
- `research/RESIDUAL_AWARE_DSS_VORTICITY_ENSTROPHY.md` gives the independent curl/vorticity formulation of the residual-aware enstrophy identity, including borderline-tail cutoff fluxes and a quantitative curl-residual margin. `research/check_residual_aware_dss_vorticity_enstrophy.py` checks the exact drift coefficient, cutoff powers, and residual margin. This remains a conditional candidate-profile diagnostic.
- `research/ENSTROPHY_WEIGHTED_TIME_STRAIN_BOUNDS.md` derives time-weighted strain-superlevel constraints with the vorticity/principal-strain alignment defect. `research/weighted_time_profile_diagnostic.py` evaluates the resulting necessary inequality on exact-rational time-sampled CSV data; it is a diagnostic only and does not certify quadrature, tails, or the global strain cap.
- `research/STRAIN_SUPERLEVEL_SECOND_MOMENT.md` adds a conditional Cauchy–Schwarz tail-mass bound from an independently supplied enstrophy-weighted second-moment upper bound. `research/check_strain_superlevel_second_moment.py` checks the exact-rational improvement regime and cases where the first-moment support bound remains stronger. This is an abstract inference lemma; deriving a useful PDE-controlled second-moment upper bound remains open.
- `research/WEIGHTED_STRAIN_SECOND_MOMENT_TEMPORAL_OBSTRUCTION.md` reduces the weighted strain-square numerator by Sobolev and Gagliardo–Nirenberg to a cubic temporal dissipation moment, then proves that the period enstrophy balance's quadratic temporal control alone cannot bound that moment. `research/check_weighted_strain_temporal_obstruction.py` verifies the temporal spike scaling and interpolation exponents exactly. This is a conditional estimate and integrability obstruction, not a PDE counterexample or blow-up theorem.
- `research/ENSTROPHY_WEIGHTED_STRAIN_SECOND_MOMENT_GN.md` derives a complementary conditional upper bound using the 3D Gagliardo–Nirenberg inequality and L4 boundedness of Riesz transforms; it makes the required uniform enstrophy and similarity-time `L^(3/2)` derivative control explicit. `research/check_enstrophy_weighted_strain_second_moment_gn.py` checks the interpolation, Hölder and scaling exponents exactly. It does not provide the missing time-uniform PDE estimates or prove blow-up.

- `research/COMPACTLY_SUPPORTED_COMPLEMENT_FOR_FINITE_CODIMENSIONAL_STABILITY.md` proves that any closed finite-codimensional subspace of a Banach space with dense compactly supported divergence-free test fields admits a compactly supported divergence-free complement. This removes the need for the original unstable modes themselves to be compactly supported, subject to the exact stability-space and manifold hypotheses. `research/check_compact_divfree_complement.py` checks the finite-dimensional quotient-correction algebra.
- `research/TRACEFREE_STRAIN_SPECTRAL_FACTOR.md` sharpens the conditional enstrophy-weighted strain second-moment estimate by using that the incompressible strain is symmetric and trace-free: `lambda_max(S)^2 <= (2/3)|S|_F^2`. The exact-rational regression `research/check_tracefree_strain_spectral_factor.py` checks 81 trace-free eigenvalue triples and sharp equality. This improves the prior conditional prefactor by one third but does not supply the missing PDE time-integrability bounds or prove blow-up.
- `research/PRESSURE_RECONSTRUCTION_AND_HARMONIC_MODE_AUDIT.md` derives the whole-space pressure reconstruction from a decaying curl-free profile residual, proves the Leray/curl identity `||P F||_2 = ||curl F||_{dot H^-1}`, and identifies the periodic harmonic mean mode missed by vorticity-only checks. `research/check_pressure_hodge_identity.py` checks the Fourier-mode identity and zero-mode obstruction.

- `research/PRESSURE_FLUX_WEAK_LORENTZ.md` replaces the pointwise pressure-decay hypothesis in the DSS cutoff-energy estimate with a canonical Riesz-pressure bound in weak Lorentz spaces. It also identifies the pressure gauge from the profile pressure-gradient decay recorded in the Lean profile hypothesis. `research/pressure_flux_scaling.py` and `research/test_pressure_flux_scaling.py` check the exact rational annular exponents and the decay threshold across dimensions 2–8. The estimate is conditional on the stated profile velocity and pressure-gradient bounds; it is not a profile or blow-up theorem.
- `research/SOBOLEV_STRAIN_MOMENT_CLOSURE.md` combines the cap-free optimized strain-excess second-moment lower bound with the trace-free strain decomposition and 3D Sobolev interpolation, yielding `nu^2 A^2/B <= 4 X_* Y_*^3/(9 sqrt(3) pi^2)`; the exact-rational checker validates the algebraic ingredients. This is a necessary profile constraint, not a profile construction or blow-up theorem.


## 2026-12-05 continuation — 08:30 UTC

- research/STRAIN_SUPERLEVEL_JOINT_MOMENT_BOUND.md and its exact-rational checker document the sharp joint support/second-moment superlevel estimate (PR #62).
- research/STRAIN_SECOND_MOMENT_SOBOLEV_CONTROL.md and its checker give a conditional Sobolev upper bound for the enstrophy-weighted strain second moment (PR #72).
- research/TRACEFREE_STRAIN_SOBOLEV_SHARPENING.md and its checker apply the sharp trace-free spectral factor \(2/3\) to that Sobolev estimate (PR #76).
- See research/SESSION_HANDOFF_20261205_0830.md for derivations, validation, fleet admission status, and the next certificate/PDE obligations.

These are conditional necessary estimates and algebraic refinements, not a Navier–Stokes blow-up proof.

- `research/BETCHOV_TALENTI_EXPLICIT_PEAK_ENSTROPHY_FLOOR.md` combines the integrated Betchov identity, the sharp trace-free strain cubic bound, and Talenti's scalar Sobolev constant to obtain the stronger conditional peak floor `max_s ||grad W||_2 >= 3 sqrt(6) pi nu^(3/4)`; `research/check_betchov_talenti_explicit_peak_floor.py` checks the exact coefficient algebra. This is a necessary profile constraint, not a blow-up theorem.
- `research/VORTICITY_SOBOLEV_MOMENT_HIERARCHY.md` derives cap-free mixed-moment lower bounds from the period-averaged vorticity identity, Jensen, and sharp 3D Sobolev interpolation for `1 <= q <= 4`; `research/check_vorticity_sobolev_moment_hierarchy.py` checks cutoff powers, exponents, algebraic Sobolev constants, Jensen examples, and the temporal-spike obstruction using exact rational arithmetic. These are necessary profile constraints, not a profile construction or blow-up theorem.


- research/STRAIN_TIME_SUPREMUM_PRODUCT_OBSTRUCTION.md derives the necessary condition \(\sqrt{A_*B_*}\ge 9\sqrt3\pi^2\nu/4\) by optimizing the Jensen/Sobolev/trace-free-strain combination (PR #98); its exact-rational companion checks the optimizing ratio and constants.
- research/SESSION_HANDOFF_20261205_0840.md records the 08:40 UTC continuation, merged result, regression suite, and unresolved certificate/fleet blockers.
- `research/QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md` sharpens the critical-tail radial energy identity to the pointwise-in-radius estimate `S(R)=L+O(R^-2)` for the period-integrated spherical velocity trace, with explicit constants from the profile decay bounds. `research/check_spherical_trace_tail_rate.py` checks the finite-part-to-trace algebra with exact rational arithmetic. This is a conditional necessary profile diagnostic.

- `research/FINITE_CODIMENSIONAL_CUTOFF_STABLE_SLICE.md` shows, conditionally on a finite-dimensional transversality or stable-manifold graph hypothesis with compactly supported divergence-free complement, how to correct the finite-energy DSS cutoff onto the stable slice while retaining compact support, finite energy, the (O(R^{-1/2})) (dot H^1) error, and an explicit (O(\varepsilon^{-2})) energy cost.- research/RESONANT_R3_SPHERICAL_OPERATOR_AUDIT.md derives the Cartesian-component spherical Laplacian, pressure-gradient coefficient, and degree-specific divergence constraints for the r^-3 profile correction; check_resonant_r3_spherical_operator.py checks the homogeneity coefficients exactly.
- research/RESONANT_R3_PRESSURE_PERIODIC_CLOSURE_AUDIT.md identifies the l=1 kernel in the leading pressure Poisson operator and derives the unique periodic r^-3 correction for time-dependent forcing. It records the additional pressure-normalization obligation needed before asserting a time-independent pressure coefficient; check_resonant_r3_pressure_periodic_closure.py checks the angular kernel and periodic ODE response. These are conditional asymptotic audits, not a profile existence or blow-up theorem.

- research/APPENDIX_B_CERTIFICATE_AND_JOIN_AUDIT_20261205.md records the open Appendix B.1 interface-join objection, missing certificate/manifest, and proof-to-formalization gaps, with a concrete verification checklist. It treats upstream issues #3, #8 and #9 as unresolved audit leads, not as a disproof.


- research/APPENDIX_B_INTERFACE_SURFACE_TERM.md gives an explicit C5 bump and exact positive order-epsilon coefficient for the Appendix B.1 plane-jump term; its checker verifies the surface contribution only, not the complete (B.20) inequality.
- `research/DERIVATIVE_MIXED_NORM_SCALING_AUDIT.md` extends self-similar mixed-norm scaling to arbitrary spatial derivative order; `research/check_derivative_mixed_norm_scaling.py` checks the exponents and terminal-time integrability thresholds with exact rational arithmetic, including rejection of non-Banach spatial exponents below one. This is a scaling audit, not a regularity theorem.
- `research/STRAIN_STRETCHING_SHARP_BOUND.md` derives a strain-form sharpening using the Betchov identity, the sharp trace-free symmetric-matrix cubic inequality, and exact strain norm relations; `research/check_strain_stretching_bound.py` checks the matrix bound and a manufactured periodic Betchov regression. The resulting conditional amplitude threshold improves the generic estimate by a factor of (3\sqrt3). The companion EXPLICIT_SHARP_SOBOLEV_STRAIN_THRESHOLD.md uses the sharp scalar Sobolev constant to give the explicit necessary bound max_s ||grad W(s)||_2 >= 3 sqrt(6) pi nu^(3/4); this universal bound is not claimed optimal for compatible strain fields. The exact exponent arithmetic is checked by research/check_explicit_sharp_sobolev_threshold.py.
- `research/AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md` simplifies the conditional periodic-profile enstrophy lower bound to the exact factor `(4 nu / 3)^(3/4) / C_GN^3`; `research/check_amplitude_threshold_simplification.py` verifies the minimizer and simplification with exact rational arithmetic. This remains conditional on the profile hypotheses and a rigorously specified Gagliardo–Nirenberg constant.
- `research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md` extends the scalar enstrophy, dissipation, stretching, and amplitude identities to profiles that recur after any fixed orthogonal isometry in O(3), including reflections. It records the determinant sign in the curl (axial-vector) transformation and matches the full isometry hypothesis in the Lean profile interface. `research/check_relative_periodic_profile_invariance.py` checks O(3) covariance and the integrated identities using exact Fourier arithmetic, including an orientation-reversing reflection. The extension remains conditional on smoothness and spatial-decay hypotheses; it does not establish profile existence or blow-up.
- `research/RELATIVE_PERIODIC_TAIL_EXPONENT_RIGIDITY.md` derives a conditional tail-exponent rigidity result for relative-periodic unforced profiles: a nonzero algebraic leading tail must be `r^-1`, no nonzero correction can occur at an exponent between `1` and `3`, and the `r^-3` coefficient is forced by the leading profile residual. `research/check_relative_periodic_tail_exponent_rigidity.py` checks the exponent ordering and drift/Floquet coefficients with exact rational arithmetic. The asymptotic hypotheses remain separate proof obligations.

- research/MOANA_PINNED_X24_ROLE_POLICY.md defines the pinned non-interchangeable X24 roles, Kūkülü/MauiMake admission gates, private-route and artifact policy, and the user-space Moana Kernel module boundary; moana_x24_role_policy.json, validate_moana_x24_role_policy.py, and test_moana_x24_role_policy.py provide a versioned fail-closed read-only preflight.

- research/SESSION_WORKLOG_20261205.md records the mathematical proof-audit improvements, Moana role-policy work, validation results, fleet/admission blockers, and next handoff milestones for the December 5 session.
