# Navier–Stokes continuation checkpoint — 2026-12-07 05:58 UTC

## Objective and integrity
Continue the master programme toward an independently verified finite-time blow-up result for the unforced classical 3D Navier–Stokes equations from smooth, divergence-free, finite-energy data. No blow-up theorem is claimed. Forced, Euler, modified-equation and weak-solution nonuniqueness results remain separate.

## Mathematical improvements merged and pushed
Parent branch: `research/master-prompt-navier-stokes-blowup-20261205` on the fork.
- `0d454b2` — audit showing the Alpöge–Buckmaster public Lean symmetry interface does not imply fixed-time inversion parity. Added an explicit smooth compactly supported divergence-free half-turn-equivariant, inversion-even witness. This is a non-implication result about the abstract interface, not a refutation of the candidate.
- `6762ede` — derived a conditional Fourier-mode parity rule when an odd power of the candidate's half-period spatial isometry equals (-I). The combined relation is (U_j(s+1/2,-x)=-U_j(s,x)), giving Fourier coefficient parity (U_{j,m}(-x)=(-1)^{m+1}U_{j,m}(x)). A quadratic resonant pressure source from modes (m,n) is forced to vanish only when (m+n\not\equiv j+k-1\pmod 2). For the time average, the leading ((j,k)=(1,1)) resonance is excluded, while some higher-order resonances remain parity-allowed.
- Exact integer checker `research/check_dss_spacetime_parity_fourier_rule.py`: PASS on 20,736 cases. This verifies parity bookkeeping only, not a PDE profile or Fourier convergence.
- Both commits are pushed to `fork/research/master-prompt-navier-stokes-blowup-20261205`; child audit branch `research/ab-symmetry-parity-interface-audit-20261207` is also pushed.

## External certificate/verifier status
Fresh GitHub issue checks:
- Upstream issue #7 updated 2026-12-07 00:24 UTC; still open.
- Issues #8 and #9 remain open; no documented certificate serialization, complete file manifest, or public certificate bytes have been established.
- The independent verifier is still a partial interface, not a full Appendix B verifier. Current audit records outstanding coverage for residual/decay/layer decomposition, multiplier and fixed-point fields, weak-topology closure, full symmetry data, S dictionary, adjoint fields, matrix contents, individual d_j values, and hash provenance. A 128-bit label does not repair missing predicates.
- The published verifier head cited in issue #7 is `6a7d031`; earlier constructor-collapse issue was fixed, but the audit still records float-based interval equality and non-certified interval hull/nonzero checks. This remains source-level audit, not a run against the missing certificate.

## Moana and fleet
- X48 `ip-10-75-48-97`: online; 1/5/15-minute load observed as 7.93 / 453.18 / 1773.40, root 7% used. Existing Java/Git activity is heavy. No additional compute or bulk repository operations.
- X24 candidate `ip-10-74-16-72`: online; load 27.51 / 28.74 / 34.97, root 78% used (35 GiB free), many active Java/Git/Python jobs. Existing reconciliation reports severe I/O pressure. Admission HOLD.
- `lanai2`: online and lightly loaded, but canonical X24 worker identity/admission not authenticated.
- `ip-10-74-16-24` and `ip-10-74-16-152`: offline.
- Moana coordinator services are inactive on X48. No signed worker identity/lease, VPC route receipt, scheduler dispatch receipt, or subagent launcher is available. Do not infer zero AWS egress from RFC1918 addresses.
- Read-only Moana V112 canonical-four-worker roster validator tests: 12/12 PASS on lanai2. It remains diagnostic-only; admission and dispatch flags remain false. The policy's one-core, low-priority, single-task envelope and immutable user-space module lifecycle remain appropriate. No Moana runtime or AWS network configuration was changed.

## Tests and limitations
- Exact parity checker: PASS, 20,736 cases.
- Moana V112 roster validator: 12/12 PASS.
- A SymPy symbolic recheck was attempted on lanai2 but SymPy is not installed; no dependency was installed. The divergence and transformation identities are derived explicitly in the note.
- No Lean build, certificate replay, full verifier run, CPU-heavy build, subagent delegation, or worker dispatch was performed.
- Existing dirty worktrees and processes were preserved. The separate master-prompt worktree was clean after the two commits.

## Next smallest falsifiable tasks
1. Obtain the actual AB certificate bytes, canonical serialization and symmetry generator matrices; test whether an odd power of the half-period generator equals (-I).
2. If so, instantiate the mode-dependent pressure-resonance rule against the actual homogeneous coefficients, with convergence and remainder control. Otherwise retain only the general Floquet/isometry relation.
3. Continue the verifier audit with exact Arb semantics and full Appendix B predicate coverage, but do not call it a certificate verification until the actual data are available.
4. Keep fleet dispatch HOLD until all canonical X24 workers, signed identity, route, lease, cgroup and resource receipts are present.
