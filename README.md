# Finite-time blow-up for the Navier–Stokes equations

This repository holds the paper *Finite-time blow-up for the Navier–Stokes equations* by L. Alpöge and
T. Buckmaster and the Lean 4 formalization that accompanies it.

## Contents

- `paper/finite-time-blow-up-navier-stokes.pdf`: the paper (79 pages, version of 20 November 2026).
- `lean/`: the Lean package (Lean v4.33.1 with Mathlib, at the revision pinned in `lean/lakefile.toml`).
  - `lean/README.md` explains how the formal statements relate to Theorem 1.1, Theorem 7.1, Corollary 7.2
    and Appendix B of the paper, and where the formal proofs differ from the proofs of the paper.
  - `lean/NOTICE` says in words what each statement file contains and what is proved.
- `moana/fleet/`: fail-closed four-slot X24 fleet preflight, including same-VPC/region/AZ, bidirectional private-route and zero-egress receipt checks. It never authorizes dispatch.
- `moana/kernel/`: Zig user-space module lifecycle/state-machine scaffold; not an OS kernel or a deployed dynamic loader.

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
- `research/ALPOGE_VERIFIER_REAUDIT_20261205.md` updates that audit for verifier revision `6a7d031`: the Arb endpoint-constructor defect is fixed and tests/coverage labels improved, while float-based interval equality, endpoint-ordering semantics, and uncovered Appendix B predicates remain unresolved. No certificate was available for an end-to-end run.

These notes are diagnostics, not claims that the announced theorem is false or independently verified. The verifier audit records coverage limitations and interval-arithmetic concerns; it does not evaluate the unavailable proof certificate. The [claim-to-artifact verification matrix](research/ALPOGE_BUCKMASTER_VERIFICATION_MATRIX.md) separates the paper, Lean, certificate, interval-verifier and reconstruction obligations.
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
- `research/HODGE_MODE_DECOMPOSITION_AND_PERIODIC_MEAN_CORRECTION.md` records the full finite-torus Leray/curl identity with the harmonic mean correction and distinguishes it from the whole-space low-frequency convention. `research/check_hodge_mode_decomposition.py` verifies multi-mode orthogonality, Pythagorean decomposition, and the periodic zero-mode term using exact rational arithmetic; this is finite-dimensional algebra, not a continuum or blow-up proof.
- `research/HILBERT_HODGE_RESIDUAL_PAIRING_LEMMA.md` states and proves the Hodge-projected residual pairing for divergence-free $W\in L^2_tH^2_x$ and $F\in L^2_{t,x}$ on $\mathbb R^3$ or $\mathbb T^3$, including the periodic mean-mode qualification. It yields $|\langle\Omega,\nabla\times F\rangle|\leq\|\nabla\Omega\|_2\|\mathbb PF\|_2$ without requiring the residual curl to be in $L^2$.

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

- `research/FINITE_CODIMENSIONAL_CUTOFF_STABLE_SLICE.md` shows, conditionally on a finite-dimensional transversality or stable-manifold graph hypothesis with compactly supported divergence-free complement, how to correct the finite-energy DSS cutoff onto the stable slice while retaining compact support, finite energy, the (O(R^{-1/2})) (dot H^1) error, and an explicit (O(\varepsilon^{-2})) energy cost.
- research/RESONANT_R3_SPHERICAL_OPERATOR_AUDIT.md derives the Cartesian-component spherical Laplacian, pressure-gradient coefficient, and degree-specific divergence constraints for the r^-3 profile correction; check_resonant_r3_spherical_operator.py checks the homogeneity coefficients exactly.
- research/RESONANT_R3_PRESSURE_PERIODIC_CLOSURE_AUDIT.md identifies the l=1 kernel in the leading pressure Poisson operator and derives the unique periodic r^-3 correction for time-dependent forcing. It records the additional pressure-normalization obligation needed before asserting a time-independent pressure coefficient; check_resonant_r3_pressure_periodic_closure.py checks the angular kernel and periodic ODE response. These are conditional asymptotic audits, not a profile existence or blow-up theorem.

- research/APPENDIX_B_CERTIFICATE_AND_JOIN_AUDIT_20261205.md records the missing certificate/manifest and proof-to-formalization gaps. It clarifies that the issue #3 cusp is excluded by the paper's stated C2 D_l/Z_l class, while requiring certificate-level verification of the corresponding joins.


- research/APPENDIX_B_INTERFACE_SURFACE_TERM.md gives an explicit C5 bump and exact positive order-epsilon coefficient for the Appendix B.1 plane-jump term; its checker verifies the surface contribution only, not the complete (B.20) inequality.
- `research/DERIVATIVE_MIXED_NORM_SCALING_AUDIT.md` extends self-similar mixed-norm scaling to arbitrary spatial derivative order; `research/check_derivative_mixed_norm_scaling.py` checks the exponents and terminal-time integrability thresholds with exact rational arithmetic, including rejection of non-Banach spatial exponents below one. This is a scaling audit, not a regularity theorem.
- `research/STRAIN_STRETCHING_SHARP_BOUND.md` derives a strain-form sharpening using the Betchov identity, the sharp trace-free symmetric-matrix cubic inequality, and exact strain norm relations; `research/check_strain_stretching_bound.py` checks the matrix bound and a manufactured periodic Betchov regression. The resulting conditional amplitude threshold improves the generic estimate by a factor of (3\sqrt3). The companion EXPLICIT_SHARP_SOBOLEV_STRAIN_THRESHOLD.md uses the sharp scalar Sobolev constant to give the explicit necessary bound max_s ||grad W(s)||_2 >= 3 sqrt(6) pi nu^(3/4); this universal bound is not claimed optimal for compatible strain fields. The exact exponent arithmetic is checked by research/check_explicit_sharp_sobolev_threshold.py.
- `research/AMPLITUDE_THRESHOLD_CONSTANT_SIMPLIFICATION.md` simplifies the conditional periodic-profile enstrophy lower bound to the exact factor `(4 nu / 3)^(3/4) / C_GN^3`; `research/check_amplitude_threshold_simplification.py` verifies the minimizer and simplification with exact rational arithmetic. This remains conditional on the profile hypotheses and a rigorously specified Gagliardo–Nirenberg constant.
- `research/RELATIVE_PERIODIC_PROFILE_ENSTROPHY_INVARIANCE.md` extends the scalar enstrophy, dissipation, stretching, and amplitude identities to profiles that recur after any fixed orthogonal isometry in O(3), including reflections. It records the determinant sign in the curl (axial-vector) transformation and matches the full isometry hypothesis in the Lean profile interface. `research/check_relative_periodic_profile_invariance.py` checks O(3) covariance and the integrated identities using exact Fourier arithmetic, including an orientation-reversing reflection. The extension remains conditional on smoothness and spatial-decay hypotheses; it does not establish profile existence or blow-up.
- `research/RELATIVE_PERIODIC_TAIL_EXPONENT_RIGIDITY.md` derives a conditional tail-exponent rigidity result for relative-periodic unforced profiles: a nonzero algebraic leading tail must be `r^-1`, no nonzero correction can occur at an exponent between `1` and `3`, and the `r^-3` coefficient is forced by the leading profile residual. `research/check_relative_periodic_tail_exponent_rigidity.py` checks the exponent ordering and drift/Floquet coefficients with exact rational arithmetic. The asymptotic hypotheses remain separate proof obligations.

- `research/PERIODIC_PROFILE_H1_VORTICITY_DISSIPATION_BOUND.md` derives a strain-only differential inequality for the H1 vorticity dissipation of a smooth periodic or orthogonally relative-periodic whole-space profile. A one-sided periodic derivative lemma converts certified strain/enstrophy envelopes and mean dissipation into a temporal peak bound, closing the conditional L^(3/2) dissipation factor in the weighted strain second-moment estimate. The companion exact-rational/numerical checker validates the skew-vorticity, symmetric-advection, drift, Young, periodic-envelope and temporal-moment algebra. This remains conditional on certified profile bounds and does not construct a profile or prove blow-up.

- `research/STRAIN_STRETCHING_SHARP_BOUND.md` derives a strain-form sharpening using the Betchov identity, the sharp trace-free symmetric-matrix cubic inequality, and exact strain norm relations; `research/check_strain_stretching_bound.py` checks the matrix bound and a manufactured periodic Betchov regression. The resulting conditional amplitude threshold improves the generic estimate by a factor of (3\sqrt3).
- `research/PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md` proves automatic degree-one pressure-source compatibility, derives the conditional degree-`-3` correction and bounded twisted-periodic resolvent, and gives a global Green-function formula for the pressure dipole under a differentiated tail hypothesis. `research/check_pressure_dipole_compatibility.py` and `research/check_pressure_dipole_global_matching.py` provide exact-rational worked-example regressions; neither establishes profile existence or blow-up.

- `research/RESONANT_R3_RIESZ_PRESSURE_TRACE_EXISTENCE.md` proves a conditional log-periodic pressure-trace expansion from the characteristic DSS velocity tail using Riesz-transform dilation covariance and an integrable stress remainder. `research/RESONANT_R3_RIESZ_TRACE_DILATION_DIRECTION_AUDIT.md` corrects the far-field discrete-scale Cauchy sequence to use expanding radii and supplies an exact-rational regression; this repairs the summation direction but does not verify the underlying Riesz increment estimate.

- `research/DSS_SPECTRAL_ALIGNMENT_CAP_FREE_MOMENT_ENCLOSURE.md` derives a sharp pointwise trace-free spectral-alignment inequality, a cap-free enstrophy-weighted strain second-moment enclosure using the stretching observable `C=∬|SΩ|²` and normalized alignment-defect observable `E=∬δ²/|Ω|²`, and a necessary compatibility condition for a discretely self-similar profile. It also proves the optimal moment-only superlevel bound with two-point extremizers. The standard-library exact-rational checker `research/check_dss_spectral_alignment_capfree.py` covers 1,625 pointwise cases, 1,625 cap-consistency cases, 144 extremizers, and three profile-compatibility cases. These are necessary-condition and certificate-design results, not a profile construction or a blow-up theorem.

- `research/NONNEGATIVE_PERIODIC_SUP_BOUND.md` sharpens the periodic H1 dissipation peak estimate by using nonnegativity to truncate the backward comparison at zero. It gives the exact positive-part envelope, the Lambert-W inverse in the crossing regime, and a rationally checkable algebraic upper bound; `research/check_nonnegative_periodic_sup_bound.py` checks the branch transitions, logarithmic inequality, rational square-root enclosures, and sample periodic profiles. This improves a conditional scalar/profile estimate and does not construct a Navier-Stokes profile or prove blow-up.

- `research/DSS_VORTICITY_WEAK_BLOWDOWN_LIMIT.md` derives a weak-* velocity/vorticity blow-down transport law from first-derivative tail bounds, without assuming pointwise second- or third-derivative decay; `research/check_dss_vorticity_weak_blowdown.py` checks the manufactured characteristic and twisted-periodic scaling.
- `research/DSS_VELOCITY_TANGENT_LIOUVILLE.md` upgrades vorticity tangents to velocity tangents using a harmonic Liouville lemma and proves zero period-averaged leading tangent drift; `research/check_dss_velocity_tangent_liouville.py` checks the separated-mode and rotation algebra.
- `research/NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md` proves that any nonzero weak-* velocity blow-down tangent forces essential unboundedness of the profile strong-`L^3` norm over a finite similarity-time interval, by weak lower semicontinuity and disjoint logarithmic annuli. Its checker validates scaling only; nonzero-tangent certification and profile-to-solution transfer remain open obligations.

- `research/DSS_LOG_PERIODIC_LEADING_TAIL_AUDIT.md` derives the exact log-radius transport, divergence, pressure-cylinder, and resonant r^-3 correction identities. It exhibits a bounded divergence-free toroidal log-periodic leading mode compatible with the leading transport and DSS periodicity, while clearly separating that mode from a full Navier–Stokes profile. `research/check_dss_log_periodic_leading_tail.py` checks the transformation and spectral symbols.

- `research/DSS_LOG_PERIODIC_GENERAL_EXPONENT_SELECTION.md` extends log-periodic DSS tail analysis to arbitrary decay exponent: a periodic annular vorticity Floquet argument forces either the critical vortical exponent 1 or a harmonic-gradient multipole, with global zero flux eliminating the exponent-2 monopole. It derives the twisted Fourier-mode compatibility for an arbitrary orthogonal DSS map. `research/check_dss_log_periodic_general_exponent.py` checks the exact-rational scaling and harmonic-mode algebra; the theorem remains conditional on a uniform smooth log-periodic leading tail.

- `research/DSS_LOG_PERIODIC_ESS_COMPATIBILITY.md` combines the general-exponent DSS tail selection with the Escauriaza–Seregin–Šverák endpoint criterion. It shows that the fast harmonic-gradient branches are L3-integrable and therefore incompatible with blow-up for an exact global DSS energy-class solution, while a nonzero smooth alpha=1 log-periodic vortical tail contributes a fixed positive L3 mass on infinitely many geometric shells. The note explicitly separates exact global DSS profiles from localized inner-profile constructions. `research/check_dss_log_periodic_ess_compatibility.py` checks the exact scaling exponents and shell-mass bookkeeping.
- `research/MOANA_KERNEL_FEDERATED_RESEARCH_RUNTIME.md` and `research/moana-kernel-policy.example.json` specify a fail-closed X48/X24 research-worker architecture and the user-space Moana Kernel plugin contract. `research/moana_admission.py` provides a pure worker-admission/dispatch planner (no remote side effects), with `research/test_moana_admission.py` covering connectivity, cost, resource, integrity and concurrency gates.

- `research/moana_contracts.py` validates immutable task/result manifests, checks commit/kernel/input/output hashes and resource budgets, rejects secret-like fields and public artifact URLs, and keeps numerical evidence distinct from interval, Lean-kernel, and independently reviewed proof claims. `research/test_moana_contracts.py` exercises these proof-provenance gates. `research/MOANA_X24_LIVE_ADMISSION_AUDIT_20261205.md` records the current read-only X48/X24 candidate admission snapshot; dispatch remains disabled.

- `research/moana_readonly_fleet_audit.py` provides a read-only, sanitized AWS/VPC route and private-reachability audit; it never enables dispatch or certifies billing treatment.


### 2026-12-05 zero-trace pressure-tail closure

- `research/ZERO_TRACE_DSS_EXPLICIT_PRESSURE_TAIL_CLOSURE.md` gives an explicit three-region Calderón–Zygmund pressure-tail estimate under uniform `W=O(r^-1)`, `grad W=O(r^-2)` assumptions and the decaying double-Riesz pressure gauge. It separates boundedness of the rescaled pressure from the distinct weak `H^-1` pressure-gradient obligation.
- `research/check_zero_trace_pressure_tail_closure.py` checks the radial decay powers and the exact zero-trace interpolation exponents. These are conditional estimates and do not prove existence of the profile or Navier–Stokes blow-up.

- `research/DSS_PERIODIC_FORCING_FOURIER_SPECTRUM.md` gives the exact mode-by-mode resolvent for periodic similarity-time coefficient forcing, including the resonant mean obstruction; `research/check_dss_periodic_coefficient_ode.py` verifies several Fourier harmonics with exact rational arithmetic. This is a coefficient-ODE audit, not a DSS profile or blow-up result.
- `research/RIESZ_PRESSURE_HMINUS1_FROM_L4_PROFILE.md` proves that the canonical double-Riesz pressure of a divergence-free `L^4` velocity lies in `L^2`, and its gradient lies in homogeneous `H^-1`; a uniform `W=O(r^-1)` tail plus a bounded core supplies the required uniform `L^4` bound. It makes the pressure-gauge identification a separate explicit obligation. `research/check_riesz_pressure_hminus1_from_l4_profile.py` checks the radial tail integrability and exponent bookkeeping; it does not verify the Fourier multiplier proof or a candidate profile.
- `research/DSS_L3_PRESSURE_GRADIENT_LOCAL_TAIL_ENVELOPE.md` refines the global pressure-gradient reduction to a local Calderón–Zygmund estimate plus an explicit exterior source-tail integral. Under critical `W=O(r^-1)`, `grad W=O(r^-2)` tails, the far-field contribution to the local `L^3(B_R)` pressure-gradient norm is `O(R^-2)`. `research/check_dss_l3_pressure_local_tail.py` checks the radial exponent bookkeeping exactly; the singular-integral estimate and tail hypotheses remain analytic obligations, and this is not a profile construction or blow-up proof.
- `research/SESSION_CONTINUATION_20261205T1110Z_GPT62.md` records the pressure-gradient estimate refinements, regression results, PR #313, and the Moana/X24 dispatch blockers for the 11:10 UTC continuation.
- `research/DSS_L3_PARAMETERIZED_PHASE_TRADEOFF.md` optimizes the threshold split in the DSS phase-set lower bound: `theta=1/2` uniquely maximizes the guaranteed phase-measure times cubed-amplitude product. Relative to `theta=1/4`, the phase measure scales by `2/3`, the cube-amplitude coefficient doubles, and the product improves by `4/3`. Its exact-rational checker validates algebra only; the parent PDE/profile and tracking hypotheses remain unchanged.

### 2026-12-05 global DSS characteristic-tail limit

- `research/LOG_PERIODIC_DSS_FAR_FIELD_TRANSPORT.md` derives the one-period log-radius transport and phase-averaged tail cancellation.
- `research/DSS_GLOBAL_CHARACTERISTIC_TAIL_PROFILE.md` strengthens that reduction under uniform second-derivative and pressure-gradient decay: it constructs an exact rotation-twisted log-periodic tail limit with an `O(r^-2)` remainder, identifies averaged `L^p` tail constants, and now excludes a zero `L^2` tail trace by an explicit Escauriaza–Seregin–Šverák endpoint contradiction. The zero-trace audit checks finite energy, pressure integrability, cutoff flux decay, and the recurring shrinking-ball gradient blow-up. `research/check_dss_global_characteristic_tail_profile.py` checks scalar averaging and exponent bookkeeping only. This remains conditional on the paper's smooth-profile theorem and canonical pressure identification; it does not verify the missing numerical certificate or prove blow-up.

- `research/FINITE_ENERGY_VORTEX_CORE_RESIDUAL_AUDIT.md` derives a finite-energy Gaussian-localized swirl ansatz, proves a pure-swirl-only finite-energy no-go lemma, and gives an exact pointwise forcing-residual lower bound for a contracting core; it is not a blow-up construction. `research/verify_finite_energy_vortex_core.py` and `research/test_finite_energy_vortex_core.py` provide standard-library exact-rational checks of the core Laplacian, residual sign, pressure balance, and logarithmic energy lower bound.
- research/MOANA_FLEET_INTEGRATION_20261205.md records the sanitized, metadata-verified fleet topology, corrects the X48/X24 instance-class mapping, and defines fail-closed VPC transfer, worker admission, signed enrollment, and the application-level Moana Kernel plugin architecture. It does not claim that the scheduler or four-worker fleet is deployed.

- research/LOCAL_DSS_L3_ENDPOINT_FROM_RINV_TAIL.md gives a conditional endpoint obstruction: a uniform nonzero 1/r velocity tail on an angular patch yields logarithmic profile L3 growth, and a global Lm transfer error closes the p=3 Serrin endpoint when kappa >= (1/2)(1-3/m) (kappa >= 1/4 for m=6). It does not prove profile existence or finite-energy matching.

- research/DIVERGENCE_FREE_CUTOFF_FOR_RINV_DSS_TAIL.md gives a divergence-corrected compact cutoff for smooth divergence-free 1/r-tail profiles: finite-energy compactly supported data, exact agreement on an inner ball, and O(R^-1/2) homogeneous-H1 error via a scaled right inverse of divergence. It does not prove stable-manifold persistence.

- research/STABLE_MANIFOLD_CORRECTION_FOR_COMPACT_DSS_CUTOFFS.md gives a conditional finite-codimension implicit-function theorem: in dot-H1_sigma, surjectivity of the stable-manifold constraint derivative automatically supplies compactly supported solenoidal correction directions by density. An O(R^-1/2) divergence-free cutoff can then be corrected onto the manifold with O(R^-1/2) coefficients. The actual PDE stable manifold and surjectivity remain open.

- research/COMPACT_SOLENOIDAL_DENSITY_IMP_USES_SURJECTIVITY.md proves that a continuous surjective map from a Banach space to finite-dimensional R^N maps any dense linear subspace onto R^N. Thus compact-support transversality is automatic when the chosen stability space is defined as the closure of compactly supported solenoidal fields.
- research/LOCAL_DSS_FULL_SERRIN_RAY.md states a conditional obstruction: a nonzero DSS profile orbit with strong continuity, rotation/dilation covariance, and a transfer estimate forces divergence of every Serrin-admissible norm for 3 < p <= infinity, with the p=3 endpoint explicitly excluded. The exact-rational checker covers critical and above-critical q, p=infinity, and the false interpolation counterexample.


- `research/ALPOGE_BUCKMASTER_REPRODUCIBILITY_AUDIT.md` records a dated upstream repository inventory for the claimed Alpöge–Buckmaster unforced blowup construction, including certificate filename candidates, formalization grep matches, and Lean toolchain availability. It explicitly distinguishes repository inventory from mathematical verification.


- `research/RADIAL_PROFILE_ALGEBRAIC_FAR_FIELD.md` derives the conditional algebraic tail for the separable symmetry-plane profile, with exact-rational checks. `research/RADIAL_PROFILE_FAR_FIELD_STABLE_MANIFOLD_WKB_20261205.md` adds the formal four-mode WKB count: one algebraic and one stretched-exponential decaying mode, plus two growing modes. The resulting two-dimensional stable-manifold picture motivates two-parameter axis shooting; `verify_radial_profile_wkb_mode_balance.py` checks six coefficient balances exactly. These are reduced-ODE asymptotics, not a global profile or Navier–Stokes blow-up proof.


### Moana per-worker resource governor

- `research/MOANA_RESOURCE_GOVERNOR.md` documents the non-authorizing resource governor. `research/moana_resource_governor.py` recommends CPU/I/O budgets for new work only, fails closed on stale or malformed telemetry, pauses on hard pressure, throttles soft pressure, accounts for active jobs, and requires three clean samples before resuming normal capacity. `research/moana-resource-governor-policy.example.json` is the typed policy template; `research/test_moana_resource_governor.py` covers its behavior. The governor does not enroll workers or enable dispatch.

- `research/DSS_TERMINAL_WINDOW_L3_MODULUS.md` derives a quantitative terminal-window L3 blow-up modulus from a DSS inverse-radius tail and a critical-rate solution-to-profile transfer estimate. The conclusion is conditional on those analytic hypotheses; `research/check_dss_terminal_window_l3_modulus.py` checks the exact-rational recurrence-window arithmetic.

- `research/DSS_RATE_FREE_CESARO_PROFILE_OBSERVABLE.md` strengthens the exponential profile-defect lemma: bounded convergence of a profile to a periodic reference in the critical spatial norm, with positive reference period mass, gives accumulated critical observable `NM+o(N)`. Integrable defect is needed only for the stronger `NM+O(1)` remainder. `research/check_dss_rate_free_cesaro_profile_observable.py` checks the power-observable Lipschitz inequality and exact-rational non-summable vanishing-defect examples. This remains conditional on PDE profile convergence and uniform bounds.


- research/DSS_ODD_PARITY_FORMAL_RECURSION_AND_FIRST_CORRECTIONS_20261205.md strengthens the all-odd DSS pressure-resonance exclusion: the untwisted periodic pressure operator is invertible on even spherical modes with an explicit spectral gap, and the full coefficient recurrence closes formally at every order. It also gives exact first and second corrections for an \(l=2\) poloidal benchmark and defines a \(C_{19}\)-invariant odd toroidal test seed. research/check_dss_odd_parity_first_two_corrections.py checks the displayed low-order identities and seed properties over exact rationals. This is formal coefficient solvability, not a convergent profile or blow-up theorem.
- `research/WEAK_DSS_TRACE_TO_SUITABLE_BREAKDOWN_20261205.md` derives the canonical pressure gauge and local energy equality directly from the literal weak DSS profile predicate, proves the radial trace exists and excludes zero trace by the global energy ODE and Escauriaza–Seregin–Šverák endpoint criterion, then obtains phasewise local critical-`L^3` blow-up from positive trace. Combining with the merged weak-DSS `L^q` concentration lemma at the predicate's `q=6` endpoint gives time sets of measure at least `c log(R)/R^(7/2)` on which the local cubic integral is at least `c log(R)`. `research/check_weak_dss_trace_to_suitable_breakdown.py` checks the shell and physical scaling exponents with exact rational arithmetic. This is conditional on existence of the weak profile; it does not supply the Appendix B certificate or prove unconditional blow-up.


## New research note — 2026-12-06

- `research/AXISYMMETRIC_HARDY_UNIT_ENERGY_NEAR_EXTREMIZERS_20261206.md` constructs smooth, compactly supported, divergence-free axisymmetric swirl data with any prescribed positive kinetic energy and asymptotically sharp radial Hardy ratio (p/2) (equivalently, sharp swirl-form constant (p)) for the projected centrifugal source. It repairs the earlier scratch construction's missing axial cutoff. This is an R1 kinematic sharpness result, not a Navier–Stokes trajectory or blow-up theorem; the Gamma-equation time-integrability and same-trajectory pressure/strain closure remain open.


## 2026-12-06 research continuation

- `research/DSS_SELF_NORMALIZED_HOLDER_TAIL_SHARPNESS_20261206.md` improves the uniform-phase spatial-tail lemma by replacing the global amplitude bound with the actual projected tail supremum. It yields the sharper exponent `2 alpha/(2 alpha+1)`, removes the global `M` constant, and proves exponent sharpness with an explicit scalar Hölder pulse. `research/check_dss_self_normalized_holder_tail_sharpness_20261206.py` checks the pulse integral, regime boundary, and exponent comparison using exact rational arithmetic. This is an abstract compactness estimate; the matching uniform Hölder modulus for a Navier–Stokes vorticity/strain profile remains an open PDE obligation.


## 2026-12-06 research continuation — negative-norm time regularity

- `research/DSS_HMINUS2_TIME_CONTROL_NOT_UNIFORM_SPATIAL_TAIL_20261206.md` constructs smooth, compactly supported divergence-free vorticity packets with increasing spatial frequency and escaping supports. A summable sequence of time pulses has bounded (L^infty_tL^2_x) norm, bounded (L^infty_tH^{-2}_x) time derivative, and finite spacetime (L^2) mass, but its uniform-in-time exterior (L^2) tail never decays. `research/check_dss_hminus2_tail_pulse_obstruction_20261206.py` checks the exact rational frequency/time schedule. This is a kinematic obstruction, not a Navier–Stokes trajectory or blow-up result.

- research/NS_DSS_VORTICITY_WEAK_H1_FIXED_SHELL_TRANSFER_20261206_GPT62.md removes the unsupported third-derivative dependency from a fixed-shell vorticity lower-bound route by transferring the nonzero leading curl through uniform velocity-tail convergence and weak-H1 compactness. It corrects the half-period rotational symmetry to twisted covariance, using the full identity period S for vector Fourier/Hodge analysis. The result remains conditional on the profile, projected-tail estimate, ESS suitability passage and dot-H1 tracking theorem; it is not certificate verification or an unconditional blow-up proof. Regressions: research/test_ns_dss_vorticity_weak_h1_transfer_20261206.py and research/test_ns_dss_fixed_shell_typei_20261206.py.


- `research/NS-29-profile-interface-to-quantitative-hardy-strain-bridge-20261206.md` maps the formal DSS profile's first/second derivative decay constant to explicit vorticity-tail, finite-enstrophy-dissipation, Hardy-gap, and strain-superlevel constants; its exact-rational regression is `research/check_ns29_profile_interface_hardy_bridge.py`. This is conditional on profile nontriviality and the averaged enstrophy identity, and does not prove profile existence or blow-up.


- `research/NS-10-S12-diffusive-commutator-persistence-criterion-20261206.md` proves an abstract Duhamel Taylor-remainder criterion: a same-trajectory generator graph-norm bound and source time-variation bound preserve at least half the initial commutator impulse through a target time. For the critical diffusive scale, the sufficient budget is (M_\varepsilon+N_\varepsilon\le\nu k_*\varepsilon^{-13/2}). The PDE bounds remain unproved; this is not a blow-up result. Exact-rational regression: `research/check_ns10_s12_commutator_persistence.py`.


- research/NS-07-S21_ASYMPTOTIC_BKM_TRACKING_LIMIT_20261206.md sharpens the NS-07-S20 compact-core BKM estimate: strong homogeneous-H1 tracking yields the full profile vorticity mass in the liminf, doubling the optimized asymptotic coefficient. research/check_ns07_s21_asymptotic_bkm_tracking.py checks optimizer identities and tracking-loss ratios with explicit exceptions active under optimized Python. This remains conditional on the unproved DSS profile and same-trajectory tracking theorem; it is not an unconditional blow-up proof.

## 2026-12-07 research continuation — derivative-free pressure dipole

- `research/NS-55_LOG_PERIODIC_DEGREE_ONE_PRESSURE_VALUE_RESOLVENT_20261207.md` derives a value-only half-line resolvent for the resonant degree-one pressure dipole of a log-periodic divergence-free tail. It integrates the renormalized stress-flux primitive by parts, proves the bound `5 A^2 + B^2 + 2 A B` and `16 R delta` stability, and transfers the existing `O(r^-7/5)` velocity-tail convergence to an `O(r^-12/5)` particular-pressure remainder without assuming derivative convergence. Exact-rational regression: `research/check_ns55_log_periodic_degree_one_pressure_value_resolvent.py`. Combined with NS-50, the global finite-energy dipole must cancel between profile core and outer gluing under the stated C2 hypotheses; constructing that gluing and proving blow-up remain open.


## 2026-12-07 research continuation — stationary axisymmetric profile obstruction

- `research/NS-75_FINITE_HARMONIC_OBSTRUCTION_AND_LANDAU_BASE_20261207.md` proves that a smooth stationary axisymmetric degree-minus-one profile must have zero swirl and that its meridional angular profile cannot be a nonzero finite polynomial. The exact Landau family gives an infinite-mode comparison profile on the punctured space, but it is singular at the origin and carries a point force distributionally. Exact-rational regression: `research/test_ns75_landau_profile_harmonic_obstruction.py` (5 tests, normal/-O/-OO). This rules out a restricted stationary finite-harmonic ansatz only; time-dependent DSS profiles, smooth core matching, and unforced blow-up remain open.


- `research/NS-76_LANDAU_POINT_FORCE_POSITIVE_SERIES_20261207.md` rewrites the classical Landau point-force coefficient as a strictly positive exact power series in `1/A`, proves two-sided elementary bounds, and supplies exact-rational truncation-tail enclosures. Checker: `research/test_ns76_landau_point_force_series.py`. This quantifies the nonzero distributional forcing carried by the stationary Landau profile; it does not construct an unforced smooth finite-energy solution.


- `research/NS-77_LANDAU_WEAK_L3_PROFILE_CLASSIFICATION_20261207.md` gives the exact radial integrability thresholds and the distribution function of any nonzero degree-minus-one profile: it is weak-L3 with exact quasi-norm cubed `M3/3`, but not strong L3 or global L2. This clarifies why the Landau field is critical weak-L3 data, not an admissible finite-energy unforced solution. Checker: `research/test_ns77_landau_weak_l3_classification.py`.


## 2026-12-07 — Q5 independent-route status

Q5 remains an active independent research direction; it is not being treated as dependent on the Alpöge–Buckmaster DSS construction or its Appendix B certificate. That literature is retained only as a comparative track. The Q5 objective is a direct argument for an actual smooth, divergence-free, finite-energy solution of the unforced 3D Navier–Stokes equations.

Current findings and limits:

- The symmetric equal-width/equal-amplitude two-Gaussian pure-swirl launch family with zero meridional velocity is a rigorously excluded launch ansatz: its Q5 initial compression functional is strictly negative for every lobe separation. This is a family-specific no-go result, not a no-go theorem for Q5 or for pure-swirl data generally.
- A separate Hodge/Laplace-sector analysis establishes strict positivity of the relevant pairing for finite nonzero positive compactly supported mixtures of sheared Gaussians with one common real shear. Its analytic point-pair positivity result removes the earlier restriction on radial-exponent support ratios; 1,452 exact-rational regression cases are reported as passing.
- The common-shear mixture result is a functional/initial-profile positivity result only. It does not show that the Navier–Stokes flow preserves that mixture class, nor does it close pressure, variance, circulation, meridional-strain, viscosity, or same-trajectory source estimates. Mixtures with different shear parameters are not covered by that theorem.
- The central Q5 gap remains converting favorable launch geometry or Hodge positivity into sustained amplification on the same actual unforced Navier–Stokes trajectory, with pressure, transport, viscosity, boundary terms, and meridional feedback all controlled.

Next priorities: (1) construct and test a more general smooth divergence-free seed with nonzero meridional strain and swirl; (2) derive same-trajectory pressure and source bounds; (3) close variance and circulation evolution with the full viscous debit; (4) establish a valid differential inequality on the actual trajectory; and (5) prove finite-time breakdown and verify incompatibility with smooth continuation. Abandon individual ansätze when their inequalities fail; do not confuse launch-time positivity, model identities, or scalar Riccati comparisons with a Navier–Stokes blow-up theorem.

Evidence boundary: Q5 has useful analytic and exact-rational subresults, but no verified finite-time blow-up proof. The primary project objective is an independent solution; comparative DSS work is optional and non-prerequisite.


### 2026-12-07 NS-11-S5 — quartic Riccati viscous pointwise-sign obstruction

- `NS-11-S5_QUARTIC_VISCOUS_COVARIANCE_POINTWISE_OBSTRUCTION_20261207.md` audits the two viscous terms in the Q5 quartic-mean Riccati identity. With (X=\eta^2\nabla A), (Y=\eta\nabla\eta), and (a=A+m), their combined pointwise integrand is (8X\cdot Y+12a|Y|^2). The aligned 2-by-2 matrix has determinant (-16), independent of (a); the exact witness (Y=e, X=-(3a/2+1)e) gives value (-8) for every real (a).
- Therefore a pointwise nonnegativity argument cannot be obtained from a lower bound on (A+m) alone. This is a local algebraic obstruction only; it does not assert independent realizability of these gradients on an NS trajectory and does not rule out integrated PDE cancellations.
- The Q5 closure target is sharpened to a same-trajectory estimate for the full mixed viscous term together with the pressure/swirl debt. Four exact-rational regression tests pass in normal, `-O`, and `-OO` modes.
- Evidence R1/R2 algebraic only; no blow-up conclusion.


### NS-11-S5 Q5 viscous debt receiver refinement (2026-12-07)

The pointwise completed square for the indefinite viscous form is valid when a=A+m>0. A uniform positive barrier on the entire quartic weighted domain is impossible, however, because the centered quantity A+m has weighted mean zero. PR #1536 corrects that global feasibility gap; a local use must estimate the complementary region and cutoff terms. The whole-viscosity covariance identity, curvature-variance debt, and positive Hessian norm bounds provide conditional alternatives without that impossible global barrier. Same-trajectory pressure and norm budgets are still unproved. See `research/NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md` and `research/NS-11-CURVATURE-HESSIAN_POSITIVE_NORM_RECEIVER_20261207.md`.

## 2026-12-07 — NS-11-S6 Q5 material-pressure reformulation

The mixed viscous term in the Q5 quartic Riccati identity can be integrated by parts and rewritten using the lifted radial-strain equation:

\[(8\nu/Z)\int \eta^3\nabla A\cdot\nabla\eta=-2\langle\nu\Delta_5A\rangle_4=-2\langle D_tA+A^2-\eta^2+\Pi\rangle_4.\]

The equivalent quartic identity is

\[m'=m^2+7\operatorname{Var}_4(A)+\langle-2D_tA-2A^2+\eta^2-\Pi\rangle_4+\frac{12\nu}{Z}\int(A+m)\eta^2|\nabla\eta|^2.\]

This is exact bookkeeping, not a closure: pressure and the material derivative remain in the same-trajectory debt. See `research/NS-11-S6_QUARTIC_MATERIAL_PRESSURE_REWRITE_20261207.md`. Four exact-rational regression tests pass in normal, `-O`, and `-OO` modes. No blow-up theorem is established.


## 2026-12-07 — reviewed master research session

The [master session report](research/NS_MASTER_SESSION_20261207_0448.md) records 17 merged mathematical/infrastructure contributions: signed and zero-trace Picone receivers, global source allocation and exact budget targets, whole-viscosity curvature and p>=9 Hessian reductions, complete real D19 cancellation checks, and Moana admission/accounting fixes. The [session manifest](research/NS_MASTER_SESSION_20261207_0448.json) contains exact reviewed heads and merge commits; the [X48 receipt](research/NS_MASTER_X48_VERIFICATION_20261207.json) records 110 tests at one exact merged pin with one-CPU/low-priority execution. The final six-test high-power extension is separate local evidence.

The session also reconciles the available p=4/p=365 observer formulas and records the missing canonical seed/source hashes and same-trajectory pressure/curvature budgets. Fleet observations are timed snapshots, not signed role or dispatch admission. No four-worker deployment, native hot swap, or Navier–Stokes blowup is claimed.


## 2026-12-07 — NS-103 orientation-reversing Floquet extension

For det(Q)=-1, factor Q=-R with R in SO(3) and choose exp(PA)=R. The co-rotating degree-one coefficients are anti-periodic over P, so their unweighted 2P mean is zero; the nontrivial identity is the one-period anti-Floquet average, which retains the endpoint term +4 f_tilde(0)/P. A correction to the first merged version records the exact formula and rational sign checks. The candidate monodromy and source tails remain unverified; no blow-up result is claimed. See `research/NS-103_ORIENTATION_REVERSING_FLOQUET_DOUBLE_PERIOD_20261207.md`.


## 2026-12-07 — NS-104 unified parity-aware Floquet identity

For any orthogonal DSS monodromy Q in O(3), let delta=det(Q) and R=delta Q in SO(3). A real skew logarithm A of R yields co-rotating degree-one coefficients with Floquet parity delta. The single one-period average has endpoint correction `2(1-delta) f_tilde(0)/P`, recovering the proper-rotation NS-78 formula and the corrected improper NS-103 formula in one statement. Exact-rational regressions check both parity cases; no candidate profile or blow-up result is claimed. See `research/NS-104_UNIFIED_PARITY_AWARE_FLOQUET_AVERAGE_20261207.md`.

- `research/NS-105_FLOQUET_INVERSE_DOMAIN_OBSTRUCTION_20261207.md` gives an explicit diagonal-unitary counterexample showing that L2 forcing and uniform derivative smoothing do not imply an L2 inverse when Floquet eigenphases accumulate at zero; `research/test_ns105_floquet_inverse_domain_obstruction.py` checks exact-rational finite truncations. This is an abstract receiver-domain obstruction, not a Navier–Stokes profile or blow-up result.
