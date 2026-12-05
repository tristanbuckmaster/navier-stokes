# Navier–Stokes session update — 2026-12-05

**Pass focus:** critical-tail cutoff drift identity, Git publication verification, and Moana/X24 admission audit.

## Mathematical work
- Generalized the leading similarity-drift cancellation from the 3D critical tail to dimension (d) and homogeneous velocity decay (r^{-\alpha}).
- Under the uniform asymptotic and (\beta=d-2\alpha>0), derived (D_R/E_R\to-\beta) and the combined drift coefficient ((1-\alpha)/2).
- The critical exponent (\alpha=1) cancels the leading term in every dimension covered by the power-tail assumptions.
- Added exact-rational regression cases for several dimensions and exponents, and explicit rejection of the logarithmic endpoint (\beta=0).

## Verification
The following checks passed on X48:
- `check_cutoff_drift_cancellation.py`
- `check_cutoff_dilation_flux_coefficient.py`
- `check_periodic_profile_energy_balance.py`
- `check_periodic_profile_enstrophy_balance.py`
- `check_periodic_profile_enstrophy_cutoff.py`
- `check_critical_mixed_norm_scaling.py`
- `check_derivative_mixed_norm_scaling.py`
- `git diff --check`

Commit: `3b5ef83ad44b86fdb75a1a7a06024d77e868284e`  
This commit is already an ancestor of the published PR #8 head `955e8e56891d99d46873955b5ca8e39100f7783c`. PR #8 remains OPEN and GitHub reports it CONFLICTING with base `main`; no CI checks are reported. No merge into main is claimed.

## Fleet and Moana observations
- X48 coordinator host `ip-10-75-48-125` is online, 64 logical CPUs.
- Three X24 hosts are reachable: `ip-10-74-16-24` (96 CPU, ARM64), `ip-10-74-16-152` (96 CPU, ARM64), and `ip-10-74-16-123` (64 CPU, ARM64). The X24-4 workspace is mounted under X48 at `/srv/x24-4`.
- X24-02 has an existing Navier–Stokes working branch with concurrent uncommitted changes. Those files were not modified.
- Moana's staged role policy describes X24-02 as the sole compute candidate and other workers as staging/diagnostic/control-plane roles. The authenticated worker identity file and a fresh signed coordinator admission snapshot were not available in the inspected X24-02 home/config paths. No worker was claimed or dispatched.
- Moana `work doctor` on X48 failed closed: `scratch_root must be an existing absolute non-root directory`.
- Moana `summary` could not load the default data root because a legacy markdown file is present under `data/batches/` where the event store expects batch manifests. The authoritative tracker root was not located in the inspected mounts. No tracker state was modified.
- Zig is not installed on X48. The observed work was exact-rational, low-CPU checking; no Python process approached 100% CPU, so no rewrite to Zig was justified.

## Remaining blockers / next actions
1. Resolve Moana's authoritative data root and scratch-root configuration, then rerun read-only health/identity/queue preflight.
2. Obtain a fresh signed coordinator snapshot and worker identity matching the enrolled policy before any X24 compute claim. Do not bypass the staged fail-closed policy.
3. Review and resolve PR #8's base-branch conflicts in an isolated worktree; verify CI before merge.
4. Continue from the two-term critical-tail expansion already under investigation on X24-02, without overwriting its uncommitted work.
5. Obtain and independently reproduce the Alpöge–Buckmaster numerical certificate and interval-arithmetic verification; the current cutoff identity is not a blow-up construction.

**Claim limit:** This pass produced a conditional asymptotic identity and reproducible algebraic checks. It did not prove finite-time blow-up or global regularity.
## Second mathematical improvement
- Added `CRITICAL_LOG_REMAINDER_ENDPOINT.md` for the endpoint two-term tail `W=r^-1 A+r^-2 B+o(r^-2)`.
- Derived the logarithmic asymptotic `E_R+D_R = 2 log(R) integral_{S^2} A·B + o(log R)` under explicit uniform remainder and bounded-interior hypotheses.
- The sign is determined by the angular cross-correlation; if it vanishes, the next asymptotic term is required. This is a conditional lemma, not a blow-up result.
- Published as commit `7d0be90` on the existing research branch.
