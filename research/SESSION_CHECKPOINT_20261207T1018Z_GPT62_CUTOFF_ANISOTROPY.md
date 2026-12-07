# Research checkpoint — 2026-12-07 continuation

## Mathematical increment

Added `research/DSS_CUTOFF_ANISOTROPY_LINEAR_AND_LOG_DIVERGENCE_20261207_GPT62.md`.

The prior compact-core quadrupole note identified the truncated anisotropy
\[
D(R)=\int_{|x|<R}(W_3^2-\tfrac12(W_1^2+W_2^2))\,dx
\]
but left its noncompact-tail growth classes open. The new note derives the exact shell identity and, under the explicit two-term tail expansion
\[
W=r^{-1}a(\log r,\omega)+r^{-2}b(\log r,\omega)+O(r^{-3}),
\]
obtains
\[
D'(R)=A(\log R)+R^{-1}B(\log R)+O(R^{-2}).
\]
For periodic similarity-time coefficients, the leading integral is \(R\mathcal A(\log R)+O(1)\), where \(\mathcal A'+\mathcal A=A\) is periodic. Thus even zero period mean of \(A\) does not remove the order-\(R\) oscillatory term; the entire leading angular coefficient must vanish pointwise in phase to expose the next logarithmic term. If it does, the next growth is \(\bar B\log R+O(1)\).

This corrects the earlier overly coarse classification: generic \(r^{-1}\) tails yield linear cutoff anisotropy, not merely logarithmic growth. It also supplies a falsifiable phase-resolved test for any certified DSS profile. The result is conditional asymptotic bookkeeping only; it is not a Navier–Stokes profile theorem or blow-up proof.

## Validation

- 200 similarity phases: checked the periodic resolvent identity \(\mathcal A'+\mathcal A=A\).
- Direct midpoint radial quadrature at four radii: checked \(\int_1^R A(\log r)dr=R\mathcal A(\log R)-\mathcal A(0)\), maximum error below \(2\times10^{-8}\).
- Checked the logarithmic mean/periodic remainder identity for the next-order coefficient.
- These are numerical algebraic smoke tests, not interval certification.

## Git publication

- Repository: `/home/ubuntu/navier-stokes-upstream`
- Branch: `research/dss-toroidal-pressure-cutoff-20261207-gpt62`
- Commit: `e35269a9` — `research: correct DSS cutoff anisotropy divergence hierarchy`
- Published branch: `fork/research/dss-cutoff-anisotropy-linear-log-20261207-gpt62`
- Existing worktree contained 89 dirty paths from concurrent work; only the new uniquely named note was staged and committed.
- Push to the existing branch name was rejected non-fast-forward, so the improvement was published to a new unique branch rather than overwriting or force-pushing concurrent work.
- No merge performed; unrelated dirty paths remain untouched.

## Fleet / Moana

- `ip-10-75-48-97` is confirmed as auxiliary `m8gd.16xlarge`, not the canonical X48 hub. It has 64 effective CPUs and 6% root-disk use in the latest observation, but its aggregate load history is anomalous and Moana I/O-PSI guard previously failed.
- Canonical X48 `gary-i8g48` is online but currently has load average about 160 and multiple concurrent Git fetch/index-pack/maintenance and ChatGPT processes. Do not add heavy work.
- X24 `ip-10-74-16-72` is online but root filesystem is 100% full and several concurrent Git processes are active. No writes, builds, or compute there.
- X24 `.152` and `.24` are offline. Fourth X24 identity unresolved.
- Moana fleet discovery records staging-only, dispatch disabled, subagents disabled, no signed worker crosswalk, no active lease, no signed private VPC transfer receipt, and no authenticated subagent lifecycle endpoint. No worker dispatch or cross-VPC transfer attempted.
- Moana Kernel remains a user-space design: Python reference/orchestration, Zig plugins behind a versioned C ABI, immutable swaps at quiescent task boundaries, cgroups, signed artifacts, differential tests, canary and rollback. No self-modifying code or executable-page patching.

## Duration

This checkpoint does not claim a one-hour run. Work was constrained to read-only fleet checks, one small analytical note, and bounded algebraic smoke tests. Continue only when the canonical coordinator and worker admission gates are independently satisfied.
