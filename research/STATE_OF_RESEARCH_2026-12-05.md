# State of Research: Three-Dimensional Navier–Stokes Blow-Up

**Survey cutoff:** 5 December 2026  
**Primary question:** Can smooth finite-energy data for the unforced three-dimensional incompressible Navier–Stokes equations produce a finite-time singularity?  
**Status:** Two major 2026 claims are under evaluation. No official Clay recognition or prize award was found at the cutoff.

## Executive assessment

The most important change in 2026 is the appearance of:
- an OpenAI construction for the classical equations with smooth external forcing (Clay alternatives C/D);
- a self-contained simplified forced construction by Zhen Lei and Xiao Ren;
- an Alpöge–Buckmaster claim for the genuinely unforced equations (Clay alternatives A/B).

The unforced claim is the central target of this repository. Its strategy is to construct a nonzero backward discretely self-similar profile, using a finite numerical certificate and rigorous perturbation theory. The paper is public, but its certificate and external interval-arithmetic verifier are not included in the authors' public repository. The accompanying Lean package was patched on release day and the repository README says it was not rebuilt after that patch. No peer-reviewed publication was identified in this survey by the cutoff.

The Clay problem page remained marked **Active** on 5 December 2026. CMI's 4 December statement describes the evaluation process as deliberately unhurried. The claims must therefore be treated as claims under evaluation, not as officially accepted solutions.

## 1. The exact Clay problem

The incompressible equations are
\[
\partial_t u+(u\cdot\nabla)u+\nabla p=\nu\Delta u+f,
\qquad \nabla\cdot u=0,\qquad \nu>0.
\]

Fefferman's official problem description lists four alternatives:
- **A:** global smoothness on \(\mathbb R^3\), with \(f=0\);
- **B:** global smoothness on \(\mathbb T^3\), with \(f=0\);
- **C:** breakdown on \(\mathbb R^3\), with smooth admissible forcing;
- **D:** breakdown on \(\mathbb T^3\), with smooth admissible forcing.

The unforced target is A/B. Forced breakdown C/D is also part of the official four-way formulation, but it is not an unforced counterexample. The formulation imposes smoothness and bounded-energy/decay requirements in the whole-space case and smooth periodicity in the torus case.

Primary source: Charles L. Fefferman, *Existence and Smoothness of the Navier–Stokes Equation*:
https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf

## 2. Established mathematical foundation

### Global weak existence and local strong theory

Leray–Hopf weak solutions exist globally for finite-energy divergence-free data and satisfy the energy inequality. Local strong solutions exist and are unique while their regularity norm remains controlled. Small data in critical spaces give global regular solutions. The unresolved issue is arbitrary large smooth 3D data.

For unforced solutions the energy inequality is
\[
\|u(t)\|_2^2+2\nu\int_0^t\|\nabla u(s)\|_2^2\,ds
\leq \|u_0\|_2^2.
\]
This does not control the critical \(L^3\), \(\dot H^{1/2}\), or \(BMO^{-1}\) norms at arbitrary size.

### Scaling and vorticity stretching

The scaling is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
The vorticity equation is
\[
\partial_t\omega+(u\cdot\nabla)\omega
=(\omega\cdot\nabla)u+\nu\Delta\omega.
\]
The competition between vortex stretching and viscous diffusion is the core mechanism to understand.

### Continuation and partial-regularity constraints

- Prodi–Serrin–Ladyzhenskaya criteria: scale-critical space-time integrability of the full velocity prevents breakdown.
- Beale–Kato–Majda: finite time-integral of \(\|\omega(t)\|_\infty\) prevents loss of smoothness.
- Escauriaza–Seregin–Šverák: the endpoint \(L^\infty_tL^3_x\) condition is regular.
- Caffarelli–Kohn–Nirenberg: the singular set of a suitable weak solution has zero one-dimensional parabolic Hausdorff measure. This makes singularities sparse but does not rule out isolated singular points.
- Axisymmetric flow without swirl is globally regular; the presence of swirl changes the difficulty.
- Continuous backward self-similar scenarios have important nonexistence results under natural integrability assumptions. Discrete self-similarity in logarithmic time is a different profile problem and must be assessed on its own terms.

### Weak nonuniqueness is not classical blow-up

Buckmaster–Vicol constructed nonunique distributional weak solutions outside the Leray–Hopf energy class. Albritton–Brué–Colombo constructed nonuniqueness in the Leray–Hopf class with forcing. Neither result is a smooth-data finite-time blow-up theorem for the unforced classical equation.

**Hou–Wang–Yang (2025 preprint, revised 2026)** claim infinitely many suitable Leray–Hopf solutions of the unforced equations with the same compactly supported datum. The datum is smooth away from the origin and behaves like \(|x|^{-1}\) there: it belongs to \(L^q\) for every \(q<3\), but not to \(L^3\). The solutions are smooth for positive times. Paper: https://arxiv.org/abs/2509.25116

**George–Yang–Song–Hou–Anandkumar (2 December 2026)** formalize the Hou–Wang–Yang proof in Lean 4, reporting more than 117,000 numerical certificate checks accepted by Lean's kernel. The proof includes an exact self-similar profile and unstable eigenpair. Paper: https://arxiv.org/abs/2612.04720. Numerical data and Julia interval-verification repository: https://github.com/HouGroup2026/3d-navier-stokes-nonuniqueness

**Buckmaster–Coiculescu–Li (6 November 2026)** posted a Hexagon preprint claiming unforced Leray–Hopf nonuniqueness from compactly supported data that are smooth away from the origin, in \(L^{3,\infty}\) but not \(L^3\). Their mechanism uses a discretely self-similar train of vortex rings and a growing Floquet mode. The authors say a Lean formalization is forthcoming and that the exposition will be improved. The page declares the text primarily AI-generated and human understanding partial: https://hexagonmath.org/2611.00143v1

These are important unforced weak-solution results, but the initial data are singular at the origin and the conclusions are nonuniqueness, not finite-time blow-up from smooth data. Their profile construction, spectral instability, and validated-numerics methods are relevant methodological precedents.

The HouGroup2026 verification repository specifies Julia 1.11 or later and at least 800 GB RAM; it contains data, notebooks, and interval-arithmetic code. Its README also says that no Manifest.toml is included, so the resolved Julia environment is not fully pinned by the repository snapshot. Record a resolved manifest before attempting reproduction. The current X24-4 host has less memory, so do not launch its complete notebook workflow there. The Lean formalization additionally reports an L2-remainder localization variant and a finite-rank determinant criterion for spectral instability.

Tao's 2016 blow-up result for an averaged Navier–Stokes model shows that energy identity and scaling alone cannot settle regularity; it is not blow-up for the true Navier–Stokes nonlinearity.

## 3. The 2026 forced-breakdown developments

### OpenAI, 8 September 2026

Paper: *Finite Time Blowup for Navier–Stokes* (166 pages).  
https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf  
Lean repository: https://github.com/openai/NavierStokesAndEuler

The manuscript claims, for every positive viscosity, a smooth solution starting from rest, driven by smooth compactly supported forcing, with bounded kinetic energy and unbounded velocity at a finite time. It addresses Clay alternatives C and D. The mechanism uses an axisymmetric contracting vortex, anisotropic scaling, and oscillatory corrections designed to make the full forcing residual smooth.

The Lean formalization is checked by Lean's kernel. A separate October 2026 preprint by Bastounis, Circelli and Hansen argues that the formalized Lean proof does not faithfully match the written natural-language proof. That criticism concerns semantic correspondence; it does not prove the mathematical theorem false.

Critique: https://arxiv.org/abs/2610.08144

### Lei–Ren, 30 November 2026

Paper: *A Simplified Proof of Finite-time Blowup of Navier–Stokes with Smooth Forcing*.  
https://arxiv.org/abs/2611.41379

This 125-page preprint gives a self-contained construction for the forced classical equations. It claims bounded kinetic energy, finite dissipation, Type II blow-up, and a smooth compactly supported force whose space-time derivatives vanish to arbitrary order at the singular point. It uses an exact mixed exterior flow, a matched inner core, five moment conditions, two pulse families, and a finite-window fixed-point construction.

This is important additional analytical work on the forced case. It is not an unforced A/B result and was an arXiv preprint at the survey cutoff.

### Institutional status

CMI announcement, 11 September 2026:
https://www.claymath.org/news/navier-stokes-announcement/

CMI's statement welcomed the announcement that the problem had “apparently been settled” and said evaluation would be deliberately unhurried. The official problem page still displayed **Active** at the cutoff:
https://www.claymath.org/millennium/navier-stokes-equation/

CMI 2026 update archive, 4 December:
https://www.claymath.org/year_type/2026/

## 4. The unforced Alpöge–Buckmaster claim

Authors: Levent Alpöge and Tristan Buckmaster.  
Release: 20 November 2026.  
Paper and Lean repository: https://github.com/tristanbuckmaster/navier-stokes

The 79-page paper claims finite-time blow-up for unforced three-dimensional Navier–Stokes on both \(\mathbb R^3\) and the periodic torus, from smooth divergence-free data. The claimed construction uses a backward discretely self-similar profile, periodic in logarithmic time up to a linear isometry. The paper reports a blow-up rate of \((T-t)^{-1/4}\) in \(\dot H^1\).

Terence Tao's initial public assessment said the general strategy was broadly clear: numerically construct an approximate discretely self-similar solution, then use rigorous perturbation theory to obtain an exact solution. He also said more work was needed for a proper, professionally written proof.
https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/

### The theorem chain

The intended chain is:
1. **Theorem 1.1:** a suitable nonzero backward discretely self-similar profile implies unforced breakdown.
2. **Theorem 7.1:** an approximate profile satisfying certificate conditions yields a weak profile.
3. **Appendix B:** finite cell-layer data satisfying explicit inequalities yield a certificate.
4. A numerical certificate, checked by 128-bit interval arithmetic using Arb/FLINT, is asserted to instantiate the Appendix B conditions.

### Public artifact limitations

The authors' Lean README says:
- the formalization came first; the paper was later rewritten and uses different proof arguments in places;
- the formal certificate definitions differ from the paper's definitions in thirteen ways;
- the formal Theorem 7.1 conclusion is a weak profile, while the paper separately proves smoothness and profile closeness;
- the formal Theorem 1.1 statements omit the paper's blow-up rate and profile convergence;
- the certificate data are not in the repository;
- the external interval-arithmetic computation is not part of the Lean formalization or repository;
- the package was patched on 20 November but was not rebuilt when the repository snapshot was assembled.

Therefore a successful Lean proof of the conditional implications would not, by itself, verify the numerical input. The certificate, its serialization, the interval verifier, and the mapping to the paper and Lean predicates are central proof obligations.

## 5. Other claims and nearby equations

### Younsi, 2025

A May 2025 article in *Results in Applied Mathematics* is titled *A condition for the finite time blow up of the incompressible Navier–Stokes equations in the whole space* and its abstract claims initial data leading to finite-time unboundedness of a strong solution:
https://doi.org/10.1016/j.rinam.2025.100590

Its exact hypotheses and proof have not been audited in this survey. It must be examined at theorem level; the abstract alone is not evidence that it meets every Clay requirement or that it is an accepted resolution.

### Hypodissipative forced Navier–Stokes, 2026

Córdoba, Martínez-Zoroa and Zheng prove forced blow-up for a fractional/hypodissipative Navier–Stokes equation with dissipation \(|\nabla|^\alpha\) for a small range of \(\alpha\), and forcing in a specified \(L^1_t C^{1,\epsilon}_x\cap L^\infty_tL^2_x\) class. This is a substantial adjacent result, but it is not the classical Laplacian equation:
https://doi.org/10.1007/s00205-026-02198-0

## 6. Recent regularity research (2024–2026)

- **Lei–Ren (2024),** *Quantitative partial regularity of the Navier–Stokes equations and applications*: logarithmic improvement of CKN partial regularity and quantitative intervals of regularity. DOI: https://doi.org/10.1016/j.aim.2024.109654
- **Cheskidov–Dai (2025),** *Regularity criteria for the 3D Navier–Stokes and MHD equations*: a high-frequency vorticity criterion using Littlewood–Paley projections. DOI: https://doi.org/10.1017/S0013091525100813
- **Feng–He–Wang (2026),** *Quantitative bounds for critically bounded solutions to the three-dimensional Navier–Stokes equations in Lorentz spaces*: quantitative regularity and blow-up bounds in critical \(L^{3,q}\) spaces. DOI: https://doi.org/10.3934/dcdsb.2026048
- **Ma–Xiong–Zhao (2026),** *A Critical one-component regularity criteria ...*: critical one-component criteria in Besov/Sobolev spaces. arXiv: https://arxiv.org/abs/2609.34637

These results sharpen continuation criteria and constrain possible singularities; they do not themselves construct unforced blow-up.

## 7. Current repository research state (5 December 2026)

Working tree: `/srv/x24-4/home/ubuntu/navier-stokes-master-prompt-20261205`  
Baseline branch: `research/master-prompt-navier-stokes-blowup-20261205`.

The branch was created from local `fork/main` at commit `6e918304e6c07e2d3cf761b4d10ab7276e6f071f`, which already includes the existing research audits. Do not discard those notes.

### Interface-jump audit

`research/INTERFACE_JUMP_AUDIT.md` derives the distributional Hessian surface term
\[
[\partial_n a]\,n\otimes n\,\delta_\Sigma
\]
for continuous piecewise-\(C^2\) multipliers and gives an exact compactly supported divergence-free witness. This is a valid warning against replacing a distributional Hessian by its almost-everywhere piecewise value.

However, `FORMAL_JOIN_REQUIREMENTS.md` and `INTERFACE_JUMP_AUDIT_STATUS.md` record explicit joins in the Lean model:
- strain/vorticity weights: `IsJoinedScalar 2`;
- epsilon/mu weights: `IsJoinedScalar 0`;
- `convD` and `convZ`: global `ContDiff ℝ 2`;
- additional `SplineJoins`, `IsJoinedSpline`, and `IsStepProfile` predicates.

The current conclusion is that this is a certificate-to-paper-to-Lean verification obligation, not a demonstrated flaw in the theorem. Auxiliary weights and every integration-by-parts derivative order still need exact tracing.

### Independent verifier audit

`research/INDEPENDENT_VERIFIER_AUDIT.md` records a static audit of the separate repository `JCMax1A1/ns-cert-verifier` at revision `6a7d031790627cfe888615526d04f6445b752c85`. It reports potential problems:
- interval equality converts endpoints to binary floats;
- interval multiplication selects endpoints with ordinary Python ordering;
- several checks test field presence rather than the full mathematical condition;
- an invertibility Boolean is accepted as input;
- pytest and python-flint were unavailable in the audit environment;
- no actual Alpöge–Buckmaster certificate was available.

This audit is explicitly static and does not refute the blow-up theorem. Reproduce each finding against the exact verifier source and test suite before relying on it.

## 8. Priority research programme

1. **Pin the source artifacts.** Record exact PDF hash, Git commit, Lean toolchain, Mathlib revision, certificate hash, verifier revision, and every dependency.
2. **Build the paper-to-Lean theorem map.** For every theorem and definition, record the paper statement, formal statement, proof declaration, and any conversion theorem.
3. **Obtain the numerical certificate.** If unavailable, record the public request and do not invent or infer the data.
4. **Rebuild the patched Lean package.** Use the pinned toolchain and clean cache; run all comparator checks and record full logs.
5. **Audit the verifier.** Eliminate floating-point comparisons, use rigorous Arb/FLINT interval operations, validate the complete schema, and check every coupled inequality and matrix property.
6. **Complete the interface audit.** Map all paper multiplier definitions to exact Lean join predicates and certificate fields; verify normal traces and derivative orders.
7. **Audit the analytic profile theorem.** Check the self-similar transformation, periodicity up to isometry, pressure, far-field decay, weak-to-smooth regularity, and uniqueness/continuation implications.
8. **Independently reproduce the certificate.** If the data are released, verify from clean inputs using a second implementation or independently written checker.
9. **Run a separate construction track.** Search for profiles with validated numerics and prove all truncation, tail, inverse, and perturbation bounds.
10. **Maintain a falsifiable ledger.** Every issue must end in a proof, a counterexample, a verified bound, or a clearly stated open obligation.

## 9. Sources and reference links

### Official problem and status
- Fefferman's Clay problem description: https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf
- CMI announcement (11 September 2026): https://www.claymath.org/news/navier-stokes-announcement/
- CMI official problem page: https://www.claymath.org/millennium/navier-stokes-equation/
- CMI 2026 updates: https://www.claymath.org/year_type/2026/

### 2026 claims and verification
- OpenAI paper: https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf
- OpenAI Lean repository: https://github.com/openai/NavierStokesAndEuler
- Alpöge–Buckmaster paper and Lean repository: https://github.com/tristanbuckmaster/navier-stokes
- Tao's initial assessment: https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/
- Bastounis–Circelli–Hansen critique: https://arxiv.org/abs/2610.08144
- Lei–Ren forced construction: https://arxiv.org/abs/2611.41379
- Hou–Wang–Yang unforced Leray–Hopf nonuniqueness: https://arxiv.org/abs/2509.25116
- George et al. Lean formalization of Hou–Wang–Yang: https://arxiv.org/abs/2612.04720
- HouGroup2026 numerical verification repository: https://github.com/HouGroup2026/3d-navier-stokes-nonuniqueness
- Buckmaster–Coiculescu–Li unforced Leray–Hopf nonuniqueness preprint: https://hexagonmath.org/2611.00143v1

### Regularity and nearby results
- Lei–Ren (2024): https://doi.org/10.1016/j.aim.2024.109654
- Cheskidov–Dai (2025): https://doi.org/10.1017/S0013091525100813
- Feng–He–Wang (2026): https://doi.org/10.3934/dcdsb.2026048
- Ma–Xiong–Zhao (2026): https://arxiv.org/abs/2609.34637
- Younsi (2025): https://doi.org/10.1016/j.rinam.2025.100590
- Córdoba–Martínez-Zoroa–Zheng (2026): https://doi.org/10.1007/s00205-026-02198-0

**Bottom line:** the immediate high-value task is not to assume the unforced claim is true or false. It is to complete the end-to-end certificate → profile → exact solution → blow-up audit, while maintaining an independent construction and regularity track.
