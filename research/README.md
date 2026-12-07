

### 2026-12-06 DSS leading-tail and axisymmetric Type-I obstructions

- `DSS_NONZERO_LEADING_TAIL_ANNULAR_L3_DIVERGENCE_20261206.md` proves a conditional quantitative lower bound: a nonzero (r^{-1}) leading angular coefficient with a uniform (L^3(S^2)) remainder forces more than (a_0^3/12) of (L^3)-mass on each dyadic annulus. This blocks a uniform strong-(L^3)/ESS endpoint argument under those hypotheses; it does not establish that the Alpöge–Buckmaster profile has such a coefficient.
- `AXISYMMETRIC_DSS_WEAK_L3_TYPE1_NO_GO_20261206.md` combines exact critical weak-(L^3) scaling, DSS recurrence, and Ożański–Palasek (2023), Theorem 1.1 / Corollary 1.2, to exclude nontrivial classical axisymmetric periodic DSS profiles with a uniform (C/(1+|y|)) Type-I envelope. This is an axisymmetric-class no-go only; the primary non-axisymmetric blow-up question remains open.


### 2026-12-06 Alpöge–Buckmaster proof-chain source audit

- `ALPOGE_BUCKMASTER_PAPER_LEAN_CORRESPONDENCE_AUDIT_20261206.md` pins the authors' 20 Nov 2026 repository snapshot and Lean/Mathlib revisions; separates Theorem 1.1's quantitative blow-up-rate/profile-convergence conclusions from the formal global nonexistence statements; records the weak-profile-to-smooth-profile gap around Proposition 7.11; and lists the certificate-definition correspondence and Appendix B formal-only obligations. The certificate bytes and external Arb/FLINT verifier remain absent, and no Lean rebuild or independent certificate verification is claimed.


### 2026-12-06 Alpöge–Buckmaster certificate reproducibility audit

- `ALPOGE_BUCKMASTER_CERTIFICATE_AND_VERIFIER_AUDIT_20261206.md` records that the authors' 64-hex certificate fingerprint lacks a published algorithm/serialization/file manifest in the inspected primary sources, and audits the public third-party verifier's documented coverage gaps, trusted `V_invertible` flag, presence-only tree check, and float-based interval equality hazard. No real certificate or python-flint replay is available; this is a verifier audit, not a refutation of the theorem.


### 2026-12-06 Appendix B.1 cross-plane join regularity gap

- `ALPOGE_BUCKMASTER_APPENDIX_B1_JOIN_REGULARITY_GAP_20261206.md` audits authors' open issue #2: the written piecewise-weight description omits cross-plane joins at y3=0, while the Lean `IsJoinedScalar` / `plane_joins` and `IsWeightValues` structures require them. It derives the local distributional jump from a |y3| kink and records the reported B.20 counterexample as not independently replayed. This is a paper/Lean specification gap, not a refutation of the Lean theorem or evidence that the missing certificate violates the joins.


### 2026-12-06 Appendix B.20 D-term axisymmetric interface test

- `ALPOGE_BUCKMASTER_APPENDIX_B20_D_TERM_INTERFACE_TEST_20261206.md` records authors' open issue #3 and derives the exact normal-derivative jump 1/(2r) for the proposed D-term kink. It explains the omitted plane surface term and the reported localized axisymmetric test; the full O(epsilon) versus O(epsilon^2) comparison is not independently replayed. This is a failure of the unjoined piecewise class, not of the joined Lean hypothesis or evidence that the unpublished certificate violates it.


### 2026-12-06 independent Lean rebuild and axiom evidence

- `ALPOGE_BUCKMASTER_LEAN_REBUILD_AXIOM_EVIDENCE_20261206.md` records a third-party report from the authors' PR #4: successful 10,987-job Lean build, six comparator checks, standard axioms only for 27 theorems, and no opaque declarations in `Breakdown.*`. This materially upgrades Lean-side evidence, but the reviewer explicitly excluded the numerical Appendix B certificate; the certificate/verifier and paper-to-Lean obligations remain open.


### 2026-12-06 DSS solenoidal localization

- `NS07_RADIAL_HOMOTOPY_SOLENOIDAL_CUTOFF_20261206_GPT62.md` gives an explicit radial Poincare-homotopy vector potential for a smooth divergence-free `1/r` DSS tail. It constructs a compactly supported solenoidal cutoff agreeing on `B_R`, with `||W_R-W||_{dot H^1}=O(R^-1/2)`, `||W_R||_2^2=O(R)`, and conditional local pressure/heat-tail bounds. This is an R1 localization lemma under pointwise profile-tail assumptions, not profile existence or blow-up.
- Regression: `test_ns07_radial_homotopy_cutoff_20261206.py`; four tests passed in normal, `-O`, and `-OO` modes.

- [Weak-L2 annular tangent selection](WEAK_L2_ANNULAR_TANGENT_SELECTION.md) — conditional homogeneous tangent classification and period-independent H^-1 residual stability.
- [Approximate-DSS monodromy stability](APPROXIMATE_DSS_MONODROMY_STABILITY.md) — quantitative closure-defect and profile-residual estimates.
- [Critical DSS mode resolvent](DSS_MODE_RESOLVENT_CRITICAL_BRANCH.md) — isolates the rotationally invariant critical vorticity component and controls non-invariant modes.

### 2026-12-06 NS-07-S6 moving radial-homotopy generator residual

- `NS07_RADIAL_HOMOTOPY_SIMILARITY_GENERATOR_RESIDUAL_20261206_GPT62.md` derives the exact intertwining identity between the degree-zero homotopy-potential generator and the backward-DSS profile generator. For the moving radius (R(s)=R_{phys}e^{s/2}), the cutoff commutator cancels exactly and the full generator residual is (O(R^{-1/2})) in (L^2), under the stated pointwise profile, pressure-gradient and core bounds. This is a new conditional moving-cutoff estimate; it does not close nonlinear stability or prove blow-up.
- Regression: `check_ns07_homotopy_similarity_generator_residual_20261206.py`; exact-rational integral, cutoff-cancellation and scaling checks pass in normal, `-O`, and `-OO` modes. The four existing radial-homotopy regression tests also pass.

### 2026-12-06 NS-07-S8 similarity-time integrability of the homotopy generator residual

- `NS07_RADIAL_HOMOTOPY_GENERATOR_TIME_INTEGRABILITY_20261206_GPT62.md` integrates the NS-07-S7 moving-radius residual with (R(s)=R_p e^{s/2}), proving explicit (L^1_sL^2_y) and (L^2_sL^2_y) bounds. This controls the generator forcing budget only; it does not assert that the full nonlinear/viscous/pressure residual lies in the same evolution space.
- Regression: `check_ns07_homotopy_generator_time_integrability_20261206.py`; exact-rational Laplace moments pass.

### 2026-12-06 NS-07-S9 complete projected homotopy-cutoff residual

- `NS07_RADIAL_HOMOTOPY_COMPLETE_PROJECTED_RESIDUAL_20261206_GPT62.md` combines the static homogeneous-H1 cutoff error, the moving similarity-generator L2 residual, the nonlinear stress tail in homogeneous-H-1, and the viscous truncation in homogeneous-H-1. The Leray-projected profile residual is bounded in the sum space L2 plus homogeneous-H-1 by B_all R^(-1/2)+D R^(-3/2)(1+log(R/r0)), hence is L1/L2 integrable in similarity time for R(s)=R_p e^(s/2). This is a complete conditional projected-profile residual estimate, not a stability or blow-up theorem.
- Regression: `check_ns07_homotopy_complete_projected_residual_20261206.py`; exact-rational scaling and time-budget checks pass.

### 2026-12-06 NS-07-S11 vanishing-residual finite-energy approximants

- `NS07_VANISHING_RESIDUAL_FINITE_ENERGY_APPROXIMANTS_20261206_GPT62.md` records the consequence of NS-07-S9: for each finite cutoff, the similarity profile is smooth, compactly supported and divergence-free, agrees exactly with the candidate profile on expanding balls, and has finite physical kinetic energy uniformly in time for that cutoff. The complete projected residual tends to zero in the stated mixed similarity-time norms as the cutoff grows. The available energy upper bound is (O(R_p)), not uniform in cutoff; no exact unforced solution or limiting finite-energy datum follows.
- Regression: `check_ns07_vanishing_residual_approximation_20261206.py`; cutoff, residual-budget and physical-energy scaling sanity checks pass.

### 2026-12-06 NS-07-S12 fixed-support, uniform-energy vanishing-residual sequence

- `NS07_FIXED_SUPPORT_UNIFORM_ENERGY_VANISHING_RESIDUAL_20261206_GPT62.md` rescales the NS-07-S9/S11 cutoff sequence with (T_p=(L/R_p)^2). The physical support remains (B_{2L}), the velocity agrees exactly with the candidate profile on (B_L), and the physical kinetic-energy upper bound is (C_E L), uniformly in time and cutoff index. The full projected similarity residual still tends to zero in (L^1_s) and (L^2_s) of (L^2+dot H^{-1}). Initial enstrophy grows at most like (R_p/L); the result is approximate only.
- Regression: `check_ns07_fixed_support_uniform_energy_vanishing_residual_20261206.py`; support, energy, residual-budget and gradient-scaling checks pass.

### 2026-12-06 NS-07-S13 physical-time energy-forcing norm

- `NS07_PHYSICAL_TIME_ENERGY_FORCING_RESIDUAL_20261206_GPT62.md` converts the fixed-support approximate profile residual into physical time. The generator component is in (L^1_tL^2_x) with bound (sqrt L[2B/R_p+D(a_p+1/2)/R_p^2]); the stress/viscosity component is in (L^2_tdot H^{-1}_x) with bound (C_-sqrt L/R_p). Their sum tends to zero as (R_p	oinfty), in the natural duality for the energy class. This remains an approximate forcing estimate, not a nonlinear stability theorem.
- Regression: `check_ns07_physical_time_energy_forcing_residual_20261206.py`; scaling and time-measure checks pass.


### 2026-12-06 DSS monodromy endpoint Lorentz–Schatten approximation

- `DSS_MONODROMY_WEAK_SCHATTEN_ENDPOINT_20261206_GPT62.md` upgrades the PR #885 fixed-p estimate using the endpoint weak-Schatten restriction bound \(\mathfrak S_{3,\infty}\) and the product inclusion \(\mathfrak S_2\cdot\mathfrak S_{3,\infty}\subset\mathfrak S_{6/5,2}\). Conditional on the same profile, Oseen-kernel, and cutoff hypotheses, the balanced rank-\(N\) approximation error improves to \(O(N^{-5/24})\). This is a spectral-approximation improvement, not profile existence or blow-up.
- Regression: `check_dss_monodromy_weak_schatten_endpoint_20261206.py`; exact-rational checks pass in normal, `-O`, and `-OO` modes. The test verifies ideal-exponent and cutoff-balancing arithmetic only.

### 2026-12-06 DSS weak-H1 fixed-shell vorticity transfer

- NS_DSS_VORTICITY_WEAK_H1_FIXED_SHELL_TRANSFER_20261206_GPT62.md removes the unsupported third-derivative dependency from the fixed-shell vorticity lower-bound route. It transfers nonzero leading curl using uniform velocity-tail convergence and weak-H1 compactness. The half-period rotational symmetry is treated as twisted covariance; the full identity period S is used for vector Fourier/Hodge analysis.
- Regressions: test_ns_dss_vorticity_weak_h1_transfer_20261206.py (PASS: 1,024 exact spectral samples, twisted-period witness, and scaling checks) and test_ns_dss_fixed_shell_typei_20261206.py (PASS: 7 tests).
- Status: conditional analytic corollary only. Independent review of the projected-tail estimate, ESS suitability passage, spectral decomposition, and tracking theorem remains required; the numerical certificate remains a separate gate.
- Session handoff: SESSION_HANDOFF_20261206_DSS_WEAK_H1_GPT62.md.


### 2026-12-06 variable-shell Lorentz obstruction for all finite real q

- `VARIABLE_SHELL_LORENTZ_OBSTRUCTION_ALL_REAL_Q_20261206.md` extends the variable-volume shell argument from integer q to every finite real q>0, including 0<q<1. The explicit lower bound is N c^q (1-rho) min(1,3/q). It requires only a uniform multiplicative volume gap and a scale-invariant amplitude-volume lower bound; exact geometric self-similarity is unnecessary. The result remains conditional on verifying the whole-shell pointwise lower bound for an actual candidate profile or solution, and is not a blow-up theorem.
- Regression: `check_variable_shell_lorentz_all_real_q_20261206.py` checks the Bernoulli-power bound and finite-shell coefficient using exact rational arithmetic for rational q>0 and rational 0<rho<1.


### 2026-12-06 variable-shell Lorentz obstruction without a uniform gap

- `VARIABLE_SHELL_LORENTZ_OBSTRUCTION_VANISHING_GAPS_20261206.md` removes even the uniform multiplicative shell-gap assumption: if disjoint shell volumes V_k increase without bound and the scale-invariant amplitude-volume lower bound holds on every whole shell, then the Lorentz integral diverges for every finite real q>0. The key fact is that V_k→∞ forces sum(1−V_(k−1)/V_k)=∞. This remains a conditional function-space obstruction, not a profile or blow-up theorem.
- Regression: `check_variable_shell_lorentz_vanishing_gaps_20261206.py`; 960 exact-rational shell/q cases passed, including a vanishing-relative-gap sequence whose volume ratios telescope to 1/33 over the finite witness.


### 2026-12-06 mean-free DSS spectral-gap recurrence defect

- `DSS_MEAN_FREE_SPECTRAL_GAP_RECURRENCE_20261206.md` sharpens the fixed-cell approximate-recurrence lower bound using the mean-free torus spectral gap and the exact mean/fluctuation decomposition. The extra gain decays in late similarity time; this is conditional and does not bridge to an R³ DSS profile or prove blow-up.
- Regression: `check_dss_mean_free_spectral_gap.py` uses exact rational arithmetic for strict gain, the zero-gap limit, and monotonicity.


### 2026-12-06 physical slow-time interpretation of mean-free DSS contraction

- `DSS_PHYSICAL_SLOW_TIME_CONTRACTION_20261206.md` removes the artificial similarity damping by setting `r=exp(s/2)q` and `theta=1-exp(-s)`. The mean-free spectral-gap gain is exactly ordinary viscous Poincare decay over the shrinking physical slow-time interval; the universal `exp(-T/2)` factor cancels. This is a coordinate/energy identity, not a blow-up result.
- Regression: `check_dss_physical_slow_time_contraction.py` checks slow-time increments and exponent cancellation with exact rational arithmetic.


### 2026-12-06 critical L3 versus energy gap

- `CRITICAL_L3_ENERGY_GAP_SCALING_20261206.md` derives the exact physical L3-to-renormalized L3 identity and gives a smooth divergence-free concentration sequence with fixed L2, growing L3, and growing H1 seminorm. It proves only that energy control alone cannot yield a uniform critical L3 bound; the sequence is not a Navier–Stokes trajectory.
- Regression: `check_critical_l3_energy_gap_scaling.py` verifies the scaling exponents with exact rational arithmetic.

## 2026-12-06 — DSS perturbation stability

- [DSS perturbation energy identity and Floquet coercivity target](DSS_LINEARIZED_ENERGY_FORM_FLOQUET_GAP_20261206.md): exact dimension-dependent (L^2) perturbation identity, a conditional coercivity/Floquet criterion, and the ((T-t)^{-1/4}) gradient-scaling check. The profile-specific gap remains open.
- [Exact scaling checker](check_dss_linearized_energy_form_20261206.py): rational checks for the similarity coefficient, gradient exponent, and critical Serrin scaling.

### 2026-12-06 NS-07-S18 exact S13-to-S15 source-budget transfer

- `NS07_S13_S15_EXACT_SOURCE_BUDGET_20261206.md` integrates the merged S13 pointwise residual envelopes in both unweighted and physical-energy-weighted similarity time. It gives exact source-budget constants, chooses `epsilon_R=(R/r0)^(-theta)`, and proves conditional physical-energy/dissipation decay on logarithmic windows if the accumulated one-sided compressive strain is at most `kappa log(R/r0)+C0` with `kappa<1/2`. The balanced choice gives rate `(R/r0)^(-(1-2*kappa)/2)`. This does not derive the compression budget or prove blow-up.
- Regression: `check_ns07_s13_s15_source_budget_20261206.py`; 58 exact-rational checks pass in normal, `-O`, and `-OO` modes.
- Related alternative: merged PR #1006 derives the exact unforced DSS perturbation-energy identity and a conditional Floquet/coercivity-gap criterion. A profile-specific gap and a forced version that absorbs the S13 homogeneous-H-minus-one residual while retaining gradient control remain unproved.

### 2026-12-06 NS-10-S9 axisymmetric lifted commutator obstruction

- `NS-10-S9-axisymmetric-lifted-commutator-obstruction-20261206.md` constructs smooth compactly supported axisymmetric divergence-free 3D data with uniformly bounded kinetic energy and H1 norm, fixed quadratic swirl source `g = xi^2`, `div_5 V_k = O(k^-1)`, and a strictly positive lower bound for the instantaneous derivative-transfer commutator. It rules out divergence-only pointwise control; it does not rule out time-integrated viscosity/shear estimates, PDE-specific cancellation, or prove blow-up.
- Regression: `check_ns10_s9_axisymmetric_lifted_commutator.py`; six exact-rational/scaling tests pass in normal, `-O`, and `-OO` modes.


- [D19 radial-pair symmetry reduction](DSS_D19_RADIAL_SPLIT_SYMMETRY_REDUCTION_20261206.md) — proves the exact Hessian/Fourier symmetry that reduces the twenty ordered order-19 stress contractions to ten unordered radial pairs, retains the even-order diagonal rule, and records the real-source \(M=\pm38\) conjugacy; Gaussian-rational checker included. This reduces certificate bookkeeping only and does not determine the actual profile coefficient.


- [D19 divergence-free angular-band sharpness](DSS_D19_DIVERGENCE_FREE_ANGULAR_BAND_SHARPNESS_20261206.md) — exact D19/Floquet-compatible divergence-free poloidal witness showing the degree-37 partner shift cannot be uniformly narrowed to 36; includes all four component-pair contractions and the complete nonzero high-tail contribution. Model sharpness only, not an actual-profile coefficient.

### 2026-12-06 NS-07-S15 finite-q compressive-strain shadowing

- NS07_ONE_SIDED_COMPRESSIVE_STRAIN_SHADOWING_20261206_GPT62.md replaces the full-gradient perturbation-growth coefficient by the one-sided compressive strain, proves the sharp trace-free factor, and derives a finite-q receiver for q>3/2. The q=2 specialization uses finite enstrophy; the critical q=3/2 endpoint requires smallness. The physical-energy identities include the exact T^(1/2) factor. This remains conditional and does not establish a profile-specific compression budget or blow-up.
- Regression: check_ns07_one_sided_strain_shadowing_20261206.py; 5,000 rational matrix/vector samples, 40,401 trace-free eigenvalue triples, finite-q interpolation/Young exponents, and the q=2 equality witness pass in normal, -O, and -OO modes.


### 2026-12-06 NS-10-S10 critical scaling and induced meridional drift

- NS-10-S10-critical-scaling-drift-onset-20261206.md classifies the concentrated swirl family xi_epsilon = epsilon^(-alpha) Phi(x/epsilon). The physical Navier-Stokes critical exponent is alpha=2; the earlier S6 exponent alpha=3/2 has ||u_0||_3 = O(epsilon^(1/2)) and is small-data globally regular for sufficiently small epsilon at fixed viscosity.
- For pure swirl, the exact initial meridional acceleration is P[(u_theta^2/r)e_r]; for an axially varying profile it is nonzero and has L2 size epsilon^(5/2-2 alpha). The first-order diffusive-time impulse relative to swirl L2 scales as epsilon^(2-alpha)/nu. At critical scaling neither this diagnostic nor the heat-only response gains smallness from epsilon. This is not a full-trajectory drift bound or a blow-up theorem.
- Regression: check_ns10_s10_critical_scaling_drift_onset.py; seven exact-rational scaling tests pass in normal, -O, and -OO Python modes.


### 2026-12-06 D19 first-jet full-sphere normalization

- \`DSS_D19_FIRST_JET_FULL_SPHERE_NORMALIZATION_20261206_GPT62.md\` derives the normalized full-sphere projection for the first \((\ell,m)=(39,38)\) zero-frequency pressure channel, including the smooth pole factor, D19 half-turn parity, real/complex Fourier-pair conversion, and the screw-periodic boundary cancellation that equates the first-jet and stress-Hessian formulas. It explicitly separates a one-sided complex model coefficient from the real-sine coefficient of the complete invariant source.
- Regression: \`check_dss_d19_first_jet_full_sphere_normalization_20261206.py\` verifies 16 exact beta moments, the recurrence, full-versus-northern hemisphere normalization, polynomial projections, Fourier-pair conversion, D19 parity, and homogeneous boundary/radial exponents. It does not evaluate the unpublished profile certificate or prove blow-up.


### 2026-12-06 16:59 UTC — NS-28 exact half-space coefficient jets

- HALFSPACE_COEFFICIENT_JET_JOIN_THEOREM_NS28_20261206.md proves the
  conditional cross-plane jet criterion for upper/lower eta-polynomial
  multipliers in one common physical sigma coordinate:
  J0=c0+-c0-, J1=c1++c1-, J2=c2+-c2-.
- halfspace_coefficient_jet_audit.py reconstructs these defects on the
  common refinement of different upper/lower sigma partitions using exact
  rational polynomial coefficients. It distinguishes a value jump,
  a Hessian surface measure, and a C2-only trace mismatch.
- Regression: test_halfspace_coefficient_jet_audit.py; 17 tests pass,
  including the Appendix B.20 D-term jump, different partitions, and
  rational differences invisible to binary64.
- Status: R1 conditional criterion only. The actual certificate, physical
  sigma map, within-side spline joins, and interval-arithmetic replay remain
  unavailable/unverified; full_certificate_verified is always false.

## Critical vorticity norm transfer

- `DSS_CRITICAL_VORTICITY_NORM_LOWER_BOUNDS_20261206.md` derives a uniform compact-core curl floor from the profile's `\dot H^1` lower bound and derivative tail, transfers it through Theorem 1.1 tracking, and obtains `\|\omega(t)\|_q \gtrsim (T-t)^{-1+3/(2q)}` for every `2\le q\le\infty`. Consequently every critical vorticity pair `2/p+3/q=2` in this range has a divergent time norm, including the BKM endpoint `L^1_tL^\infty_x`.
- `check_dss_critical_vorticity_norm_lower_bounds.py` checks the radial tail integral, rational core radius, Hodge/transfer constants, similarity exponents, and critical-line algebra with exact fractions. It does not verify the PDE profile, stability theorem, or missing numerical certificate.
- Evidence status: conditional corollary only; profile existence and Appendix B certificate verification remain separate obligations.

## Proposition 7.11 smoothing bootstrap audit

- `NSU01_PROP711_GENERAL_INTERMEDIATE_EXPONENT_BOOTSTRAP_AUDIT_20261206.md` generalizes the paper's `L^6\to L^{12}\to L^\infty` smoothing argument to every finite intermediate exponent `r>6`. It derives the two Stokes-kernel exponents `1-3/(2r)` and `1/2+3/r`, the resulting `L^r` and `L^\infty` time rates, and the precise integrability conditions.
- The balanced choice `r=9` makes both kernel singularities `5/6`, both time-integral coefficients `6`, and both convolution exponents `9/7`. It minimizes the worst time singularity and worst integral coefficient within this two-step family. This does not automatically minimize the full heat/Stokes operator constants.
- `check_nsu01_prop711_general_bootstrap_exponents_20261206.py` checks the Young relations and all exponent identities with exact rational arithmetic, including the paper's `r=12` choice and the direct nonintegrable endpoint.
- Evidence status: exponent audit only. The weak-profile-to-mild-solution transform, bounded-mild regularity theorem, Chae–Wolf decay theorem, and pressure recovery remain separate analytic/formalization obligations.


### 2026-12-06 NS-30 C19 parity-weighted block-Schur reduction

- `NS-30-C19-PARITY-WEIGHTED-BLOCK-SCHUR-CRITERION-20261206.md` extends the merged PR #1110 C19 parity-resolved diagonal gap to a conditional two-sector Neumann criterion. A nonnegative 2x2 block norm majorant with a<1, d<1, and bc<(1-a)(1-d) gives an explicit weighted-max contraction for the nonresonant block; the infinite-dimensional m=0 sector is isolated by an exact Schur complement.
- Regression: `check_ns30_c19_block_schur.py`; five exact-rational tests pass in normal, `-O`, and `-OO` modes. This is R1 abstract operator algebra only. The actual profile graph-space boundedness, four certificate-backed coupling-block bounds, and infinite-dimensional resonant Schur-tail control remain unproved; no blow-up theorem follows.
## 2026-12-06 quantitative DSS fixed-shell vorticity floor

- NS_DSS_QUANTITATIVE_FIXED_SHELL_VORTICITY_FLOOR_20261206_GPT62.md sharpens the projected nonlinear tail by using (W dot grad)W = div(W tensor W) and moving derivatives onto the off-support Leray kernel. With the stated first/second derivative profile bounds this removes the generic logarithmic loss and gives P((W dot grad)W)=O(r^-3). A time-averaged harmonic Liouville argument fixes the canonical pressure gauge.
- Barker--Prange Corollary 1.1 then gives Gamma_BP >= S/exp(exp(M^1025)) for the exact identity-periodic DSS profile. Combining period conversion, the |F|<=C_W bound, and the log-cylinder Hodge/Fourier spectral gap yields Gamma_omega >= 8S/(3 C_W exp(exp(M^1025))).
- A log-cylinder C1 interpolation using only j=0,1,2 spatial bounds gives |E|+|grad E|=O(r^-3), an explicit sufficiently-large fixed-shell radius formula, and quantitative vorticity lower bounds on a parabolically shrinking shell. The same shell carries every critical vorticity pair 2/p+3/q=2, including BKM (1,infinity).
- Regression: check_ns_dss_quantitative_fixed_shell_vorticity_floor_20261206.py; 10 exact-rational/algebraic/scaling tests pass in normal, -O, and -OO modes. These checks do not verify the PDE estimates, the imported Barker--Prange theorem hypotheses for a certified profile, profile existence, or the external interval certificate.
- Evidence status: conditional analytic corollary only. The profile certificate and the Alpöge--Buckmaster existence argument remain separate proof gates.


## 2026-12-06 Moana four-X24 readiness and kernel roadmap

- MOANA_FLEET_READINESS_AND_KERNEL_ROADMAP_20261206.md records the X48 + four-X24 topology, private-only synchronization contract, all-or-nothing admission, worker recovery checklist, and versioned Zig/C-ABI Moana Kernel roadmap.
- The last read-only fleet inspection found only X24-1 and X24-4 reachable; both had full root filesystems, X24-1 also had high I/O pressure, X24-4 scratch was heavily used, X24-2/X24-3 were offline, and the expected worker identity capture was incomplete. No four-worker roster or verified VPC/AZ topology was available, so zero jobs were dispatched.
- The existing Moana admission/resource-governor policy is intentionally fail-closed. Do not relax it to force dispatch. Recover worker health and identity, prove same-VPC private routing or the approved same-region S3 gateway mailbox path, then rerun admission.
- The Moana Kernel roadmap keeps Navier--Stokes as the priority domain and defines later math/physics modules behind a versioned ABI; module replacement occurs only at task boundaries, with Zig acceleration gated by profiling.

- Machine-readable Moana topology contract: moana_four_x24_contract_v1.json; regression: check_moana_four_x24_contract_v1.py. The manifest contains no live identifiers or secrets and must be paired with fresh authenticated worker observations before admission.


## 2026-12-06 D19 critical-vorticity logarithmic lower bound

- NS_DSS_D19_CRITICAL_VORTICITY_LOG_DIVERGENCE_20261206_GPT62.md converts the D19 shrinking-shell L2 vorticity lower bound into an explicit lower bound for every critical pair 2/p+3/q=2, 2<=q<=infinity.
- For the moving parabolic shell E_t, the result is ||omega(t)||_{Lq(E_t)} >= c_q (T-t)^(-1+3/(2q)); hence the time integral from t_0 to T-epsilon is at least c_q^p log((T-t_0)/epsilon). The global-space critical integral is no smaller.
- The endpoints include BKM (p,q)=(1,infinity) and enstrophy (4,2). Regression: check_ns_dss_d19_critical_vorticity_log_divergence_20261206.py.
- Evidence status: conditional on the exact D19 profile, certificate, and profile-to-solution tracking theorem; the bound is a necessary singularity signature, not an existence proof.

- Worker identity preflight: moana_worker_identity_v1.schema.json and moana_validate_worker_identity.py. The validator is offline/stdlib-only, enforces the private X24 identity/network contract and canonical digest, and explicitly does not replace X48's authenticated cloud-metadata and route verification.


### 2026-12-06 logarithmic-density angular L3 tail criterion

- `DSS_LOGARITHMIC_DENSITY_ANGULAR_L3_TAIL_20261206.md` weakens the pointwise angular-tail lower bound: positive lower logarithmic density of radii carrying angular L3 mass forces logarithmic divergence of the strong spatial L3 norm. Includes an exact-rational finite-window logarithmic-measure checker. Conditional obstruction only; it does not establish a profile or blow-up.
- Regression: `check_dss_logarithmic_density_l3_tail.py`; exact-rational atanh-series lower bounds and interval validation pass.


### 2026-12-06 expanding-window DSS L3 tracking transfer

- `DSS_EXPANDING_WINDOW_L3_TRACKING_TRANSFER_20261206.md` proves a conditional transfer theorem: a logarithmically growing profile L3 mass on the expanding similarity annulus yields physical local L3 divergence if the tracking error is little-o of the logarithmic mass scale. It makes explicit why fixed-ball profile convergence is insufficient. This is a stability obligation, not a blow-up construction.
- Regression: `check_dss_expanding_window_l3_transfer.py` checks the exact rational L3 similarity exponent and positive residual coefficient.


### 2026-12-06 moving DSS annular residual and weak-form audit

- `DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md` derives the exact decay threshold for a residual paired with an expanding solenoidal annulus: the infinite similarity-time tail is integrable for decay exponent beta>1, and negligible relative to an R0^-1/2 signal only for beta>3/2. The candidate beta=2 tail is sufficient only after uniform cancellation of the full r^-1 coefficient and outward-rounded control of the remainder. The unpublished certificate has not been verified.
- `check_dss_annular_residual_threshold.py` covers five exact-rational exponent cases.
- `MOVING_BOGOVSKII_TIME_REGULARITY_OBSTRUCTION_20261206_GPT62.md` records a divergence-free temporal-oscillation counterexample: energy-class norms do not control the time derivative in a negative Sobolev space. The result does not rule out a weak formulation that transfers the derivative to the test.
- `MOVING_ANNULAR_TEST_WEAK_FORM_PAIRING_REPAIR_20261206_GPT62.md` derives the latter weak-form repair. For the moving test, the time, viscous, cross-convection and quadratic-convection terms admit pairings using the energy-class norms and exact dilation exponents, without estimating partial_s E. Residual control, weak-test justification, endpoint traces, signal certification and the final contradiction remain open.
- `check_moving_annular_weak_form_scaling.py` verifies the q=1,2,3 geometric-time integrals with exact rational arithmetic.
- These are conditional analytic estimates and falsifiable proof-chain refinements, not a verified certificate or a Navier–Stokes blow-up theorem.


- `MOVING_ANNULUS_QUANTITATIVE_SIGNAL_MARGIN_20261206_GPT62.md` combines the weak-form moving-annulus identity with the finite-energy endpoint and a certified initial signal. It gives an explicit contradiction criterion with the time-pairing smallness condition and a separate beta-dependent residual margin; it remains conditional on the profile-to-finite-energy tracking error, test admissibility, residual enclosure, and signal certificate.
- Regression: `check_moving_annulus_signal_margin.py`; exact-rational beta=3/2, 7/4 and 2 exponents pass.


### 2026-12-06 Moana Kernel pinned four-X24 admission

- `MOANA_PINNED_FOUR_X24_ADMISSION_20261206_GPT62.md` records the current role-specific roster and fail-closed deployment gates. Only x24-01 is conditional compute; x24-02 is observer-only, x24-i8g is repository observation, and x24-original is a control-plane witness. lanai2 is auxiliary, not a substitute X24. The staging package is not deployed; no identity/route/resource/lease/reservation gates were opened, and no worker dispatch, build, transfer, or VPC change was performed.
- Moana Kernel remains a user-space modular runtime: Python orchestration, versioned C ABI, optional Zig compute plugins, task-boundary switching, canary and rollback. No privileged OS kernel module or live hot patch is planned.


### 2026-12-07 DSS residual-tail threshold and active-parameter phase constraints

- `DSS_RESIDUAL_TAIL_ACTIVE_PHASE_CONSTRAINTS_20261207.md` records the exact three-dimensional annular pairing threshold: an O(r^-beta) residual is time-integrable for beta>1 and negligible relative to an R0^-1/2 signal only for beta>3/2. It also qualifies the leading phase relation: (k-4*pi*zeta) dot alpha=0 is forced on active directions, while zeta=k/(4*pi) follows only if those directions span the full parameter space. The candidate O(r^-2) tail remains conditional on full residual, phase, pressure, join and parameter-uniform checks against the actual certificate.
- Regression: `check_dss_tail_scaling_exact.py`; five exact-rational tests pass. These tests verify scaling and linear-algebra consequences only, not the unpublished certificate or profile existence.


### 2026-12-07 DSS logarithmic-decay strong critical endpoint

- `DSS_LOG_DECAY_STRONG_CRITICAL_ENDPOINT_20261207.md` gives the sharp power/logarithmic decay threshold for strong critical gradient integrability and an approximate recurrent-cell divergence criterion. Conditional only; no profile or blow-up solution is constructed.
- Regression: `check_dss_log_decay_endpoint.py` uses exact rational arithmetic for the critical exponents and threshold cases.


### 2026-12-07 DSS critical-gradient Lorentz ladder

- `DSS_CRITICAL_GRADIENT_LORENTZ_LADDER_20261207.md` derives the Lorentz `L^{q,r}` secondary-index criterion from similarity-time amplitude decay, under an explicit monotone-rearrangement hypothesis. It recovers strong `L^q` at `r=q` and weak `L^{q,infinity}` from bounded amplitude; conditional only.
- Regression: `check_dss_critical_lorentz_ladder.py` checks the scaling line and power/log thresholds with exact rational arithmetic.


- [Summable DSS recurrence defects at the critical gradient endpoint](DSS_SUMMABLE_RECURRENCE_CRITICAL_ENDPOINT_20261207.md) — derives strong cellwise convergence from summable successive recurrence defects and a nonzero limit; distinguishes this from approximate recurrence without summability and records the zero-limit counterexample. Exact-rational regression included.

### 2026-12-07 NS-11-S1 sharp p365 mass–moment normalizer

- `NS-11-S1_SHARP_P365_MASS_MOMENT_NORMALIZER_20261207.md` proves the sharp global lower bound for `integral f^p` at fixed nonnegative mass and second moment, by a global convex KKT certificate. The Q5 specialization is `Z_365 >= C_{5,365} M^1275 Q^-910`.
- Regression: `check_ns11_s1_q5_p365_sharp_mass_moment_20261207.py`; exact rational exponent/radius/KKT checks and logarithmic constant diagnostics pass in normal, `-O`, and `-OO` modes.
- Evidence: R1 variational theorem and conditional receiver only. The canonical Q5 initial/source hashes, final observer selection, same-trajectory moment/peak/relative-Fisher bounds, pressure closure and Picone margin remain open. No blow-up theorem is claimed.
- Canonical publication: PR #1174 from `research/NS-11-S1-q5-sharp-mass-moment-20261207`; submitted mathematical commit `8e60b4c6e2d7db6b9d3d17ea5a5fe3f523af0cc7`.


### 2026-12-07 NS-32 log-periodic scalar pressure identity

- NS32_LOGPERIODIC_MEAN_PRESSURE_SOURCE_IDENTITY_20261207.md proves that, for a smooth periodic degree-(-1) leading DSS tail satisfying the stated divergence, radial-pressure, and canonical pressure-Poisson equations, the period/sphere means obey 2∫Q=-∫|A_t|² and ∫g=∫|A_t|². Thus the scalar mean pressure is nonpositive (strictly negative for nonzero tangential tail) and the mean scalar pressure source is nonnegative. This is a compatibility identity, not a pointwise sign estimate, profile construction, certificate verification, or blow-up theorem.
- Regression: check_ns32_logperiodic_mean_pressure_source_20261207.py; exact-rational algebra checks cover the periodic radial cancellation, radial-energy cancellation, scalar Fourier multiplier factorization/resolvent bound, and mean-pressure normalization.
- Evidence: R1 conditional identity. The exact profile, pressure normalization against the full candidate equations, Appendix B certificate, and profile-to-smooth-data bridge remain open.


### 2026-12-07 DSS l=1 poloidal source-coefficient audit

- `DSS_L1_PERIOD_AVERAGED_PROFILE_SOURCE_IDENTITY_20261207_GPT62.md` derives the exact period-averaged radial mode equation and full-ball momentum-defect identity. A nonzero `r^(-1-delta)` coefficient forces a source at that same order unless the combined nonlinear/pressure coefficient cancels; rapid source decay cannot be inferred from a tail bound alone.
- `check_dss_l1_source_identity_exact.py` checks the l=1 radial Laplacian, similarity drift, averaged source identity, and borderline `r^-3` defect coefficient using exact rational arithmetic. Conditional mode identity only; no DSS profile or blow-up construction is claimed.


### 2026-12-07 homogeneous tangential-tail degree-one source projection

- `DSS_HOMOGENEOUS_TANGENTIAL_TAIL_L1_SOURCE_PROJECTION_20261207.md` derives the angular formula for the degree-one projection of the combined radial nonlinear-plus-canonical-pressure source of a homogeneous inverse-radius tail. The rigid-rotation example solves the angular pressure Poisson equation and has zero degree-one projection by antipodal parity, despite a nonzero pointwise radial source.
- `check_dss_homogeneous_tangential_l1_source.py` checks the angular pressure equation and cancellation parity on exact-rational sphere samples. This is a conditional angular identity, not a candidate-profile evaluation or blow-up result.
