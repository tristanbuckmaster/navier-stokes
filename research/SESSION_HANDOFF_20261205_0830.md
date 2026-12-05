# Navier–Stokes research session handoff — 2026-12-05 08:30 UTC

## Primary objective
Continue the unforced three-dimensional incompressible Navier–Stokes finite-time singularity investigation. Do not conflate forced singularity constructions, unforced profile claims, numerical evidence, formal theorem statements, and independent certificate verification.

## Mathematical improvements merged

1. **Joint support/second-moment strain-superlevel bound** — PR #62, merged 2026-12-05. Given \(0\le c<\kappa\le M\), \(0\le X\le M\), \(\mathbb E X\ge\kappa\), and \(\mathbb E X^2\le Q\), the sharp abstract lower bound is
   \[
   \mu(X>c)\ge\max\left\{\frac{\kappa-c}{M-c},
   \frac{(\kappa-c)^2}{Q-\kappa^2+(\kappa-c)^2}\right\}.
   \]
   This improves the standalone Cauchy–Schwarz estimate for \(c>0\). The two-point extremizer proves optimality from these moment/support data alone. It does not provide a PDE bound for \(Q\).

2. **Sobolev control of the enstrophy-weighted strain second moment** — PR #72, merged 2026-12-05. Under smoothness, decay, divergence-free Plancherel identities, and finite time suprema \(A_*=\operatorname*{ess\,sup}_s\|\nabla\Omega\|_2^2\), \(B_*=\operatorname*{ess\,sup}_s\|\Omega\|_2^2\), the Sobolev estimate gives
   \[
   Q\le\frac{C_\Omega^2C_S}{2}
   \sqrt{A_*B_*}\,\frac{\bar A}{\bar B}.
   \]
   This is a conditional upper bound; deriving useful \(A_*,B_*\) bounds from the profile equation or certificate remains open.

3. **Trace-free strain spectral sharpening** — PR #76, merged 2026-12-05. For symmetric trace-free \(3\times3\) strain,
   \[
   \lambda_{\max}(S)^2\le\frac23|S|_F^2,
   \]
   with sharp equality at eigenvalues proportional to \((2,-1,-1)\). This sharpens the preceding Sobolev second-moment prefactor by \(2/3\). The exact-rational regression checked 121 trace-free eigenvalue triples and the sharp equality case.

The PR #38 cutoff-scaling branch was closed as a duplicate after the target subleading-tail branch independently received the same exact-rational checker and audit document while the PR was in flight. No duplicate merge was made.

## Repository and verification
- GitHub repository: MatthewUtzig/navier-stokes; upstream remote: tristanbuckmaster/navier-stokes.
- All three PRs above are merged to the fork's main.
- Exact-rational regressions and Python byte-compilation passed for the new files.
- These are necessary/conditional estimates, not a constructed profile, proof of blow-up, or proof of global regularity.

## Fleet and compute admission
- The verified x48 research hub is ip-10-75-48-125 (ARM64, 64 CPUs).
- Three x24 candidates were reachable: ip-10-74-16-24, ip-10-74-16-123, and ip-10-74-16-152. The fourth requested canonical x24 worker was not positively identified.
- Moana's pinned Python release and validation tests exist on ip-10-74-16-152, but no authenticated worker config/coordinator health is available. The replica-set preflight reports local_compute_authorized=false and worker_jobs_submitted=0.
- Kukulu worker config is absent; only a coordinator CA certificate was found on one x24 candidate. The x48 host also lacks the configured Moana tracker/CLI endpoint.
- No worker was enrolled, no credentials were fabricated, no VPC transfer was assumed, and no compilation was dispatched. Do not bypass the Moana/Kukulu admission gate.
- Existing Git fetch/pack and research processes were left untouched. No large numerical job was launched. Zig/assembly conversion was not warranted by the lightweight exact-rational tests.

## Next decisive steps
1. Restore the authenticated Moana coordinator/tracker and Kukulu worker enrollment through the documented provisioning flow. Verify canonical x24 identities, signed health, resource admission, scratch mount, and private-VPC route evidence before delegation.
2. Obtain the actual Alpöge–Buckmaster numerical certificate, exact serialization/hash manifest, and interval-arithmetic verifier. The public repository's formal package alone does not contain the certificate or external Arb/FLINT check.
3. Use the sharpened \(Q\) bound only after obtaining rigorous \(A_*,B_*,\bar A,\bar B\) bounds under the same full-period profile assumptions. Compare it with the complementary cap-free Sobolev strain-moment closure already indexed in README.
4. Reconcile every paper estimate with the Lean theorem and certificate fields; a successful Lean build does not verify an absent external numerical certificate.

**Session-duration caveat:** this continuation did not run for a full hour. No unattended research process was left running.
