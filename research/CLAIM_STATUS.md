

## 2026-12-05 — D19 candidate-specific pressure channel

**Established exact algebra:** the candidate's D19 spatial symmetry plus half-period screw law imposes m=19j and n congruent to j modulo 2. In the odd resonant pressure hierarchy ell=2k+1, the zero-log-frequency invariant subspace vanishes through k=18. The first possible mean resonance is k=19, ell=39, |m|=38, n=0.

**Established exact model calculation:** a divergence-free poloidal pair at radial orders a=9 and b=10, angular modes (19,19) and (20,19), and logarithmic frequencies +1 and -1 has exact cross source \\( (6403/210)\cos\theta\sin^{38}\theta e^{i38\phi} \\), with a positive exact projection onto (ell,m,n)=(39,38,0). The corrected Gaussian-rational checker verifies both divergence constraints, the source polynomial, and the beta integral. An earlier stale expected polynomial was caught by running the checker and replaced; see DSS_D19_FIRST_ALLOWED_VECTOR_PRESSURE_COUPLING_20261205.md.

**Classification:** proved selection rule and proved nonzero model-pair coefficient. Not a theorem about the exact Alpöge–Buckmaster profile: actual coefficient amplitudes and the complete order-19 source sum remain unverified. No blow-up conclusion follows from this calculation.


## 2026-12-05 — D19 resonant pressure stress-multipole identity

**Established exact identity:** for divergence-free homogeneous fields (U=r^{-\lambda_1}F), (V=r^{-\lambda_2}G), and a harmonic solid polynomial (H_L), when (\lambda_1+\lambda_2=L+1), the annular resonant pressure moment equals the logarithmic radial factor times the stress-Hessian integral (\int_{S^2}(F_jG_i+G_jF_i)\partial_{ij}\overline{H_L}\,d\omega). Boundary fluxes cancel because they are radius-independent. The identity extends to opposite log-periodic Fourier modes.

**Established exact model evaluation:** the (a,b)=(9,10), (ell,m)=(19,19),(20,19), (n,-n)=(1,-1) model pair gives polar stress moment (J=60474625179628676606590976/550302524703764553262917375), target-harmonic polar norm (N), and (J/N=6403/210). For (-\Delta p=S), the corresponding unnormalized L=39 pressure-log coefficient is (6403/16590). The separate stress-Hessian checker (sharing exact polynomial arithmetic helpers) verifies the trace-free target Hessian, stress polynomial, exact beta-moment integral, and coefficient.

**Classification:** exact stress-multipole identity and exact model-pair coefficient only. The actual profile coefficients and complete order-19 sum remain unknown; no blow-up conclusion follows.

Companion files: `DSS_D19_RESONANT_PRESSURE_STRESS_MULTIPOLE_IDENTITY_20261205.md` and `check_dss_d19_pressure_stress_multipole.py`.


## 2026-12-05 — D19 stress-multipole spectral tail bounds

**Established conditional truncation theorem:** for the unnormalized harmonic \(H_{39,38}=z(x+iy)^{38}\), the Cartesian Hessian satisfies the explicit uniform bound \(\|D^2H\|_F\leq C_H=76\sqrt{1370}\) on \(S^2\). This yields angular spectral-tail and log-periodic Fourier-tail bounds for the ordered D19 stress-multipole coefficient. The combined error \(E_{N,M}\) is explicit in the coefficient-field Sobolev norms, and \(|\mathcal R_{N,M}|>E_{N,M}\) certifies nonvanishing of the full coefficient.

**Classification:** rigorous analytic truncation bounds conditional on certified Sobolev norms. The exact profile norms and finite truncated coefficient have not been recovered from the missing certificate; no actual-profile nonvanishing or blow-up conclusion follows.

Companion files: \`DSS_D19_STRESS_MULTIPOLE_SPECTRAL_TAIL_BOUND_20261205.md\` and \`check_dss_d19_stress_multipole_tail_bound.py\`.


## 2026-12-06 — D19 bilinear high-high spectral-tail refinement

**Established conditional estimate:** because each stress-kernel component is a degree-37 spherical harmonic, the Gaunt triangle rule forces the two angular factors to lie within 37 degrees. The angular truncation error therefore has a two-sided tail with decay \(O(N^{-2\alpha})\) when both coefficient factors have \(H^\alpha_\omega\) regularity. The stationary stress coefficient pairs opposite Fourier frequencies, so its omitted Fourier tail has decay \(O(M^{-2\alpha})\) when both paired factors have \(H^\alpha_s\) regularity. The exact sharp Hessian constant \(C_H^\sharp=76\sqrt{37}(37/38)^{18}<287\) is retained.

**Classification:** rigorous conditional truncation refinement. It improves the certificate error budget but does not determine the actual order-19 coefficient because the exact profile norms and finite interval sum remain unavailable. No blow-up conclusion follows.


## 2026-12-06 — D19 radial-pair symmetry reduction

**Established exact algebra:** symmetry of the Hessian kernel gives \(B_{b,a,-n}=B_{a,b,n}\). The complete order-19 stress coefficient therefore equals twice the sum over the ten unordered radial pairs \((a,19-a)\), \(a=0,\ldots,9\). For even total order, the central diagonal pair is retained once. For the real mean source, the \(M=-38\) target coefficient is the conjugate of \(M=38\).

**Classification:** exact reduction of certificate bookkeeping, checked with Gaussian-rational synthetic coefficients and a nonsymmetric-kernel counterexample. No actual profile coefficients were evaluated; no nonvanishing, profile existence, or blow-up conclusion follows.


## 2026-12-06 — D19 divergence-free angular-tail sharpness

**Established exact model result:** a D19/Floquet-compatible divergence-free poloidal pair at radial orders 9 and 10 gives a nonzero degree-40-by-degree-3 stress-Hessian interaction, while the degree-40-by-degree-1 interaction vanishes. The complete vector contraction is nonzero, and the high-tail contribution paired with the full second field is exactly the nonzero degree-3 partner term. Hence the uniform degree-37 angular partner shift cannot be reduced to 36 from incompressibility and these symmetries alone.

**Classification:** exact model-field sharpness witness. It does not establish that the actual profile has the witness coefficients, determine the actual order-19 coefficient, or prove profile existence or blow-up.


## 2026-12-06 — NS-10-S10 critical scaling and induced drift

**Established exact scaling:** for xi_(epsilon,alpha)=epsilon^(-alpha) Phi(x/epsilon), the physical swirl velocity L3 and homogeneous H^(1/2) norms scale as epsilon^(2-alpha); kinetic energy scales as epsilon^(5-2 alpha); the lifted quadratic-source L2 norm scales as epsilon^(3/2-2 alpha); and the zero-drift heat response in L1_t L^(5,1)_x scales as nu^(-2) epsilon^(4-2 alpha).

**Established exact initial-time identity:** for pure swirl, the meridional acceleration is partial_t u_mer(0)=P[(u_theta^2/r)e_r]. For an axially varying profile its Leray projection is nonzero, with L2 scaling epsilon^(5/2-2 alpha). The first-order impulse over t_diff=epsilon^2/nu relative to the initial swirl L2 norm scales as nu^(-1) epsilon^(2-alpha).

**Corollary:** the S6 exponent alpha=3/2 is subcritical in physical L3 and falls into the small-data global-regularity regime for sufficiently small epsilon at fixed viscosity. The Navier-Stokes critical exponent is alpha=2: L3 is invariant, energy is O(epsilon), and neither the heat response nor the initial-drift impulse becomes small solely by concentration.

**Classification:** exact scaling and initial-acceleration results (R1). The diffusive-time impulse is a first-order Taylor diagnostic, not an estimate of the actual drift at t_diff. No full-trajectory commutator estimate, large-data singularity, or blow-up theorem follows. See NS-10-S10-critical-scaling-drift-onset-20261206.md.

**Merged dependencies reconciled:** NS-10-S5 / PR #866, NS-10-S6-G / PR #946, and NS-10-S9 / PR #1008 are merged; the task ledger and Q4 proof graph now record their merge commits.


## 2026-12-06 — NS-29 formal-profile-to-Hardy/strain constant bridge

**Established conditionally:** the `j=1,2` derivative envelopes in `IsSimilarityProfile` imply explicit bounds `|curl W| <= 2 C (1+|y|)^(-2)` and `||grad curl W||_2^2 <= (6 pi/5) C^2`. Combined with a certified nontriviality floor `||curl W||_2 >= c_*`, these give the rational radius `R_* = max(1, (704/7) C^2/c_*^2)`, Hardy gap `gamma_*=1/(8 R_*^2)`, and the period-integrated strain superlevel lower bound `F_(1/4) >= nu gamma_*/(C-1/4)` whenever the averaged enstrophy identity holds and `C > 1/4 + nu gamma_*`.

**Classification:** R1 conditional analytic bridge plus exact-rational constant regression. The Lean interface states the derivative envelopes, but the complete theorem-level correspondence, nontriviality floor, averaged identity, and numerical certificate values remain separate obligations. No profile existence or blow-up theorem is proved. See `NS-29-profile-interface-to-quantitative-hardy-strain-bridge-20261206.md`.


## 2026-12-06 — NS-10-S12 diffusive-time commutator persistence criterion

**Established abstractly (R1):** for a non-autonomous Hilbert-space evolution family and source (K(t)), if (|K'(t)|_2\le N) and (|L(s)U(s,\tau)K(\tau)|_2\le M), then the Duhamel commutator satisfies (|C(t)-tK(0)|_2\le(M+N)t^2/2). Thus ((M+N)t\le\|K(0)\|_2) guarantees (|C(t)\|_2\ge t\|K(0)\|_2/2). Under the S11 critical scaling, the sufficient diffusive-time budget is (M_\varepsilon+N_\varepsilon\le\nu k_*\varepsilon^{-13/2}).

**Classification:** conditional abstract persistence criterion. The same-trajectory bounds on the generator graph norm and source time derivative are not established for the unforced Navier–Stokes evolution. This does not prove a positive Duhamel lower bound for an actual NS solution or finite-time blow-up. See `NS-10-S12-diffusive-commutator-persistence-criterion-20261206.md`.

**Integration:** NS-29 was merged through PRs #1102, #1103, and #1105; the final integration commit is `7f8da6a1670fbdadd6dac96e8592387a4f2b5a12`. The sharpened constants are `|curl W| <= 2 C (1+|y|)^(-2)`, `||grad curl W||_2^2 <= (6 pi/5) C^2`, and `R_* = max(1,(704/7) C^2/c_*^2).


## 2026-12-06 — NS-07-S20/S21 compact-core BKM constants

**NS-07-S20 — established conditionally (R1):** the exact radial tail integral and global radius optimization improve the prior fixed-radius compact-core vorticity lower bound for every beta>0. The high-beta optimizer admits the equivalent form F_opt=beta*(1-r_*)^4. Merged in PR #1100. The result remains conditional on the DSS profile, positive enstrophy floor, uniform decay, and same-trajectory homogeneous-H1 tracking.

**NS-07-S21 — merged conditional result (R1; PR #1112):** strong homogeneous-H1 tracking gives
\[
\liminf_{s\to\infty}\|\nabla\times U(s)\|_{L^2(B_R)}
\ge m\sqrt{1-\beta(1-r^3)}
\]
for every fixed admissible radius. After similarity scaling and optimization,
\[
\liminf_{t\uparrow T}(T-t)\|\omega(t)\|_\infty
\ge 2c_{\rm S20}.
\]
The fixed half-loss is removed without a quantitative tracking rate. NS-07-S22 verifies that the required tracking is already supplied, conditional on the exact profile, by Alpoge-Buckmaster Theorem 1.1, equation (1.6): under similarity variables it gives \(\|\nabla_y(U-W)\|_2\le C e^{-\kappa s}\). The checker for NS-07-S21 covers optimizer identities and coefficient ratios; the NS-07-S22 checker covers only the scaling exponents. The exact profile and missing numerical certificate remain open; no unconditional blow-up result is claimed.

**NS-07-S22 — source-to-similarity dependency audit (R2):** Theorem 1.1's physical gradient-error estimate \(\|\nabla_x(u-u_*)\|_2\le C(T-t)^{\kappa-1/4}\) converts exactly to similarity-variable homogeneous-H1 tracking \(\|\nabla_y(U-W)\|_2\le C(T-t)^\kappa\). Therefore same-trajectory tracking and finite-energy data reconstruction are not separate unknown implications after the exact profile is available. The quantitative rate is not fully encoded in the public Lean development. Profile existence/certificate verification remains the decisive gate.


## 2026-12-06 — NS-30 C19 parity-weighted block-Schur criterion

**Established abstractly (R1):** starting from the exact C19/half-period Floquet lattice in PR #1110, split the nonresonant space into odd-j and even-j sectors with sharp diagonal inverse bounds S/(2π) and S/(4π). For a bounded perturbation B on a domain-compatible Hilbert space, the nonnegative block majorant M=[[a,b],[c,d]] yields a weighted-max Neumann inverse whenever a<1, d<1, and bc<(1-a)(1-d). The resonant modes are then isolated by the exact Schur complement PBP−PBQ(D_Q+QBQ)^(-1)QBP.

**Classification:** R1 conditional operator criterion. The full DSS profile linearization is not automatically a bounded L2 perturbation of the diagonal derivative/rotation operator. A graph-space/preconditioner with verified domain compatibility, actual certificate-backed block norms, and an infinite-dimensional resonant-tail estimate remain unproved. The resonant sector is infinite-dimensional (q=−j/2, j even, angular n in 38Z). No profile-existence, full linearized-invertibility, stable-manifold, or blow-up theorem follows. See `NS-30-C19-PARITY-WEIGHTED-BLOCK-SCHUR-CRITERION-20261206.md`.
## 2026-12-06 — quantitative DSS fixed-shell vorticity floor

**Established conditionally:** retaining the divergence form (W dot grad)W = div(W tensor W) in the Leray-projection estimate transfers derivatives to the off-support order-zero kernel and removes the generic logarithmic loss, giving P((W dot grad)W)=O(r^-3) under the stated j=0,1,2 profile bounds. A time-averaged harmonic Liouville argument fixes the pressure gradient to the canonical double-Riesz gauge. The characteristic ODE then gives a no-log tail remainder W=r^-1 F+O(r^-3).

**Quantitative corollary:** for an exact identity-periodic DSS profile, Barker--Prange Corollary 1.1 gives Gamma_BP >= S/exp(exp(M^1025)). Period conversion, |F|<=C_W, and the log-cylinder Hodge/Fourier gap imply Gamma_omega >= 8S/(3 C_W exp(exp(M^1025))). A C1 log-cylinder interpolation using only first and second spatial derivatives gives a parameter-explicit fixed-shell radius and a local shrinking-shell vorticity lower bound on the entire critical line 2/p+3/q=2, including BKM.

**Classification:** conditional analytic corollary only. The exact profile, its identity/half-period symmetries, certified constants, the BP norm-convention conversion, and the missing numerical certificate remain separate obligations. No profile existence or unconditional blow-up theorem is proved. Companion note and 10-test exact-algebra/scaling regression are indexed in research/README.md.


## 2026-12-06 — quantitative logarithmic critical-vorticity divergence

**Established conditionally:** the D19 fixed-shell lower bound and finite-measure Holder imply, for every critical pair 2/p+3/q=2 with 2<=q<=infinity, a moving-shell estimate ||omega(t)||_Lq(E_t) >= c_q (T-t)^(-1+3/(2q)). Integrating gives integral_{t0}^{T-epsilon} ||omega(t)||_Lq(E_t)^p dt >= c_q^p log((T-t0)/epsilon). The global-space integral is at least as large.

**Classification:** conditional on the exact profile, D19 symmetries, certified constants, and profile-to-solution tracking. The result quantifies the necessary divergence required by continuation criteria; it does not prove the profile exists.


## 2026-12-07 — Landau pressure sign and force-flux normalization

**Established exact A=2 check:** Under the convention -Delta U + div(U tensor U) + grad P = beta(A) e3 delta_0, the intrinsic stationary sphere relation gives q=4(A mu-1)/(A-mu)^2. At A=2, the radial angular equation at the equator is satisfied with this sign and has residual -4 with the opposite sign. Exact Laurent integration gives the pressure mean integral q = -(1/2) integral |B|^2 and the three axial stress-flux contributions; their sum is beta(2)=416 pi/9 - 32 pi log 3.

**Literature normalization issue:** Korolev–Šverák (2011), Eq. (3.1), as printed in the accessible PDF, displays the opposite pressure sign while the same paper states the + grad P PDE and force coefficient. Šverák's intrinsic sphere equations and the exact radial/flux checks support the positive sign for the convention used here. Treat this as an apparent printed sign/convention conflict pending author clarification, not as a theorem about the paper's intent.

**Classification:** exact one-parameter-point normalization check only. No new profile, core matching, or blow-up theorem is proved. See DSS_LANDAU_PRESSURE_SIGN_AND_FORCE_FLUX_AUDIT_20261207.md.


## 2026-12-07 — NS-54-S1 moment/local-tail pressure quadrupole

**Established conditionally (R1):** for symmetric \(C^2\) stress \(T\), a finite first moment \(\int(1+|y|)|T|<\infty\), the trace bound \(|\operatorname{tr}T(x)|=O(|x|^{-4})\), and the Hessian bound \(|D^2T(x)|=O(|x|^{-6})\), the canonical pressure has the quadrupole expansion
\[
p(r\omega)=\frac{3\omega^TS^\circ\omega}{4\pi r^3}+O(r^{-4}),\qquad S=\int T.
\]
The proof does not require a pointwise tail bound on the full tensor or a first-derivative tail bound. The near-kernel constant and linear Taylor terms cancel by spherical mean and parity.

**Explicit obstruction (R1):** a locally finite sum of separated, shrinking, smooth divergence-free pure-swirl bumps gives a smooth finite-energy field with finite first weighted energy moment but pressure bounded away from zero at the bump centers. Its global stress moment is finite, so the predicted quadrupole term decays there. Thus energy plus a first moment alone cannot provide the far-field expansion.

**Classification:** R1 conditional pressure theorem and field-space counterexample; R2 exact-rational structural/scaling regression. This is not a Navier–Stokes trajectory. The \(r^{-1}\) DSS velocity tail does not meet the trace/Hessian tail hypotheses. No actual-solution tail propagation, finite-energy gluing, candidate-profile verification, or blow-up theorem follows.


## NS-90-S1 — critical scaling obstruction for the adjoint-observer transport mismatch

**Status:** R1 analytic scaling obstruction and conditional estimates; R2 exact-rational scaling regressions (8/8 passing).

The NS-90 transport mismatch
\[
D_\rho=\int |\eta|\,|\delta U|\,|\nabla\rho|\,dy
\]
cannot be bounded by the kinetic-energy norm \(\|\delta U\|_2\) alone on the full smooth divergence-free field class. A Navier–Stokes-scaled concentration sequence has \(\|\delta U_\lambda\|_2\to0\) while \(D_\rho(\lambda)\to |\nabla\rho(y_0)|C_\phi>0\). The note also records valid energy–enstrophy and critical Lorentz upper bounds.

This is a field-space obstruction to an energy-only estimate. It does not prove a positive lower bound for the signed transport term on an actual trajectory, close the same-trajectory damping gap, construct the reference profile, or establish finite-time blow-up.

## NS-11-RICCATI-AUDIT-01

The Q5 Riccati/Picone receiver is a conditional scalar criterion (R1) with exact-rational regression (R2). It does not prove a same-trajectory source bound or finite-time blow-up for unforced 3D Navier–Stokes.
