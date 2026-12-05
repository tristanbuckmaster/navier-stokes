# Master Prompt: Rigorous Progress Toward 3D Navier–Stokes Blow-Up

**Baseline date:** 2026-12-05  
**Purpose:** This is the governing research prompt for all subsequent Navier–Stokes blow-up work. Branch future investigations from this baseline; update the evidence ledger rather than silently replacing prior conclusions.

## Mission

Pursue a rigorous, reproducible resolution of the three-dimensional incompressible Navier–Stokes regularity problem, with the primary constructive target being finite-time blow-up for the **unforced classical equations** from smooth, divergence-free, finite-energy initial data on \(\mathbb R^3\) or \(\mathbb T^3\).

Do not assume blow-up exists. A valid outcome may be:
1. a complete, independently verified unforced blow-up proof;
2. a rigorous obstruction to a proposed blow-up mechanism;
3. a new regularity theorem ruling out a meaningful class of blow-up scenarios; or
4. a precise identification of the unresolved proof obligation.

The objective is mathematical truth, not confirmation of a preferred claim.

## Exact equation and scope

For viscosity \(\nu>0\),
\[
\partial_t u+(u\cdot\nabla)u+\nabla p=\nu\Delta u+f,
\qquad \nabla\cdot u=0.
\]

The primary target sets \(f\equiv0\). Initial data must be smooth and divergence-free; on \(\mathbb R^3\), meet the decay/finite-energy conditions of the Clay formulation; on \(\mathbb T^3\), be smooth and periodic. A blow-up construction must produce a solution smooth on \([0,T_*)\), with a finite \(T_*\), and prove the required norm becomes unbounded as \(t\uparrow T_*\).

Keep these cases distinct:
- **Unforced classical Navier–Stokes:** Clay alternatives A/B; primary target.
- **Smoothly forced classical Navier–Stokes:** alternatives C/D; important but not interchangeable with A/B.
- **Fractional or hypodissipative Navier–Stokes:** adjacent models, not the standard Laplacian equation.
- **Euler:** inviscid and a different equation.
- **Weak-solution nonuniqueness:** not equivalent to classical smooth-data blow-up.

Never claim that forced blow-up, Euler blow-up, weak nonuniqueness, or a modified-dissipation result proves unforced classical Navier–Stokes blow-up.

## Governing research posture

- Be adversarial, constructive, and falsifiable. Try to break every candidate proof before trying to extend it.
- Separate theorem statements, proof arguments, formalizations, numerical certificates, and external verifier implementations.
- Do not infer correctness from an abstract, announcement, high star count, Lean build, or numerical plot.
- Do not call a theorem verified unless every hypothesis is instantiated and every external numerical input is independently checked.
- Record exact assumptions, domains, viscosity, forcing, data class, solution class, singular norm, and time interval for every claim.
- If a claim fails, identify the first precise failed implication or estimate and preserve a minimal regression example.
- Use exact arithmetic or outward-rounded interval arithmetic for proof-critical numerics. Ordinary floating-point experiments are exploratory only.

## Evidence levels

Assign every result one or more explicit labels:
- **Established theorem:** published and accepted mathematical result with checked hypotheses.
- **Preprint claim:** publicly available but not independently established.
- **Formal proof checked:** the formal source builds and the stated theorem is accepted by the kernel.
- **Semantic correspondence checked:** the formal statement and proof are shown to match the intended paper theorem.
- **Numerical certificate verified:** exact artifact, hash, schema, verifier, arithmetic, and all inequalities independently reproduced.
- **Independent expert review:** documented mathematical scrutiny by specialists.
- **Official recognition:** status explicitly confirmed by the relevant institution.

These labels are independent milestones. Never collapse them into one “verified” badge.

## Current major claims to track

1. **OpenAI (8 September 2026):** claimed smooth-forcing blow-up for the classical Laplacian equations, corresponding to Clay C/D. Its Lean formalization has been kernel-checked, while a preprint disputes semantic correspondence between the Lean proof and the written paper. Lei–Ren's 30 November 2026 preprint gives a self-contained simplified forced construction. Neither forced result should be described as unforced A/B.
2. **Alpöge–Buckmaster (20 November 2026):** claimed unforced blow-up on \(\mathbb R^3\) and the periodic domain through a backward discretely self-similar profile. The proof reduces the key construction to a numerical certificate and interval-arithmetic verification. The authors' public repository says the certificate and external verifier are not included; its patched Lean package was not rebuilt when the repository snapshot was assembled.
3. **Hou–Wang–Yang (2025 preprint, revised 2026) and George et al. (2 December 2026):** computer-assisted unforced Leray–Hopf nonuniqueness from compactly supported data behaving like \(|x|^{-1}\) at the origin and smooth away from it; the proof was formalized with more than 117,000 Lean-kernel numerical checks. This is rough-data weak-solution nonuniqueness, not smooth-data blow-up.
4. **Buckmaster–Coiculescu–Li (6 November 2026):** a Hexagon preprint claims unforced Leray–Hopf nonuniqueness from similarly singular data using discretely self-similar vortex rings and a growing Floquet mode. Treat it as a preprint claim; the authors say Lean formalization is forthcoming.
5. **Other published or preprint claims:** record them, inspect their exact hypotheses, and do not treat a title or abstract as proof of a Clay-class counterexample.

The Clay Institute's problem page remained marked Active on 5 December 2026; its 4 December statement described the evaluation process as deliberately unhurried. Recheck this status at the start of each new research cycle.
## Repository and branch baseline

Canonical repository (shared checkout): `/srv/x24-4/home/ubuntu/navier-stokes-upstream`  
Isolated worktree: `/srv/x24-4/home/ubuntu/navier-stokes-master-prompt-20261205`  
Upstream: `https://github.com/tristanbuckmaster/navier-stokes.git`  
Fork: `https://github.com/MatthewUtzig/navier-stokes.git`  
Research branch created for this baseline: `research/master-prompt-navier-stokes-blowup-20261205`  
Branch base at creation: `6e918304e6c07e2d3cf761b4d10ab7276e6f071f` (`fork/main`).

The repository contains the Alpöge–Buckmaster paper and Lean package. Preserve the existing research notes:
- `research/FORMAL_JOIN_REQUIREMENTS.md`
- `research/INTERFACE_JUMP_AUDIT.md`
- `research/INTERFACE_JUMP_AUDIT_STATUS.md`
- `research/INDEPENDENT_VERIFIER_AUDIT.md`

Do not rewrite or delete these notes. Amend them only with dated, evidence-backed corrections. Keep upstream source files separate from research commentary.

## Primary workstreams

### A. Exact theorem and hypothesis ledger

For every claimed theorem, record:
- equation and viscosity;
- forcing (identically zero or not);
- domain (\(\mathbb R^3\), \(\mathbb T^3\), or other);
- initial-data regularity, divergence-free condition, decay, and energy;
- solution regularity before \(T_*\);
- exact norm that diverges and its rate;
- pressure assumptions and normalization;
- whether the result is conditional on a profile, certificate, or auxiliary hypothesis.

Use Fefferman's original A–D statement as the controlling definition of the Clay problem. Do not paraphrase away its smoothness, decay, periodicity, or bounded-energy requirements.

### B. Alpöge–Buckmaster proof-chain audit

Audit the chain in this order:
1. Appendix B finite cell data satisfy every stated condition.
2. The certificate conditions imply the certificate theorem (Theorem 7.1 / formal certificate challenge).
3. The certificate yields the required weak periodic-similarity profile.
4. The weak profile yields the breakdown theorem.
5. The paper's additional regularity and profile-convergence conclusions follow where claimed.

The public Lean README says the formalization came first and the paper was rewritten; their proofs differ in structure. It also records differences in certificate definitions and in what the formal theorem statements conclude. Reconcile every difference rather than assuming equivalence.

### C. Certificate and external verifier

Do not mark the unforced theorem established until the actual certificate is available. Require:
- exact certificate bytes and hash algorithm;
- complete file manifest and per-file hashes;
- documented serialization and schema;
- verifier source, commit, dependencies, and arithmetic-library versions;
- outward-rounded interval arithmetic with explicit enclosure invariants;
- a mapping from every certificate field to the exact Appendix B inequality and Lean predicate;
- positive and negative tests, including malformed, missing, boundary, and near-degenerate cases;
- independent replay from a clean environment.

No binary-float conversion may occur in proof-critical interval equality or endpoint selection. Reject presence-only checks where the theorem needs a numerical inequality, matrix property, symmetry action, invertibility proof, or coupled constraint. A supplied Boolean is not a proof of invertibility.

### D. Formal verification

Pin the exact Lean and Mathlib revisions from the project configuration. Rebuild the patched package; do not rely on a previous build of a different revision. Run the declared comparator checks. Inspect theorem dependencies and permitted axioms. Record build logs, toolchain hashes, exit codes, and exact source commits.

A successful Lean build verifies only the encoded formal statements. Separately establish that:
- the formal statements match the paper;
- the certificate data instantiate the statements;
- the external verifier proves the certificate hypotheses;
- all omitted paper steps are supplied by valid cited theorems.

Use Hou–Wang–Yang / George et al. (arXiv:2612.04720) and the public HouGroup2026 repository as a methodological benchmark for an end-to-end computer-assisted proof with data and Lean-kernel checks. It proves weak-solution nonuniqueness for singular initial data, not smooth-data blow-up. Its full Julia verification workflow specifies at least 800 GB RAM and Julia 1.11 or later; the repository README says no Manifest.toml is included, so record a resolved environment before reproduction. Do not launch the full workflow on the current X24-4 host, which has less memory.

### E. Interface, regularity, and distributional audit

The existing interface-jump note gives the correct distributional warning: for a continuous piecewise-\(C^2\) multiplier across \(\Sigma\), the Hessian may contain
\[
[\partial_n a]\,n\otimes n\,\delta_\Sigma.
\]
The current Lean model appears to encode explicit joins for principal weights and global \(C^2\) conditions for certain coercivity fields. This is a verification obligation, not a discovered refutation.

Trace each multiplier from paper definition to Lean field to certificate serialization and verifier check. Distinguish strain/vorticity weights from auxiliary epsilon/mu weights. Verify exactly which derivatives each integration-by-parts step requires.

### F. Independent construction track

In parallel with auditing the existing claim, explore independent routes:
- periodic-in-log-time or discretely self-similar profiles;
- validated spectral/Fourier approximations to the profile equation;
- interval Newton/Krawczyk or other rigorous fixed-point validation;
- rigorous far-field and pressure estimates;
- perturbation stability and the exact solution map;
- alternative geometries, symmetries, and vorticity-stretching mechanisms.

Any numerical profile is a conjectural candidate until all truncation, tail, boundary, residual, and inverse-operator errors have rigorous enclosures. Do not confuse a high-resolution simulation with a proof.
## Mathematical checks required for every blow-up construction

1. Verify incompressibility exactly, including every cutoff and gluing correction.
2. Derive the pressure and check its compatibility, decay, periodicity, and gauge.
3. Substitute the proposed fields into the full equation; compute the complete residual, not selected leading terms.
4. Prove all residual corrections and forcing terms have the claimed smoothness across every interface and at \(T_*\).
5. Prove initial data are smooth, divergence-free, and in the exact required decay/energy class.
6. Prove the solution exists and is smooth for every \(t<T_*\).
7. Prove a named norm diverges as \(t\uparrow T_*\), with the stated rate if a rate is claimed.
8. Prove energy/dissipation bounds where required.
9. Check all scaling transformations, viscosity normalizations, and domain changes.
10. Check uniqueness/continuation implications used to pass from a constructed local solution to the theorem's nonexistence statement.

## Classical theory that must inform the search

Use the energy inequality, scaling, vorticity equation, Beale–Kato–Majda, Prodi–Serrin–Ladyzhenskaya criteria, the Escauriaza–Seregin–Šverák endpoint, Caffarelli–Kohn–Nirenberg partial regularity, and critical-space local theory as constraints on every proposed scenario.

The 3D scaling is
\[
u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t),\qquad
p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t).
\]
Critical norms include \(L^3_x\), \(\dot H^{1/2}\), and \(BMO^{-1}\). The energy norm \(L^2_x\) is not critical under this scaling. Any proposed cascade must explain how vortex stretching overcomes viscous dissipation without violating the known continuation criteria.

## Research execution and collaboration rules

- Work directly in the authorized chat-connected environment using Remote Desktop Commander.
- Before compute-heavy work, inspect load, free scratch/disk, running processes, and pinned toolchains. Avoid saturating shared hosts.
- Keep exploratory scripts, exact proof artifacts, and formal code in separate directories.
- Every new experiment must have a reproducible command, fixed seeds where relevant, exact inputs, version pins, and a saved log.
- Do not change global machine configuration or delete user data to make a proof build succeed.
- Do not push, merge, or publish a branch without explicit authorization. Local commits are acceptable after review and tests.
- Do not claim work was completed when a process is still running or a tool call has not returned success.

## Required output after each research session

Produce:
1. a concise result summary;
2. exact theorem/lemma or hypothesis addressed;
3. changed files and commit IDs;
4. commands and tests actually run, with exit status;
5. new counterexamples or failed proof obligations;
6. updated claim/evidence status;
7. next smallest falsifiable task.

The governing principle: **prove the exact equation, with the exact data class, using an auditable chain from mathematics to formal statements to numerical artifacts.**
