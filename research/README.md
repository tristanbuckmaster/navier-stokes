

### 2026-12-07 degree-minus-one angular solenoidality correction

- `DSS_ANGULAR_SOLENOIDAL_CUBIC_ERRATUM_20261207.md` corrects the spherical divergence constraint for a homogeneous inverse-radius field: div_S B=-a, not zero when the radial component a is nonzero. It derives the corrected pressure mean, integrated energy identity and nonnegative cubic spectral budget; the l=1 equality case fails the full tangential equation. The stationary homogeneous-tail hypothesis is essential and is not automatic for a time-periodic DSS profile.
- Regression: `check_dss_angular_solenoidal_erratum_20261207.py`; exact-rational P1/P2, pressure, cubic-budget and l=1 residual checks. No angular PDE solution, profile certificate or blow-up theorem is claimed.


### 2026-12-07 DSS degree-one pressure Poisson elimination

- `DSS_L1_PRESSURE_POISSON_ELIMINATION_20261207.md` projects the canonical homogeneous pressure Poisson equation onto spherical harmonics and eliminates the explicit pressure solve from the degree-one radial momentum-defect coefficient: `c1 = 3/(8*pi) integral(3 B_r omega + B_T) d omega`. Conditional on a homogeneous `r^-1` leading velocity tail, a homogeneous `r^-2` canonical pressure, and controlled lower-order terms.
- `check_dss_l1_pressure_poisson_elimination.py` verifies the l=1 eigenvalue/sign, pressure-eliminated coefficient algebra, and rotational-tail parity witness with exact rational arithmetic. It does not evaluate the candidate certificate or establish blow-up.


### 2026-12-07 DSS degree-one antipodal parity selection

- `DSS_L1_PARITY_SELECTION_RULE_20261207.md` proves that a homogeneous divergence-free velocity tail with definite antipodal parity has zero leading degree-one radial nonlinear-plus-canonical-pressure source. For a mixed-parity tail, only the even/odd cross interaction can contribute. An explicit divergence-free l=1/l=2 poloidal cross witness has canonical pressure `(18/7)P3` and exact degree-one coefficient `-12/5 e3`, showing the selection rule is sharp.
- `check_dss_l1_parity_selection.py` checks parity signs, spherical-harmonic pressure eigenvalues, and the exact mixed-mode projection with rational arithmetic. It is an angular model, not the candidate certificate or a blow-up proof.


### 2026-12-07 exact mixed-parity witness for the pressure-eliminated l=1 coefficient

- `DSS_L1_PRESSURE_ELIMINATION_MIXED_PARITY_WITNESS_20261207.md` gives an explicit divergence-free l=1/l=2 poloidal cross interaction with `B_r=30 mu-54 mu^3`, canonical pressure `Q=(18/7)P3`, and nonzero degree-one coefficient `c1=-12/5 e3`. It independently evaluates the direct pressure projection and the pressure-eliminated vector formula, obtaining the same result.
- `check_dss_l1_pressure_elimination_witness.py` verifies both expressions, the l=3 pressure equation, and the limiting defect coefficient with exact rational moments. The example is an angular model, not a profile solution or blow-up proof.


### 2026-12-07 orthogonal averaging for relative-periodic DSS degree-one sources

- `DSS_RELATIVE_PERIODIC_ORTHOGONAL_AVERAGING_20261207.md` derives the covariance `c(s+P)=Q c(s)` for the degree-one radial source under a twisted DSS recurrence. For finite-order twists, the full-cycle average is the exact orthogonal projector onto `Fix(Q)`; for a finite symmetry group, the Reynolds operator projects onto its common invariant subspace. This generalizes the antipodal parity selection rule to relative-periodic profiles.
- `check_dss_relative_periodic_orthogonal_average.py` verifies a quarter-turn axis projector and a Klein-four group with zero invariant vectors using exact rational matrices. This is a symmetry reduction of an averaged coefficient, not a profile construction or blow-up proof.


### 2026-12-07 mean-ergodic projection for arbitrary orthogonal DSS twists

- `DSS_RELATIVE_PERIODIC_MEAN_ERGODIC_PROJECTION_20261207.md` extends finite-order relative-DSS averaging to arbitrary orthogonal twists. The Cesàro mean of `Q^k` converges to the orthogonal projector onto `Fix(Q)`, including irrational-angle rotations; an exact rational infinite-order rotation example and a no-fixed-vector case are included.
- `check_dss_relative_periodic_mean_ergodic.py` verifies the projector limit with exact rational matrices and a certified transverse-error bound. This controls only the long-cycle averaged l=1 source, not instantaneous or higher-mode terms.


### 2026-12-07 quantitative mixed-parity DSS degree-one defect bound

- `DSS_L1_MIXED_PARITY_DEFECT_BOUND_20261207.md` bounds the leading degree-one source by normalized angular `H1` norms of the even and odd tail sectors: `|c1| <= 24 ||A+||H1 ||A-||H1`. The bound follows from the pressure-eliminated formula and bilinear angular acceleration; it can screen certificate evaluations when one parity sector is small.
- `check_dss_l1_mixed_parity_defect_bound.py` verifies the exact bilinear scaling of the nonzero l=1/l=2 witness. The bound is conditional and does not control viscosity or lower-order remainders.


### 2026-12-07 Landau pressure-sign and force-flux audit

- DSS_LANDAU_PRESSURE_SIGN_AND_FORCE_FLUX_AUDIT_20261207.md derives the pressure sign from Šverák's intrinsic stationary sphere equations and checks the full Landau force flux at A=2. It identifies an apparent sign conflict between the printed pressure formula in Korolev–Šverák (2011) Eq. (3.1) and the stated PDE/force conventions; no author-issued erratum is asserted.
- check_landau_pressure_sign_and_flux_A2.py uses exact rational Laurent integration with a formal log(3) coefficient to verify the pressure mean, each stress-flux channel, beta(2), and the opposite-sign radial residual. This is a normalization audit, not a blow-up result.

### 2026-12-07 NS-42 all-degree radial pressure resolvent

- `NS-42_ALL_DEGREE_RADIAL_PRESSURE_RESOLVENT_20261207.md` factors the homogeneous pressure denominator as `(delta+1-ell)(delta+ell+2)`, identifies the complete nonnegative resonance ladder `delta=ell-1`, and proves a uniform two-angular-derivative `H^s(S2) -> H^(s+2)(S2)` estimate on compact radial-exponent sets separated from that ladder. At resonance it gives the exact logarithmic particular solution.
- Regression: `check_ns41_all_degree_radial_pressure_resolvent.py`; exact-rational factorization, resonance, low/high spectral split and logarithmic coefficient checks.
- Evidence: R1 conditional scalar/spectral theorem. The actual nonlinear pressure coefficients, global harmonic pressure, core matching, DSS profile and smooth-data blow-up remain unproved.

### 2026-12-07 NS-45 higher resonant solenoidal cross-stress

- `NS-45_HIGHER_RESONANT_SOLENOIDAL_CROSS_STRESS_20261207.md` gives an exact divergence-free degree -1/-2 exterior velocity pair whose cross-stress excites the degree-two pressure resonance at `delta=1`, with nonzero quadrupole coefficient `h2=-20/3` and resonant pressure `-(4/3) r^-3 log(r) P2(z/r)`.
- `test_ns45_quadrupole_resonance.py` checks the double-divergence cross-stress and quadrupole decomposition at exact rational points; normal, `-O`, and `-OO` runs pass.
- Evidence: R1 model calculation. This disproves automatic cancellation for arbitrary solenoidal leading/subleading tails, not the candidate DSS construction; the actual profile coefficient and core matching remain open.

### 2026-12-07 NS-47 all-degree solenoidal resonance family

- `NS-47_GENERAL_SOLENOIDAL_PRESSURE_RESONANCE_FAMILY_20261207.md` constructs, for every `ell >= 2`, divergence-free homogeneous tails of degrees -1 and -ell whose cross-stress excites the exact pressure resonance `delta=ell-1`. The degree-ell source coefficient is `h_ell=-2 ell(ell-1)(2ell+1)/(2ell-1)`, and the forced logarithmic pressure coefficient is `-2 ell(ell-1)/(2ell-1)`.
- `test_ns47_general_resonance_family.py` verifies the Legendre-polynomial identity, two-mode decomposition, and exact projection coefficient for `ell=2,...,14` with rational arithmetic.
- Evidence: R1 exterior model family. It proves solenoidality alone does not eliminate the higher resonance ladder; actual DSS profile coefficients, core matching and blow-up remain open.
- `NS-48_INDEPENDENT_SOLENOIDAL_SWIRL_THREE_MODE_RESONANCES_20261207.md`: an independent solenoidal swirl family excites the `ell` resonance and its `ell-2, ell+2` companion pressure modes with exact rational coefficients; model-only.


### 2026-12-07 NS-33 exact X48/four-X24 brokered role contract

Historical hypothetical four-compute contract. This schema is not a live role allocation: current checked-in pinned-role policy distinguishes one conditional compute role and three observer/repository/witness roles, and any revised physical allocation still requires authenticated identities, routes and fenced leases.

- `moana/fleet/brokered_admission.py` pins the exact four logical worker IDs and their research roles, requires explicit X24/ARM64/compute-enabled declarations, and forbids compute on the X48 hub. It caps each worker at four CPU slots and the aggregate fleet at twelve slots, with one task per worker.
- The brokered transport remains metadata/preflight only: `dispatch_permitted=false`, `max_active_jobs=0`, and no host-to-host or public fallback. This is fail-closed schema hardening, not live enrollment, route attestation, lease, deployment, or dispatch.
- Regression: `python3 -m unittest moana.tests.test_brokered_admission -v`; 17 tests pass.


### 2026-12-07 NS-50 global pressure dipole and finite-energy matching

- `NS-50_GLOBAL_FINITE_ENERGY_PRESSURE_DIPOLE_MATCHING_20261207.md` combines the global l=1 radial Green formula, stress-flux representation, and the finite-energy radial-cutoff theorem. It identifies the global pressure dipole as a core-plus-tail moment, then proves that this moment vanishes for L1 stress when the degree-one source moment is radially integrable.
- Any nonzero DSS profile-core moment must be canceled by the exterior transition in a finite-energy gluing. The required exterior weighted-source budget is at least the absolute partial profile moment, up to matching error.
- Regression: `python3 research/test_ns50_global_finite_energy_pressure_dipole.py -v`; seven exact-rational checks pass. Conditional necessary matching result; no actual gluing or blow-up theorem.


### 2026-12-07 NS-51 finite-energy stress quadrupole

- `NS-51_FINITE_ENERGY_PRESSURE_QUADRUPOLE_20261207.md` expands the Newtonian pressure kernel for compactly supported stress and proves that the first possible far-field term is the degree-two quadrupole `3 omega^T S° omega/(4 pi r^3)`, where `S=int(u tensor u)`. The isotropic part cancels; the coefficient is fixed by anisotropic integrated kinetic stress.
- Regression: `python3 research/test_ns51_finite_energy_pressure_quadrupole.py -v`; four exact-rational tensor checks pass. The O(r^-4) remainder is claimed only for compactly supported stress (or future stronger weighted-tail hypotheses), not arbitrary L1 stress.


### 2026-12-07 quantitative finite-cycle relative-periodic DSS averaging

- `DSS_RELATIVE_PERIODIC_QUANTITATIVE_CESARO_BOUND_20261207.md` gives a sharp finite-cycle transverse averaging bound in terms of the twist angle, retaining the invariant-axis and instantaneous defects explicitly.
- `check_dss_relative_periodic_quantitative_cesaro.py` verifies the rational rotation projector and the exact Frobenius Cesàro bound for 1–100 periods. This is a conditional symmetry estimate, not a profile construction or blow-up proof.


### 2026-12-07 NS-52 energy bound for the pressure quadrupole

- `NS-52_ENERGY_BOUND_PRESSURE_QUADRUPOLE_20261207.md` proves the sharp PSD stress inequality `|3 omega^T S omega-tr(S)| <= 2 tr(S)=4E`. Combined with NS-51, the compact-stress leading pressure quadrupole is bounded by `E/(pi r^3)`. The coefficient is therefore uniform along energy-bounded trajectories wherever the multipole expansion is valid.
- Regression: `python3 research/test_ns52_energy_bound_pressure_quadrupole.py -v`; four exact-rational tests pass. The bound does not control local pressure gradients or vortex stretching; the compact-support far-field remainder is not generalized to arbitrary positive-time solutions.


### 2026-12-07 NS-53 energy-controlled pressure-quadrupole gradient

- `NS-53_PRESSURE_QUADRUPOLE_GRADIENT_ENERGY_BOUND_20261207.md` proves the sharp far-field estimates `|p2|<=E/(pi r^3)` and `|grad p2|<=3E/(pi r^4)` from positive-semidefinite integrated stress. For compact support, the differentiated remainder is `O(R||T||1/r^5)`.
- Regression: `python3 research/test_ns53_pressure_quadrupole_gradient_energy_bound.py -v`; four exact-rational checks pass. This controls only the far-field quadrupole, not pressure gradients in the singular core or vortex stretching.


### 2026-12-07 NS-54 noncompact weighted-tail pressure quadrupole

- `NS-54_NONCOMPACT_WEIGHTED_PRESSURE_QUADRUPOLE_20261207.md` extends the compact-stress quadrupole expansion to smooth noncompact stress satisfying explicit weighted C2 decay. The near-singular Newtonian kernel is handled by subtracting constant and linear Taylor terms, which cancel by spherical parity; the quadratic remainder is `O(r^-4-epsilon)`.
- Regression: `python3 research/test_ns54_noncompact_weighted_pressure_quadrupole.py -v`; five exact-rational tail and scaling checks pass. The hypotheses are stronger than finite energy alone and are not claimed for arbitrary positive-time NS.


### 2026-12-07 NS-56 axisymmetric toroidal resonance functional

- `NS-56_AXISYMMETRIC_TOROIDAL_RESONANCE_FUNCTIONAL_20261207.md` derives the exact degree-ell pressure-resonance functional for a general axisymmetric toroidal correction to an inverse-radius swirl tail. Only the P_ell and P_(ell-2) Legendre coefficients contribute; the necessary-and-sufficient cancellation relation is f_ell=((2ell+1)/(2ell-3))f_(ell-2). It also gives the sharp L2(-1,1) operator norm and recovers the NS-46/NS-47 model families.
- Regression: `test_ns56_axisymmetric_resonance_functional.py`; exact-rational checks for ell=2,...,24 pass in normal, `-O`, and `-OO` modes. This is a one-channel conditional tail result; the actual candidate coefficients, other pressure-source channels, global pressure/core matching, finite-energy gluing and blow-up remain unproved.

### 2026-12-07 fractional and rational-twist DSS pressure resolvent refinements

- `NS-57_FRACTIONAL_UNITARY_FLOQUET_ANGULAR_GAIN_20261207.md` proves the sharp scalar derivative-resolvent gain `H^s -> H^(s+theta)` for every `0<=theta<=1` under unitary angular monodromy that fixes constants pointwise. The explicit constant is `max((1+omega_1^2)^(-1/2), 3^(theta/2-1))`. It also records the necessary constant-mode hypothesis and an exact counterexample when that hypothesis is dropped. Merged in PR #1342 (R1 theorem, R2 exact-rational regression).
- `NS-58_RATIONAL_ROTATION_FLOQUET_GAP_20261207.md` shows that a rational rotation by `2 pi p/q` has every nonzero Floquet frequency bounded below by `omega_1/q`, after compatibility removes all exact invariant modes. Combining this gap with NS-57 restores the full one-derivative angular gain for the pressure value resolvent `Q`, with constant at most `q C_1/omega_1`. The nonlinear source compatibility on every invariant angular mode remains open (R1 conditional theorem, R2 exact-rational regression).
- `NS-59_IRRATIONAL_ROTATION_SMALL_DIVISOR_CRITERION_20261207.md` gives an exact necessary-and-sufficient small-divisor criterion for the scalar pressure-value resolvent under irrational rotational monodromy. Dirichlet approximation rules out every positive angular gain; zero-loss `H^s -> H^s` boundedness holds exactly for badly-approximable rotation numbers. The golden-ratio example is badly approximable, while Liouville rotations can require arbitrarily large finite negative losses. Nonlinear source and candidate-profile consequences remain open.
- `NS-61_AXISYMMETRIC_RATIONAL_RESONANCE_COMPATIBILITY_20261207.md` combines the NS-56 toroidal cross-stress functional with rational-twist invariant-mode compatibility under a shared-angular-profile ansatz: the same `F` is reused for every radial resonance index. The cancellation recurrence has even/odd coefficients growing linearly in degree; Legendre Parseval forces `F=0` in `L2`. This does not apply to independent shell profiles `F_l`, whose fixed-shell compatibility kernels are infinite-dimensional (see NS-64).


### NS-12-S1 — two-sample Moana resource stability gate

- Adds a pure planning wrapper requiring two fresh, independent and individually admissible resource snapshots for all four pinned X24 workers. Stable identity/route/scratch/ABI/kernel bindings must match; telemetry snapshot digests must differ; any worker failure rejects the whole plan.
- Validation: `python3 -B -W error -m unittest discover -s research -p 'test_moana_stability.py' -v`. The wrapper performs no cryptographic verification, scheduler lease acquisition, network transfer or dispatch.
- `NS-62_TOROIDAL_PARITY_RESONANCE_SELECTION_20261207.md` proves that parity-matched homogeneous toroidal correction-correction interactions have zero projection onto their own radial-resonant pressure harmonic, while the exceptional degree -1 background/correction channel remains resonant. The checker uses exact-rational Legendre polynomials. This branch also hardens the NS-57/58/59/61 regression checkers to use explicit runtime checks rather than Python `assert`, so normal, `-O`, and `-OO` modes execute the same validations.
- `NS-63_GENERAL_TOROIDAL_RESONANCE_FUNCTIONAL_20261207.md` derives the exact two-Legendre-coefficient formula for every axisymmetric toroidal cross-stress radial resonance. It recovers NS-56, subsumes the NS-62 parity selection rule, and exposes the only two angular product coefficients that can participate in mixed-parity cancellation.
- `NS-64_RADIAL_PROFILE_RESONANCE_SCOPE_20261207.md` clarifies the scope of NS-61. The Parseval obstruction requires one shared angular profile across all radial resonance indices; an independently chosen profile at each shell has only one two-coefficient constraint and an infinite-dimensional smooth kernel. Explicit nonzero polynomial witnesses are provided.
- `NS-65_TOROIDAL_RESONANCE_COMPATIBLE_FIELD_20261207.md` gives a nonzero divergence-free exterior toroidal field `u=a r^-2 + a P3(z/r)r^-3` for which all three quadratic stress channels (base/base, base/correction, correction/correction) have zero radial-resonant pressure projection. It constructs the exact finite power-law pressure for every nonresonant harmonic. This is a pressure-Poisson compatibility witness, not a solution of the Navier–Stokes momentum equation.
- `NS-66_TOROIDAL_MOMENTUM_RESIDUAL_AUDIT_20261207.md` audits the NS-65 resonance-compatible test field against the full momentum equation. Its vector Laplacian is nonzero in the azimuthal direction, while pure-swirl convection and axisymmetric pressure have no azimuthal component; it is therefore not a steady unforced NS solution. Its energy also diverges at the origin and infinity. This explicitly prevents treating pressure compatibility as a blow-up construction.

### 2026-12-07 NS-07-S24 exact integrated energy envelope for a DSS inner tail

- NS-07-S24_EXACT_DSS_INNER_TAIL_ENERGY_ENVELOPE_20261207.md sharpens the coarse threshold estimate for a nonzero r^-1 A(omega) inner tail with a uniform angular L2 remainder. The exact annular energy floor is ||A||_2^2 integral_b^L (1-(rc/r)^delta)^2 dr, with rc=(C/||A||_2)^(1/delta) and b=max(R0,rc). It gives explicit formulas for delta=1/2, delta=1, and delta=2, a monotone inverse energy-budget radius, and the phasewise physical similarity cap.
- The exact envelope is sharp even for an annular solenoidal model when A is tangential and surface-divergence-free. The rational cubic corollary is ||A||_2^2 min(1,delta)^2 (L-b)^3/(3L^2).
- Twelve tests pass in normal, -O, and -OO modes. Evidence R1 with exact-rational regression only; no independent R2 review is claimed. The transition PDE, actual profile tail, stable-manifold persistence, and blow-up remain open.

### NS-60-S1 — divergence-free cancellation at the critical momentum-flux endpoint

- Corrects the homogeneous DSS momentum-flux endpoint: for divergence-free E=r^(-1-delta)B, the vector angular mean obeys b=(2-delta)c for delta != 2, while b=0 is forced at delta=2. Thus the sharp unconditional threshold for convergence of the exterior tail remainder among delta>0 is delta >= 2, not strictly delta > 2. The full-ball defect can still retain a nonzero smooth-core constant at delta=2.
- Adds the exact nonhomogeneous radial degree-one moment identity and an optimization-safe exact-rational regression for the endpoint, subcritical witness, supercritical convergence, and energy-class compatibility.
- Validation: python3 -B -W error -m unittest research.test_ns60_s1_divergence_free_endpoint -v in normal, -O, and -OO modes. This remains a conditional homogeneous-tail result; it does not establish an actual DSS profile or blow-up.


### 2026-12-07 NS-69 exact unitary-Floquet gap profile

- NS-69 derives the exact degreewise pressure-value resolvent norm for arbitrary unitary monodromy. Boundedness is equivalent to the degreewise gap condition sup_l (1+l)^(sigma-1)/delta_l < infinity.
- The theorem recovers periodic, rational-rotation and irrational-rotation cases, and explicitly handles nontrivial degree-zero phases.
- Regression: test_ns69_unitary_monodromy_gap_profile.py uses exact rational arithmetic for modewise bounds, sharpness, rational rotations and the degree-zero counterexample. This is an abstract scalar resolvent theorem, not a profile or blow-up construction.

### 2026-12-07 NS-67 solenoidal sharpness of energy-only pressure quadrupole bounds

- `NS-67_DIVFREE_PRESSURE_QUADRUPOLE_SHARPNESS_20261207.md` constructs smooth compactly supported divergence-free oscillatory streamfunction fields whose fixed-energy integrated stresses converge to a rank-one PSD tensor. It proves the NS-52 pressure coefficient and NS-53 gradient coefficient are sharp suprema even in the smooth compactly supported solenoidal class; rank-one equality is not attained by a nonzero such field.
- Regression: `python3 -B -W error research.test_ns67_divfree_pressure_quadrupole_sharpness -v`; five exact-rational algebraic checks cover the normalized stress limit and both sharp coefficients. The checker does not replace the analytic oscillatory integration-by-parts argument.
- This is a kinematic sharpness result, not a Navier–Stokes trajectory or blow-up result. It shows energy, incompressibility, smoothness and compact support alone cannot improve these far-field constants; any improvement must use additional PDE dynamics.


### 2026-12-07 NS-07-S4 profile-equation Bogovskii time-decay closure

- DSS_PROFILE_EQUATION_BOGOVSKII_TIME_DECAY_20261206.md derives the canonical Riesz pressure-gradient tail by a four-region kernel split, then uses the unforced DSS profile equation and moving-scale differentiation to obtain annular derivative O(R^-2 log R) and Bogovskii similarity residual O(R^-3/2 log R).
- The implication is conditional on uniform W=O(r^-1), grad W=O(r^-2), Hessian W=O(r^-3), profile regularity, canonical Riesz pressure, and a uniform core L1 bound for grad(W tensor W). It closes the moving-corrector time-decay implication, not profile existence, transition matching, stable-manifold persistence, finite-energy reconstruction, or blow-up.
- Regression: test_ns07_s4_profile_equation_bogovskii_time_decay.py passes six exact-rational scaling checks in normal, -O, and -OO modes; the original scaling checker passes in normal mode. The checks do not verify the singular-integral proof.

### 2026-12-07 NS-70 log-periodic critical-tail moment obstruction

- `NS-70_LOGPERIODIC_CRITICAL_TAIL_MOMENT_OBSTRUCTION_20261207.md` proves that for an exact log-periodic degree-minus-three solenoidal tail, the exterior momentum defect converges if and only if its degree-one radial moment is constant. It constructs an explicit curl-generated divergence-free log-periodic witness with nonconstant moment and an oscillatory, nonconvergent defect, even though the exterior tail belongs to L2 and L6 with gradient in L2.
- Regression: `python3 -B -W error -m unittest research/test_ns70_logperiodic_critical_tail_moment.py -v`; seven exact-rational Fourier-multiplier and moment tests pass in normal, `-O`, and `-OO` modes. The criterion is an exterior-tail compatibility condition, not a profile or blow-up theorem.

- [Angle-dependent Floquet transverse-tail criterion](DSS_FLOQUET_ANGLE_DEPENDENT_TRANSVERSE_TAIL_20261207_GPT62.md) gives the exact joint criterion for a family of rotational monodromies, including the near-identity scaling threshold; its exact-rational regression is `check_dss_floquet_angle_dependent_tail_20261207.py`. This is conditional symmetry algebra, not a profile or blow-up theorem.
- [General orthogonal-isometry Floquet defect](DSS_GENERAL_ORTHOGONAL_FLOQUET_ISOMETRY_20261207_GPT62.md) extends the moving-subspace criterion from proper rotations to the full O(3) isometry class allowed by the formal profile predicates, including reflections; exact-rational matrix checks are in `check_dss_general_orthogonal_floquet_20261207.py`. It does not establish profile existence or blow-up.

### 2026-12-07 NS-78 Floquet averaging gauge equivalence

- `NS-78_FLOQUET_AVERAGING_GAUGE_EQUIVALENCE_20261207.md` reconciles the unweighted laboratory-frame endpoint defect `(Q-I)F(0)/P` with the weighted co-rotating generator term `Omega*Ftilde_bar`. They arise from distinct averages of the full projected equation; neither may be substituted for the other, and nonlinear/pressure coefficients must be transformed together. R1 exact conditional identity only; no profile or blow-up theorem.

### 2026-12-07 NS-13-S1 p-significant-bit interval reference hardening

- NS-13-S1_PBIT_DYADIC_ROUNDING_20261207.md proves outward p-significant-bit dyadic rounding and midpoint-radius interval containment over exact rationals. It explicitly rejects float/bool endpoints and distinguishes the reference model from Arb's implementation.
- exact_rational_interval.py adds DyadicContext and RationalBall; test_exact_rational_interval.py runs all 34 tests in direct, module, -O and -OO modes. The test-runner guard follows every test class.
- Evidence: R1 reference-arithmetic theorem and regression suite only. The Appendix B certificate remains unavailable; no certificate replay, exact DSS profile, or Navier–Stokes blow-up is established.

### 2026-12-07 NS-07-S25 joint finite-energy/Bogovskii matching window

- `NS-07-S25_JOINT_ENERGY_BOGOVSKII_MATCHING_20261207.md` combines the exact NS-07-S24 tail-energy envelope with the NS-07-S4 moving-cutoff residual. Under uniform phase bounds and a strict margin `a_max^2 * ell < 2 E0`, a fixed physical matching annulus is eventually nonempty and the Bogovskii correction tends to zero in similarity L2.
- It also tracks the physical scaling: the existing `O(R^-3/2 log R)` similarity residual gives only an `O(log(1/tau))` physical L2 upper bound. Thus the current estimate does not close physical L2 gluing; an `o(R^-3/2)` similarity residual (or a rigorously specified weaker physical dual norm) is still needed.
- Regression: `test_ns07_s25_joint_energy_bogovskii_scaling.py`; exact-rational checks pass in normal, `-O`, and `-OO` modes. This is a conditional compatibility theorem, not a profile construction or blow-up result.


### 2026-12-07 NS-07-S26 log-periodic leading tail with fixed-physical moving cutoff

- `NS-07-S26_LOGPERIODIC_MOVING_CUTOFF_20261207.md` extends the scale-covariant Bogovskii cancellation from stationary homogeneous tails to the log-periodic transport form `W0=r^-1 G(log r-s/2,omega)`. Along a fixed physical radius, the leading scaled annular field is exactly stationary even when `G` is nonconstant in log radius.
- The conditional corrector estimate is `O(R^(1/2-sigma))` in similarity L2 for a differentiated moving-frame remainder `O(R^-sigma)`. After conversion to physical L2, the threshold is `sigma>2`; the existing `R^-3/2 log R` estimate is borderline and does not vanish physically.
- Regression: `test_ns07_s26_logperiodic_moving_cutoff.py` passes in normal, `-O`, and `-OO` modes. This is a conditional kinematic/corrector result, not a profile construction or blow-up theorem.


### 2026-12-07 NS-07-S27 signed angular mean and pressure-gradient tail

- `NS-07-S27_PRESSURE_SIGNED_ANGULAR_MEAN_20261207.md` derives the exact identity `int_S2 r^3 partial_k(W_i W_j) d omega = partial_logr int_S2 omega_k r^2 W_i W_j d omega`. The angular moment is bounded by the `W=O(r^-1)` envelope, so the signed inner integral is uniformly bounded and removes the logarithm in the canonical double-Riesz pressure-gradient estimate under the S4 derivative bounds.
- The resulting conditional estimate is `grad p=O(r^-3)` rather than `O(r^-3 log r)`. It improves the moving-cutoff similarity residual to `O(R^-3/2)`, but physical L2 remains only `O(1)`; leading-order cancellation or stronger decay is still required.
- Regression: `test_ns07_s27_pressure_signed_angular_mean.py` checks the angular identity and radial telescoping with exact rational sphere moments in normal, `-O`, and `-OO` modes. The singular-integral estimate is analytic, not numerically certified.

### 2026-12-07 NS-13-S2 certified Arb endpoint order and predicates

- `NS-13-S2_ARB_ENDPOINT_ORDER_ZERO_EXCLUSION_20261207.md` derives the universal endpoint-order condition for two Arb endpoint balls, the exact rational hull of all represented intervals, strict zero exclusion, and conservative exact endpoint equality.
- `exact_rational_interval.py` now rejects overlapping endpoint enclosures before constructing an interval; it exposes fail-closed helpers for strict nonzero certification and exact singleton endpoint-pair equality. No float projection is used.
- Regression tests cover touching/overlapping endpoint balls, zero-crossing and zero-touching intervals, uncertain but strictly positive intervals, and a dyadic endpoint distinction below binary64 resolution.
- Evidence: R1 interval-semantics lemma with R2 exact-rational fake-Arb regression. Real python-flint differential tests remain pending; the actual Appendix B certificate remains unavailable. This does not repair the external verifier or prove Navier–Stokes blow-up.

### 2026-12-07 NS-84 C4 moving-filter approximate identity

- NS-84_C4_MOVING_FILTER_APPROXIMATE_IDENTITY_20261207.md supplies an explicit degree-nine C4 radial cutoff for the moving similarity filter. Four integrations by parts prove its inverse Fourier kernel belongs to L1(R3); periodization gives a uniform torus L1 bound and strong Lp approximate-identity convergence for every finite p, including the time-dependent moving scale.
- The exact dilation coefficient is bounded by 315/128. The checker verifies the polynomial, fourth-order endpoint matching, monotonicity, midpoint values and moving-symbol bound with exact rational arithmetic.
- Validation: the NS-84 unittest passes five tests in normal, -O, and -OO modes.
- This closes the multiplier-regularity/approximate-identity obligation for the moving-shell local-energy-defect route, conditional on the separate NS-81 argument. It does not produce a positive defect, an actual suitable weak solution from smooth data, or blow-up.

### 2026-12-07 NS-85 twisted DSS laboratory Fourier average multipliers

- `NS-85_TWISTED_DSS_FOURIER_AVERAGE_MULTIPLIER_20261207.md` derives the exact Fourier-multiplier map from every co-rotating harmonic to the one-period laboratory mean for rotation-twisted DSS coefficients. It proves absolute convergence for periodic L2 coefficients, an explicit O(N^-1/2) transverse truncation bound, and gives a real zero-co-rotating-mean/nonzero-laboratory-mean counterexample. The repeated-period Cesaro mean projects onto the rotation axis, but the one-period transverse mean need not vanish.
- `check_ns85_twisted_dss_fourier_average_20261207.py` supplies nine finite-mode regression tests. These are floating-point formula checks, not an interval certificate or PDE computation.
- Evidence: R1 conditional Fourier identity. Candidate-profile source Fourier-tail bounds, nonzero profile existence, finite-energy core matching and blow-up remain unproved.


### 2026-12-07 NS-86 Sobolev-improved twisted DSS Fourier tail

- `NS-86_TWISTED_DSS_SOBOLEV_FOURIER_TAIL_20261207.md` proves that a phase-periodic transverse coefficient in homogeneous H^s, s>=0, has a laboratory-frame multiplier tail bounded by an explicit constant times N^(-s-1/2). The exponent is sharp for the H^s-to-tail operator norm; s=0 recovers NS-85.
- `check_ns86_twisted_dss_sobolev_tail_20261207.py` checks finite-mode instances and the predicted block scaling. These floating-point regressions are not interval arithmetic or PDE computations.
- Evidence: R1 conditional Fourier estimate. A phase-uniform H^s bound for the actual nonlinear-plus-pressure source remains unproved; no profile or blow-up theorem is claimed.


### 2026-12-07 — Q5 independent-route status and proof obligations

Q5 is an independent primary research route. The Alpöge–Buckmaster DSS construction and its Appendix B certificate are comparative literature only, not prerequisites for Q5.

- **Negative launch result:** the symmetric equal-width/equal-amplitude two-Gaussian pure-swirl family with zero meridional velocity has strictly negative Q5 initial compression for every separation. This excludes that specific launch ansatz only.
- **Positive Hodge result:** the common-shear positive Gaussian-mixture analysis proves strict point-pair Hodge positivity for all positive radial exponents and hence positivity for finite nonzero positive compactly supported mixtures in the stated common-shear class. The earlier radial-exponent ratio restriction is unnecessary. The reported exact-rational regression covers 1,452 pair cases. This is not a trajectory estimate.
- **Scope limitation:** the common-shear result does not establish invariance of the mixture class under Navier–Stokes evolution and does not close the full pressure, variance, circulation, meridional-strain, viscosity, or Picone/source ledger. Different shear parameters are outside its present scope.
- **Main unresolved bridge:** turn favorable initial geometry and Hodge positivity into a sustained same-trajectory estimate for an actual smooth, divergence-free, finite-energy solution of unforced 3D Navier–Stokes, retaining all pressure, transport, viscous, and boundary terms.
- **Next work:** seek a more general seed with nonzero meridional strain and swirl; derive same-trajectory pressure/source estimates; close variance and circulation evolution; prove a trajectory-valid differential inequality; and establish finite-time breakdown. Treat each failed ansatz as a scoped obstruction, not as a no-go for Q5 as a whole.

**Status:** active and promising analytical program, but no finite-time Navier–Stokes blow-up theorem has been established. Scalar Riccati comparisons, launch-time positivity, exact-rational checks, and model Hodge identities must not be presented as a PDE blow-up proof.

### 2026-12-07 NS-87 exact twisted-DSS Fourier-tail operator norm

- NS-87 derives the exact Hilbert-space operator norm as a singular-value series and its sharp asymptotic coefficient. Relative to NS-86, the exact finite-mode coefficient improves the truncation budget; the asymptotic prefactor is smaller by a factor of two than the elementary integral-comparison bound.
- The checker tests finite-block extremizers, domination by the NS-86 bound, and asymptotic convergence. Floating-point regressions are not interval arithmetic.
- Evidence: R1 Fourier-operator result only. The phase-uniform Sobolev estimate for the actual nonlinear-plus-pressure source, profile existence, finite-energy reconstruction, and unforced blow-up remain open.

### 2026-12-07 NS-54-S1 moment/local-tail pressure quadrupole

- NS-54-S1 sharpens the noncompact whole-space pressure expansion. It assumes only a finite first stress moment, a pointwise \(r^{-4}\) bound on \(\operatorname{tr}T\) for the distributional delta term, and a pointwise \(r^{-6}\) bound on \(D^2T\) near the far-field observation point. No pointwise bound on the full stress tensor and no first-derivative tail bound are needed.
- The proof splits the Newtonian double-Riesz kernel into core, far, and near-singular regions. The constant Taylor term vanishes by the spherical mean of the kernel; the linear term vanishes by parity. The remaining Hessian term is \(O(r^{-4})\).
- It also constructs a smooth divergence-free finite-energy field \(u\) with \(\int(1+|x|)|u|^2<\infty\) whose pressure fails even an \(o(r^{-3})\) quadrupole remainder along a sequence of remote localized swirl bumps. Thus finite energy plus a first moment alone does not imply a uniform pressure far-field expansion.
- Regression: test_ns54_s1_moment_local_pressure_quadrupole.py; exact-rational structural checks pass in normal, -O, and -OO modes. The parent NS-54 checker also passes in all three modes.
- Evidence: R1 conditional pressure theorem and explicit field-space obstruction; R2 exact-rational structural/scaling checks. The candidate \(r^{-1}\) DSS velocity tail does not satisfy these outer-tail hypotheses. Actual-solution weighted bounds, transition matching, profile existence, and blow-up remain open.

## 2026-12-07 — NS-11-S5 quartic viscous debt sign audit

The Q5 quartic Riccati identity contains the combined viscous contribution (\nu Z^{-1}\int(8\eta^3\nabla A\cdot\nabla\eta+12(A+m)\eta^2|\nabla\eta|^2)\). The new NS-11-S5 note proves its pointwise quadratic form is indefinite for every value of (A+m): the aligned matrix determinant is exactly (-16), and an exact rational witness gives a negative value (-8) for every real coefficient. Thus positivity of (A+m) alone cannot close this term pointwise. The result is only an algebraic diagnostic; a coupled PDE integration-by-parts identity or same-trajectory gradient estimate may still close it. See `NS-11-S5_QUARTIC_VISCOUS_COVARIANCE_POINTWISE_OBSTRUCTION_20261207.md`; checker: `test_ns11_s5_quartic_viscous_covariance_obstruction.py` (6 tests, normal/-O/-OO). No blow-up theorem is established.


The global centered barrier is impossible when Z>0 because <A+m>_4=0. The pointwise square remains a local identity; global closure uses the conditional whole-viscosity curvature receiver instead. See `NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md` and the equivalent concurrent `NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md`.

## NS-11-SIGNED: signed variable-coefficient Picone receiver

[Conditional theorem](NS-11-SIGNED_VARIABLE_COEFFICIENT_PICONE_20261207.md) and exact rational P1 witnesses retain favorable source credit. Positive-pivot tridiagonal minimization refuses indefinite matrices; explicit witnesses remain valid. The scalar two-cell fixture gives cost 343/528 and strict margin 53/528. Actual same-trajectory Q5 source envelopes remain unproved.

### 2026-12-07 NS-11-S3 co-moving Q5 quartic-mean barrier

- NS-11-S3-Q5-CO-MOVING-QUARTIC-MEAN-BARRIER-20261207.md derives the conditional b=m+d criterion. Its key identity is integral (A+m+d) eta^4 = d Z, giving Jensen's bound M2 >= Z/d^2. Under global pressure/swirl, quartic-debt, variance-surplus and positive-L4-mass hypotheses, M3 must reach zero by M3(0)d^2/(3 Z_*); the quartic mean also obeys an explicit Riccati comparison time.
- Includes an initial feasibility window for d. Same-trajectory hypotheses and an admissible finite-energy seed remain open; this is R1 conditional analysis, not a blow-up theorem.
- Exact-rational checker: check_ns11_s3_co_moving_barrier.py (normal, -O and -OO Python modes).
### 2026-12-07 NS-102 covariant vector-harmonic rotation

- `NS-102_COVARIANT_VECTOR_HARMONIC_ROTATION_20261207.md` proves that the covariant axial-rotation action (rotating both the sphere argument and vector components) gives the same `exp(-i*m*phi)` character on radial, poloidal, and toroidal vector spherical harmonics. Rotationally equivariant divergence-free restrictions preserve that character.
- `test_ns102_vector_harmonic_rotation.py` checks 3,856 finite-mode cases for `-ell <= m <= ell <= 8` across three vector families, four sphere points, and four rotation angles. This is a regression, not a replacement for the geometric proof.
- Scope is representation theory and the angular Floquet phase convention only; no DSS profile, nonlinear source-to-receiver closure, or blow-up is established. Evidence R1 pending independent review.

## Session 619e243688be — reviewed Navier–Stokes and Moana progress

See [the integrated session report](SESSION_619e243688be_RESEARCH_PROGRESS_20261207.md) for exact publication receipts, the compatible Picone/curvature/enstrophy input chain, actual radial initial-acceleration benchmark, D19 finite cancellation scope, scalar heat initial-layer control, and actual X48/candidate-host admission limits. All mathematical source budgets remain conditional; infrastructure tests do not establish a PDE certificate.

### 2026-12-07 NS-11 Q5 logarithmic-moment Riccati/Picone audit

- `NS-11_Q5_RICCATI_NORMALIZATION_FIRST_PASSAGE_AUDIT_20261207.md` checks the normalized log-moment Riccati identity, first-passage direction, optimal Picone test, and signed-source mass receiver.
- The signed-source bound explicitly assumes nonnegative lower signed mass \(S_+\) and negative-variation cap \(D_-\); it is sharp under the scalar envelope relaxation and does not use the integrating factor's time monotonicity.
- `check_ns11_q5_riccati_normalization.py` includes exact-rational edge cases for strictness at \(D_->0\), zero-source equality, positive-source strictness, and scalar-envelope extremizers.
- Evidence: R1 conditional scalar criterion and R2 exact-rational regression. Same-trajectory Q5 source bounds, deficit provenance, finite-energy reconstruction, and unforced PDE blow-up remain unproved.

## 2026-12-07 — Research session beginning 05:21 UTC

[Session record](NS_MASTER_SESSION_20261207_0521.md) links thirteen reviewed and merged contributions: overlapping source-budget certificates, full-curvature spatial estimates and zero-set extensions, Fisher-action and optimal-witness receivers, normalizer bridges, and Moana CPU/native-artifact fixes. It records exact revisions, independent checks, X48 observations, and the still-open same-trajectory positive-time estimates. No unforced blowup proof or worker dispatch is claimed.


### 2026-12-07 NS-07-S22 — Theorem 1.1 tracking dependency audit

- `NS-07-S22_THEOREM11_TRACKING_DEPENDENCY_AUDIT_20261207.md` cross-checks Alpoge–Buckmaster Theorem 1.1, equation (1.6), and derives the exact similarity-variable conversion: physical homogeneous-H1 error O(tau^(kappa-1/4)) becomes similarity-variable tracking norm ||grad_y(U-W)||_2 = O(exp(-kappa*s)).
- This discharges the qualitative same-trajectory tracking hypothesis used by NS-07-S21, conditional on the exact profile. The missing Appendix B certificate and profile-existence verification remain the primary gate.
- Regression: `python3 -B research/check_ns07_s22_theorem11_tracking.py`; normal, `-O`, and `-OO` runs check only the exact scaling exponents.
- Evidence: R2 source/scale dependency audit, not an independent proof of the stable-manifold theorem or profile existence.
