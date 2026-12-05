# Navier–Stokes research continuation — 2026-12-05 08:15 UTC

## Session outcome

Three research improvements were merged into `MatthewUtzig/navier-stokes` main during this session:

| PR | Merge commit | Result |
|---|---|---|
| [#28](https://github.com/MatthewUtzig/navier-stokes/pull/28) | `084cd0e33bc8faff2f2306ad1f8aa1b3382a9f03` | Real-exponent strain-excess moment audit; proved the cutoff hierarchy is dominated by Jensen |
| [#33](https://github.com/MatthewUtzig/navier-stokes/pull/33) | `d48bee7224e2f6c1e84d4d0eb65fc903a7f32ed5` | Enstrophy-weighted time strain bounds, including the vorticity/principal-strain alignment defect |
| [#35](https://github.com/MatthewUtzig/navier-stokes/pull/35) | `ce242071a48f74ee5429564349f6b14b95a41bfe` | Exact-rational CSV diagnostic for weighted time-profile data |

The relevant exact-rational regression checks and the weighted diagnostic's four unit tests passed. The CLI was also exercised on a two-sample rational CSV fixture. These checks validate the algebra and program behavior, not a continuous profile or a blow-up theorem.

## Mathematical findings

1. The integrated (p)-moment lower bound
   [
   int X^p|\Omega|^2\geq p\nu A\delta^{p-1}-(p-1)B\delta^p
   ]
   is dominated by Jensen's bound
   [
   \int X^p|\Omega|^2\geq B(\nu A/B)^p.
   ]
   The cutoff hierarchy is therefore a consistency check, not a stronger obstruction.

2. The time-local vorticity-enstrophy identity can be multiplied by any nonnegative (C^1) weight (w(B(s))). Periodicity cancels the weighted derivative term exactly.

3. Including the scalar alignment defect
   [
   D(s)=\int(\lambda_{\max}(S)|\Omega|^2-\Omega\cdot S\Omega)\,dy\geq0
   ]
   gives a family of weighted strain-superlevel constraints. The (w(B)=B^{-1}) case measures dissipation/enstrophy and alignment/enstrophy correlations across similarity time.

4. A reusable exact-rational CSV diagnostic now evaluates these necessary inequalities on time-sampled candidate-profile summaries. It explicitly does not certify quadrature, interpolation, spatial tails, or the global strain cap.

## Repository and proof-certificate status

The upstream repository `tristanbuckmaster/navier-stokes` was fetched and inspected at commit `ad53419de079eb8f95f60313473374624a348546`. Its README still states that the numerical certificate and the separate interval-arithmetic verifier are not included; the paper is present, as is the Lean package. No certificate-like data artifact was found in the upstream tree. The README also says the patched Lean package had not been rebuilt. No full Lean build was launched because it is a large, resource-intensive build and the fleet admission path is not ready.

The repository currently contains mathematical audits and verification scripts, but no candidate-profile solver or validated time-resolved profile dataset was found. The weighted diagnostic is therefore prepared for future profile data, not yet applied to an actual blow-up candidate.

## Fleet and Moana/Kūkülü status

All four pinned x24 workers and the x48 hub were reachable during inspection. At approximately 08:14 UTC:

- x24-01 (10.74.16.152): load average about 35; Kūkülü wrapper and Moana release present, but only the coordinator CA file exists in the Kūkülü config directory; worker config absent; Moana worker and coordinator services inactive.
- x24-02 (10.75.48.125): load average about 33; research checkout present; Moana/Kūkülü config directories absent; both services inactive.
- x24-i8g (10.74.16.123): load average about 1.3; Moana/Kūkülü config directories absent; both services inactive.
- x24 coordinator compute (10.74.16.24): load average about 9.3; Moana/Kūkülü config directories absent; both services inactive.
- `/mnt/voltmp` is absent on all four inspected x24 hosts.
- The x48 local Kūkülü policy is configured for one CPU slot per admitted job and strict memory, scratch, PSI, and wall-time limits.

No delegated or CPU-heavy numerical jobs were launched. No worker credentials were fabricated, no hash-pinned release was modified, and no unauthenticated or uncoordinated transfer was attempted. Moana admission, scratch-backed job execution, and VPC-only worker synchronization remain blocked pending the proper worker configurations, coordinator service, and scratch mounts.

## Next research actions

1. Obtain the released numerical certificate and the exact interval-arithmetic verifier; independently reproduce the Appendix B checks.
2. Build or recover a candidate-profile solver that exports time-resolved (A(s),B(s),D(s)), strain superlevel mass, and validated spatial-tail bounds.
3. Apply the weighted diagnostic to actual candidate data with outward-rounded quadrature and global cap enclosures.
4. Seek a profile-specific estimate independent of the first-moment/Jensen argument; avoid further algebraic moment integrations that cannot improve Jensen.
5. Restore Moana/Kūkülü worker admission and VPC scratch mounts before distributing computation across x24 workers.

## Scope and status

No finite-time blow-up theorem, new exact singular solution, or global-regularity theorem was established in this session. All new mathematical inequalities are conditional necessary constraints for the stated smooth, decaying, periodic profile class.
