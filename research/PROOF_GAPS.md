

## Highest-priority new gap — complete order-19 pressure projection

The first D19/Floquet-allowed mean pressure resonance is (k,ell,m,n)=(19,39,±38,0). A model divergence-free poloidal pair at a=9,b=10 has a nonzero exact vector pressure-source coefficient, so symmetry and incompressibility alone do not force cancellation.

Outstanding work:
1. Recover the exact profile coefficient fields F_9 and F_10 from the authors' certificate or reconstruct them.
2. Extract the (ell,m,n)=(19,19,1) and (20,19,-1) poloidal projections.
3. Compute every contribution to the complete order-k=19 source projection, including all pairs a+b=19, all allowed harmonics, pressure/constraint corrections, and D19 partners.
4. Determine whether the complete resonant projection is nonzero or cancels.
5. If nonzero, certify the logarithmic pressure coefficient; if zero, identify the exact cancellation and advance to the next allowed order.

The model-pair calculation is not evidence that the actual profile has nonzero amplitudes in those modes.


## New exact representation — complete order-19 stress moment

For every opposite log-periodic Fourier pair and radial split (a+b=19), the resonant ((L,m,n)=(39,38,0)) pressure coefficient can be computed from the stress-Hessian moment rather than the differentiated source:

\[
\mathcal R_{39,38}^{(0)}=\sum_{a+b=19}\sum_{n\in\mathbb Z}\int_{S^2}F_{a,n,j}F_{b,-n,i}\,\partial_i\partial_j\overline{H_{39,38}}\,d\omega,
\]
with the D19/screw angular selection imposed. This is an exact coefficient functional, not a nonvanishing result.

Remaining obligations: recover the exact profile coefficient fields for every contributing radial/Fourier/angular mode; evaluate the complete sum with certified truncation and exterior-tail bounds; determine whether cancellations occur; certify the resulting pressure logarithm. The single (9,10) model pair does not establish that the actual profile has those amplitudes.


## Spectral-tail certificate requirements for the D19 stress moment

The sharp Hessian constant is
\[
C_H^\sharp=76\sqrt{37}\left(\frac{37}{38}\right)^{18}<287.
\]
The bilinear high-high refinement gives an angular error of \(O(N^{-2\alpha})\) when both factors have \(L^2_sH^\alpha_\omega\) bounds, and a Fourier error of \(O(M^{-2\alpha})\) when both opposite-frequency factors have \(H^\alpha_sL^2_\omega\) bounds. Retain the previous one-sided Fourier estimate if only one factor's time Sobolev norm is certified.

To turn the sharper bound into a certificate, the remaining requirements are:

1. Obtain certified \(L^2_sH^\alpha_\omega\) bounds for every radial coefficient field \(F_a\), \(a=0,\ldots,19\), including all poloidal and toroidal components.
2. Obtain certified \(H^\alpha_sL^2_\omega\) bounds for the same fields if using the symmetric high-high Fourier estimate.
3. Evaluate the finite ordered stress sum \(\mathcal R_{N,M}\) with outward-rounded interval arithmetic.
4. Prove the complete selected tail bound \(E_{N,M}\) is smaller than the certified modulus (or real-part margin) of the finite sum.

Until these coefficient norms and the finite sum are certified, the D19 stress resonance remains undetermined for the exact profile.


The truncation estimate is component-agnostic and must be applied to the complete poloidal/toroidal coefficient fields. In particular, retain the P-P, T-T, and mixed P-T/T-P sectors identified in \`DSS_D19_VECTOR_TYPE_PRESSURE_COUPLINGS_20261205.md\`; no sector may be discarded on a parity assumption alone. The required Sobolev norms must bound their combined full-vector coefficients (or provide separate certified norms for each sector and sum the resulting errors).


## Exact radial-pair symmetry reduction for the D19 stress coefficient (2026-12-06)

The Hessian kernel in the order-19 stress-multipole formula is symmetric. Therefore the ordered terms \((a,19-a,n)\) and \((19-a,a,-n)\) are identical. For odd total order 19,
\[
\mathcal R_{19}=2\sum_{a=0}^{9}\sum_n B_{a,19-a,n}.
\]
The twenty ordered radial splits reduce to ten independent unordered contractions. This does not remove any of the twenty coefficient fields, angular/time modes, or P-P/T-T/P-T/T-P sectors. Use symmetric Fourier cutoffs. The real-source spherical-harmonic conjugacy also makes the \(M=-38\) target the conjugate of \(M=38\), so only one target sign needs an independent nonvanishing certificate.

Remaining obligations are unchanged: recover all actual profile coefficient fields, evaluate the complete ten-pair sum with all allowed modes and pressure/constraint corrections, certify the spectral tails, and determine whether the exact coefficient is nonzero. See DSS_D19_RADIAL_SPLIT_SYMMETRY_REDUCTION_20261206.md and check_dss_d19_radial_split_symmetry.py.


## 2026-12-06 — D19 divergence-free angular-tail sharpness

The uniform degree-37 partner shift cannot be reduced to 36 using only the Hessian selection rule, D19/Floquet symmetry, and divergence-free constraints. An exact poloidal witness at radial orders 9 and 10 has a nonzero high-tail degree-40-by-degree-3 interaction at cutoff \(N=39\); the degree-40-by-degree-1 term vanishes. The complete four-term vector contraction is also nonzero, and the entire high tail paired with the second full field equals the nonzero degree-40-by-degree-3 term.

This is a model sharpness result, not an actual-profile coefficient. The actual coefficient, profile enclosures, complete finite sum, and released/reproducible certificate remain outstanding. See DSS_D19_DIVERGENCE_FREE_ANGULAR_BAND_SHARPNESS_20261206.md and its exact-rational checker.


## Q4 — critical-scale full-drift closure after NS-10-S10

The S6 heat-only response is small for the subcritical alpha=3/2 family, which is itself small in physical L3 and globally regular for sufficiently small concentration scale. At the Navier-Stokes-critical alpha=2 scaling, the heat-only response is scale-invariant and the exact initial meridional acceleration has a nonvanishing diffusive-time impulse scale. The following remain open:

1. Prove a time-integrated bound for the actual lifted drift V on the same critical unforced trajectory; the initial-acceleration diagnostic is not a trajectory estimate.
2. Control (partial_z V) dot grad_5(xi^2) with viscous damping, a PDE-specific cancellation, or a scale-critical strain estimate. Divergence-only pointwise control is ruled out by NS-10-S9.
3. Close the source-to-meridional-velocity feedback without assuming the critical norm one is trying to control.
4. Identify a large-data critical profile outside the known small-data regime and prove that its exact unforced evolution develops a singularity.

No blow-up conclusion follows from the scaling classification.


## NS-29 — quantitative profile-interface strain obstruction (2026-12-06)

The formal `IsSimilarityProfile.decay` interface bounds first and second spatial derivatives with one constant `C`. NS-29 maps these to explicit vorticity and Hessian constants and a rational Hardy radius, but the resulting obstruction cannot be numerically evaluated until the profile construction supplies certified `C` and a nontriviality lower bound `c_*`. Remaining obligations: (1) verify the paper-to-Lean profile hypothesis correspondence; (2) certify `c_*` uniformly over relative-periodic phases; (3) justify the global averaged enstrophy identity for the exact profile; (4) obtain certificate enclosures for `C,c_*`; (5) evaluate the strain-superlevel lower bound with outward-rounded arithmetic. This is a necessary conditional constraint, not a profile construction or blow-up proof.


## Q4 — NS-10-S12 Duhamel persistence budget (2026-12-06)

NS-10-S12 reduces persistence of the initial commutator impulse to the sufficient budget (M_\varepsilon+N_\varepsilon\le\nu k_*\varepsilon^{-13/2}), where (M_\varepsilon) controls the generator graph norm of the evolving source and (N_\varepsilon) controls its time derivative along the same trajectory. Both are unproved. They must be estimated from the coupled axisymmetric meridional/swirl equations, including pressure, viscosity, and the evolution of (V) and (g=\eta^2). The initial-time S11 lower bound does not imply either estimate.


## NS-30 — Apply the C19 parity-weighted Schur criterion to the actual profile operator (2026-12-06)

PR #1110 supplies the exact diagonal parity gaps; NS-30 gives a conditional block-Neumann/Schur-complement criterion. The following remain open before this helps the Alpöge–Buckmaster profile proof:

1. Verify that the exact profile inherits the full-period and relative half-period C19 symmetries used in the Fourier decomposition, with exact paper/certificate correspondence.
2. Specify a closed operator domain and Hilbert/graph norm, or a domain-compatible preconditioner, in which the profile-dependent remainder is bounded. The full spatial differential and pressure terms are not automatically bounded on L2.
3. Recover or certify interval upper bounds for all four nonresonant coupling blocks B_oo, B_oe, B_eo, B_ee in that same norm.
4. Verify a<1, d<1, and bc<(1-a)(1-d) with outward-rounded arithmetic. If the test fails, improve the preconditioner or use a sharper operator estimate; failure of the sufficient test is not a singularity result.
5. Analyze the infinite-dimensional resonant sector q=−j/2, j even, n=19j in 38Z. Prove the spatial/elliptic tail estimate and isolate all neutral or symmetry-generated kernel/cokernel modes.
6. Certify the resonant Schur complement, including the PBQ and QBP coupling tails, or prove an appropriate Fredholm alternative on the quotient space.
7. Only after the full linearized inverse is established should the result feed the nonlinear stability/stable-manifold and finite-energy initial-data steps.

The exact-rational checker verifies only the scalar majorant and finite-dimensional Schur algebra. It does not supply any of the profile-specific operator bounds above.
## 2026-12-06 — quantitative fixed-shell vorticity constants

The conditional shell estimate now has a positive analytic lower bound, but its application to the claimed profile still needs certified inputs:

1. Confirm from the exact certificate/profile that S is an identity-isometry period and that the half-period rotational covariance used to make H_m L-periodic holds exactly.
2. Recover outward-certified C_W, C_1, and C_2 in the pointwise decay envelopes, uniformly over the full period.
3. Independently review the divergence-form Calderón--Zygmund decomposition and the time-averaged harmonic pressure-gauge identity for the actual profile function spaces.
4. Verify the precise weak-L3 norm convention in Barker--Prange Corollary 1.1, establish the profile solution's C_t L6 property, and select a certified admissible M.
5. Extract a certified C_tail and R_tail from the log-cylinder C1 interpolation; evaluate the fixed radius R_0=max(R_tail,2 C_tail/m_BP) with outward-rounded arithmetic.
6. Theorem 1.1, equation (1.6), already supplies the qualitative and exponential same-trajectory tracking estimate conditional on the exact profile. Its similarity-variable conversion is recorded in NS-07-S22. Extract outward-certified numerical values of C_tr, kappa, and s_0 only if an explicit numerical time threshold and shell coefficient are required.
7. Verify that the exact certificate-backed profile satisfies Theorem 1.1's hypotheses and reconcile the paper's time/space and relative-isometry conventions. This is a profile/certificate application audit, not a missing qualitative tracking theorem.

The 10 regression tests check only algebra, exponents, and scaling. They do not certify any of these analytic or numerical inputs. The missing profile certificate remains the primary existence gate.


## 2026-12-06 — constants for the critical-vorticity log lower bound

To turn the symbolic coefficient c_q into a numerical certificate, still obtain and outward-certify:

1. The D19 leading curl floor m_D19 and the profile constants C_W, S and admissible Barker--Prange parameter M.
2. The C1 tail constants C_tail and R_tail and the resulting fixed shell radius R_0.
3. Theorem 1.1 supplies existence of C_tr and kappa in (0,1/4); extract certified numerical values and the onset s_0 from its proof only if an explicit numerical threshold t_0 is needed. The qualitative same-trajectory tracking estimate is not an open implication.
4. The exact shell volume factor V_A R_0^3 and the coefficient c_q for the desired critical pair.
5. The exact D^Gamma symmetry and the missing interval certificate.

The logarithmic integration and critical exponent identity are elementary; the unresolved work is certification of their analytic inputs.


## NS-54-S1 — pressure quadrupole under moment/local-tail hypotheses (2026-12-07)

The pressure expansion is now available under a finite first stress moment plus local far-field controls on \(\operatorname{tr}T\) and \(D^2T\), without a first-derivative tail bound. The explicit separated-bump construction proves that finite energy and the first moment alone cannot replace these local controls.

Remaining obligations before this helps the unforced DSS construction:

1. Derive the \(M_1\), \(M_0\), and \(M_2\) bounds for the actual positive-time Navier–Stokes trajectory, with constants uniform on the time interval required for matching.
2. Do not apply the theorem to the unlocalized \(r^{-1}\) DSS velocity tail: its stress has order \(r^{-2}\), so the trace hypothesis fails.
3. Establish an outer finite-energy transition where the weighted/local tail hypotheses hold, and prove compatibility with the inner DSS core.
4. Propagate the pressure estimate, including its differentiated version if needed, through the moving transition annulus.
5. Couple the pressure remainder to the nonlinear and viscous residual estimates and close the same-trajectory stability argument.

The theorem supplies a conditional pressure interface, not the missing outer solution or a blow-up construction.

## NS-11-RICCATI-AUDIT-01 — Q5 log-moment Riccati/Picone receiver

The scalar normalization and conditional Picone continuation criterion are now recorded with explicit \(S_+\geq0\), \(D_-\geq0\), and \(0<\ell\leq1\) hypotheses. The signed-source lower bound is sharp under the scalar envelope relaxation only; it does not exploit time monotonicity of the actual integrating factor.

Remaining obligations before this receiver applies to an actual unforced Q5 trajectory:

1. Derive the exact scalar evolution \(a'=a^2+2ba+F\) from the selected Q5 PDE observable with all normalization and boundary terms checked.
2. Prove same-trajectory lower signed-source mass \(S_+\) and negative-variation cap \(D_-\) for \(F\psi^2\); no such bounds follow from the scalar identity alone.
3. Establish the p=365 deficit increment \(D'\geq2(p-1)b\) for the actual trajectory and bind the initial/final values to a reproducible input receipt.
4. Verify the positive initial log-moment slope and all regularity/decay assumptions up to the first-passage time.
5. Complete smooth divergence-free finite-energy initial-data reconstruction and the link to finite-time breakdown.

This is a conditional scalar result, not an unforced Navier–Stokes blow-up theorem.
