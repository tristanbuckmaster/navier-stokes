# Master research session: signed Q5 receivers, curvature debt, D19, and Moana

Date: 2026-12-07 UTC. Canonical repository: MatthewUtzig/navier-stokes.

Session start: 04:48:47 UTC. Minimum-hour checkpoint verified at 2026-12-07 05:49:37 UTC. Active work elapsed 60.83 minutes from the recorded start; publication and review continue after this checkpoint.

## Outcome and evidence boundary

This session integrated successive mathematical and Moana improvements through individually reviewed pull requests. The main mathematical advance is a complete conditional reduction of the Q5 viscous terms to explicit swirl-curvature variance, followed by positive Hessian identities and exact signed-source receivers. The same session identified an impossible global centered-strain barrier and corrected its published explanation.

No finite-time blowup solution of the unforced three-dimensional Navier–Stokes equations is constructed. All finite-energy initial-data, same-solution source, normalization, persistence, and PDE continuation obligations remain explicit. The new analytic results are conditional R1 lemmas with R2 arithmetic controls; finite tests do not promote them to a completed PDE proof.

The master used all three available subagents: fleet_moana for fleet admission and zero-trace work, math_kernel for resource accounting and global/debt receivers, and pnp_transfer for finite certificate coverage, symmetry checks, and actual-source reconciliation. Independent proof/code review and exact remote blob binding preceded each merge. No direct push to main or force push was used. Concurrent main changes were preserved.

## Integrated contributions

The test column is the focused suite reported for that PR; overlapping dependency suites must not be added as a count of unique tests. Full reviewed heads and merge SHAs are in the companion JSON.

| PR | Contribution | Merge commit | Focused tests |
| --- | --- | --- | ---: |
| [#1514](https://github.com/MatthewUtzig/navier-stokes/pull/1514) | D19 finite inventory | a03326b1e047 | 17 |
| [#1515](https://github.com/MatthewUtzig/navier-stokes/pull/1515) | Moana IMDS transport | 127bee1870d6 | 17 |
| [#1517](https://github.com/MatthewUtzig/navier-stokes/pull/1517) | Moana aggregate resources | 5be3ccc09245 | 21 |
| [#1519](https://github.com/MatthewUtzig/navier-stokes/pull/1519) | Signed variable-coefficient Picone | 10e59b0243f6 | 12 |
| [#1521](https://github.com/MatthewUtzig/navier-stokes/pull/1521) | Complete typed D19 cancellation | 278b2f612164 | 4 |
| [#1522](https://github.com/MatthewUtzig/navier-stokes/pull/1522) | Integrated signed-source masses | 43ebc1bc1d17 | 10 |
| [#1530](https://github.com/MatthewUtzig/navier-stokes/pull/1530) | Exact nonpositive directions | 15e584555df1 | 12 |
| [#1531](https://github.com/MatthewUtzig/navier-stokes/pull/1531) | Global source allocation and dual | c115776f148d | 13 |
| [#1535](https://github.com/MatthewUtzig/navier-stokes/pull/1535) | Real D19 and screw cancellation | 03e628bfaa36 | 8 |
| [#1536](https://github.com/MatthewUtzig/navier-stokes/pull/1536) | Whole viscous curvature debt | a43073d94734 | 8 |
| [#1541](https://github.com/MatthewUtzig/navier-stokes/pull/1541) | Zero-trace strict positivity | 9c2d04e1bb4a | 12 |
| [#1543](https://github.com/MatthewUtzig/navier-stokes/pull/1543) | Exact strict negative-budget threshold | 766e0f02f75d | 11 |
| [#1546](https://github.com/MatthewUtzig/navier-stokes/pull/1546) | Positive Hessian and norm receiver | a6b01f80bc65 | 5 |
| [#1548](https://github.com/MatthewUtzig/navier-stokes/pull/1548) | General power and actual-input audit | 63bb252b9d1a | 7 |
| [#1550](https://github.com/MatthewUtzig/navier-stokes/pull/1550) | Separate pressure and nonnegative debt | ba8488cfae7c | 8 |
| [#1553](https://github.com/MatthewUtzig/navier-stokes/pull/1553) | Integrated zero-trace source certificate | 966f670d4a07 | 12 |
| [#1559](https://github.com/MatthewUtzig/navier-stokes/pull/1559) | High-power weighted Hessian debt | d2912b343351 | 6 |

The final high-power Hessian extension is separately validated by six local tests and independent analytic review; it is not included in the earlier 110-test X48 receipt.

## 1. The Q5 viscous terms now have a precise common debt

For the axisymmetric swirl quotient eta=u_theta/r, lifted strain A=u_r/r, and quartic measure rho=eta^4/Z, the canonical moment identity is
\[
m'=m^2+7\operatorname{Var}_4(A)+P+\mathcal V,\quad
m=-\langle A\rangle_4,\quad P=\langle\Pi-\eta^2\rangle_4.
\]

Under the stated regularity, decay and integrability hypotheses, define
\[
B=-\nu\,\frac{8\eta\Delta_5\eta+12|\nabla_5\eta|^2}{\eta^2}.
\]
The zero-set interpretation is proved in NS-11-CURVATURE, rather than assuming the quotient is pointwise meaningful everywhere. Integration by parts gives the exact identity
\[
\mathcal V=\operatorname{Cov}_4(A,B).
\]
Completing the square with the existing favorable strain variance yields
\[
m'\ge m^2+P-\frac{\operatorname{Var}_4(B)}{28}.
\]
This absorbs both viscous terms without retaining a strain-gradient or Laplacian-of-strain debt. It does not bound the resulting curvature variance along a solution.

A second exact identity supplies nonnegative spatial integrals:
\[
\int(8\eta\Delta_5\eta+12|\nabla_5\eta|^2)^2
=64\int\eta^2|D^2\eta|_F^2+80\int|\nabla\eta|^4.
\]
It leads, under separate bounded-amplitude and Hessian-L2 hypotheses, to
\[
\frac{\operatorname{Var}_4(B)}{28}
\le \frac{28\nu^2}{Z}\|\eta\|_\infty^2\|D^2\eta\|_2^2.
\]
No embedding of H2(R5) into L-infinity is assumed. The positive normalizer, amplitude bound and time-integrated Hessian norm remain independent analytic requirements.

The earlier suggested global barrier A+m>=a0>0 is impossible because its quartic weighted mean is zero. Its pointwise completed square remains valid on a local region; a localized use must also pay for the complement and cutoff terms. The corrected note and this session's index reconciliation make that distinction explicit.

## 2. General power and actual candidate inputs cannot be interchanged

The observer-explicit extension proves, for positive eta and real p>=2 under the stated integrability assumptions,
\[
B_p=-\nu\frac{2p\eta\Delta_5\eta+p(p-1)|\nabla\eta|^2}{\eta^2},
\qquad
m_p'\ge m_p^2+P_p-\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}.
\]

At p=365 the denominator is 2916, and the coefficients and expectations differ from the quartic observer. An exact anisotropic Gaussian snapshot was computed for both powers; it is an initial formula check, not a trajectory budget.

For p>=9, a further weighted integration-by-parts identity proves
\[
\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}
\le \frac{p^2}{2p-1}
\frac{\nu^2\|\eta\|_\infty^{p-2}\|D^2\eta\|_2^2}{Z_p}.
\]
At p=365 its coefficient is 133225/729. The sign condition starts exactly at p=9; it must not be extended to 4<=p<9 by dropping a positive term. This supplies a conditional high-power norm target, not the needed time budget.

The bounded actual-input audit found:

- A recovered p=365 launch package reports a compression lower bound greater than 5777/1000, but explicitly marks its seed identity as unreconciled with canonical main and its PDE source closure as unestablished.
- Canonical NS-11-S1 independently records absent original initial-data/source hashes and an unconfirmed final observer choice. Its sharp mass–moment normalizer is conditional on matching mass and moment data.
- The inspected pressure/Hodge package uses a stale AvenueCo fork pin and supplies no time-integrated pressure/negative-part/curvature caps.
- A canonical degree-10 pure-swirl seed uses a differently weighted quartic integral and A(0)=0. Its initial source slope cannot be pooled with the heat-filtered meridional p=365 launch as if both described one solution.
- No complete matching same-trajectory Picone input package was found in these bounded inspections. This is a bounded audit conclusion, not a claim that every file on every host was searched.

See NS-11-CURVATURE-P_OBSERVER_RECONCILIATION_20261207.md for exact source pins, formulas, assumptions, and the input/missing-obligation table.

## 3. Exact receivers retain signed information and expose strict targets

The variable-coefficient Picone lemma gives, for phi(s)=1 and phi(T)=0,
\[
m(s)\le\int_s^T\frac{|\phi'|^2}{a}-\int_s^T f\phi^2
\]
when a finite AC scalar satisfies m'>=a m^2+f. The source f may be signed; positive contributions are retained. A lower coefficient envelope enters through its reciprocal with the conservative direction. There is no derivative-of-a term.

The exact P1 optimizer accepts a convex minimum only after positive rational LDL pivots. Separate direction code constructs explicit negative or boundary-coupled null witnesses, then independently replays their costs. A discrete positive matrix is never treated as proof of continuous coercivity.

For time-integrated sources, the cell theorem is
\[
\int w f\ge \ell\max(0,L+D)-uD,\quad
0\le\ell\le w\le u,\quad \int f\ge L,\quad\int f_-\le D.
\]
The global extension allocates one shared negative budget and returns an independently checked primal-dual equality. Its frontier computes the exact strict budget threshold for a fixed witness. In the two-cell synthetic diagnostic, D<2/15 is sufficient; equality gives zero margin and is inconclusive for the endpoint-(1,0) receiver.

The split receiver preserves signed pressure P and nonnegative curvature debt E separately:
\[
\int\phi^2(P-E)\ge G_P(N)-(\max\phi^2)e,
\]
where N bounds total pressure negative mass and e bounds total nonnegative debt. A three-cell diagnostic gives strict margin 1/180, whereas the valid but coarser bundled bounds give -1/270. These are supplied rational examples, not measured NS data.

The zero-trace theorem is stronger in a different direction: every nonzero psi in H1_0 has strictly positive actual quadratic energy under finite scalar continuation. A nonpositive conservative upper bound, including exact zero, contradicts that continuation without any initial-value lower bound. Both pointwise-source and integrated/global-source adapters are merged. An identically zero witness is rejected; failure to find a witness never proves regularity.

## 4. P=NP transfer: complete finite certificates, not an assumed complexity result

No separate actual P=NP proof or solver artifact was identified in the bounded GitHub/worktree/fleet evidence. The usable transfer was to separate search from independently checkable finite certificates and bind the complete declared input inventory.

The D19 sidecar now enumerates every eligible unordered pair in a supplied typed finite inventory. It catches an omitted cancelling pair even if a claimed completeness flag is true. A complete six-field complex model then exhibits exact cancellation with all amplitudes nonzero.

The real extension imposes reality, D19 equivariance and the half-period screw relation explicitly. It contains 24 typed Fourier modes and 16 target pairs. The same positive amplitude parameters cancel the target coefficient at all three phase frequencies -2, 0 and 2. Cartesian and spherical derivative/projection routes agree.

This blocks an inference from individually nonzero couplings or symmetry to target noncancellation. The fields remain homogeneous and singular at the origin; no actual profile coefficients, finite-energy reconstruction, PDE tail bound or stability theorem is supplied. No P=NP statement is assumed or obtained.

## 5. Moana, X48, and the four-worker request

Two infrastructure fixes are merged:

1. Atomic aggregate CPU and memory reservation checks under the runtime lock. The reproduced bug admitted two one-CPU leases under a one-CPU total budget when concurrency was raised. Expiring a lease releases accounting capacity; it does not terminate a process.
2. Bounded direct link-local IMDS requests with environment proxies and redirects disabled, restricted methods/paths, and in-memory token handling. This is read-only preflight, not admission or dispatch.

X48 remained the integration hub. Host telemetry is not a signed canonical role identity. The live device inventory did not establish four admissible X24 compute workers, and no inter-instance artifact transfer or worker compute dispatch was initiated.

| Observed host | Observation time | Resource facts | Admission consequence |
| --- | --- | --- | --- |
| X48, 10.75.48.74 | Snapshot file mtime 04:56:16 UTC; exact capture time absent | i8g.48xlarge, 192 CPUs; CPU PSI avg10 0.03%, I/O PSI some/full 1.12/0.76%; /dev/shm about 793.8 GB available | Integration hub usable for bounded checks; the observed config path /srv/x48/home/x48-agent/.config/kukulu-fleet/worker.json was absent |
| 10.74.16.72 | 05:34:08.632 UTC | m8gd.24xlarge, 96 CPUs; load 18.37/32.08/61.22; CPU/I/O PSI avg10 zero; home 33.16 GB free of 2.400 TB, about 1.38% | Service inactive; storage headroom and identity/route/lease evidence prevent compute admission |
| 10.75.48.97 | 05:34:10.830 UTC | m8gd.16xlarge, 64 CPUs, not an X24; load 3683/3674/3234; CPU PSI some avg10 81.64%; root about 490.5 MB free | Storage/depot host heavily contended; no new work sent |
| Other recorded X24 candidates | Inventory checks during session | Offline | No dispatch or assumed role mapping |

Instance-type, VPC and AZ facts came from the earlier metadata audit; the 05:34 timestamps above identify separate resource probes.

X48 and the 64-core depot share VPC vpc-0b7cc71d868be429b and physical AZ use2-az2. The 96-core host is in VPC vpc-0cab561576fe835b1 in the same physical AZ. Its private gateway route alone does not establish a peering/TGW attachment or prove zero transfer charges. No such route was promoted into a signed admission assertion. The canonical heterogeneous role policy was preserved rather than relabeling four hosts as compute workers.

A bounded executable-name CPU attribution query on the saturated 64-core host exceeded its five-second timeout. It supplied no usable Python/Node/kernel attribution and was not repeated. No peer process was killed, restarted or modified.

The recorded bounded regression fixtures complete quickly; no general performance profile was obtained. No sustained bottleneck in this session's Python kernels was demonstrated, so no speculative Zig/assembly rewrite or runtime code swap was activated. The versioned Python/native Moana architecture remains available for a profiled, validated port.

## 6. Validation on the hub and independently

At exact merged commit 966f670d4a07e538b20a5cc96c2cd62b5f8c0d33, all eleven scalar/PDE receiver suites passed on X48: 110 tests. The unique 22-file export contained 135,676 bytes and matched every independently fetched Git blob. The run began at 05:40:24.484563 and ended at 05:40:28.578689 UTC, with one-CPU affinity, nice 19, thread limits of one, and a two-megabyte export ceiling. No full checkout or unrelated-process modification was used.

The raw receipt is NS_MASTER_X48_VERIFICATION_20261207.json, SHA-256 dce76995c0737eb00bd7dc3deda5a606cad2f8e5e1dea0d77c2910a5e343f7a4. It records the exact source hashes, individual commands, outputs and exit codes. The final p>=9 Hessian extension was merged later and has six separately reviewed local tests.

Additional separately recorded checks include 17 finite-inventory tests, 4 complete-model tests, 8 real-symmetry tests, 21 runtime tests and the 17-test IMDS suite. The D19 derivatives, source aggregation and symmetry identities were reviewed independently. Runtime and IMDS changes have their own X48 confirmations. The source notes distinguish local checks from X48 checks.

The initial full checkout was not used as validation evidence; a later fresh inspection at 05:43:20 found populated paths and it was preserved. The final hub check instead exported only the selected exact Git objects. No result is inferred from an empty terminal response or from a merely started process. No configured GitHub status/check runs were present at the reviewed contribution heads; validation rests on the recorded commands and independent review, not a fictitious green CI gate.

## 7. Concrete remaining mathematical work

The next experiment or proof should begin with one fixed canonical, smooth divergence-free finite-energy IVP and its exact source hashes, viscosity, observer power, spatial weight and time normalization. Then, on that same solution and horizon:

1. Establish Z_p>0 and the regularity/integrability needed for the moment identity and scalar continuation argument.
2. Prove lower signed pressure/swirl masses and a compatible pressure negative-part cap.
3. Prove the curvature-variance or peak/Hessian time budget, with constants and normalization consistent with the chosen observer.
4. Feed those simultaneous estimates to a signed/global/split or zero-trace certificate and obtain its required strictness.
5. Show that the scalar contradiction actually violates the PDE continuation criterion for the constructed solution.

The zero-trace criterion can remove an initial m_p lower-bound requirement; it does not remove source or normalizer obligations. Initial favorable geometry, exact snapshots, finite symmetry checks, and scalar sharpness do not establish persistence of the required estimates.

The alternate DSS route still requires an actual nonzero profile, its complete coupled equations, stability, and finite-energy reconstruction. The missing numerical certificate in the comparative literature cannot be replaced by unit tests, and a forced NS statement must not be substituted for the project's unforced objective.

## Reproduction artifacts

The companion session JSON records the exact reviewed/merged contributions and current telemetry. The X48 receipt records the exact source blobs, SHA-256 digests, per-suite output, resource cap, and tested commit. The merged theorem notes contain full proofs and focused reproduction commands.

All mathematical conclusion fields remain false for Navier–Stokes blowup until the missing trajectory and PDE obligations are proved.
