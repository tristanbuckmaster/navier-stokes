# Navier–Stokes research session — 2026-12-07, 05:21 UTC

Canonical repository: `MatthewUtzig/navier-stokes`, branch `main`.

Session scope: rigorous progress toward unforced three-dimensional
Navier–Stokes finite-time breakdown, small exact computational checks,
and Moana resource/runtime correctness. X48 remains the designated hub.
The root chat and all three available subagents worked concurrently in
isolated task worktrees. This record distinguishes our changes from work
published by other concurrent sessions.

**Verified work interval:** 05:21:22 UTC through 2026-12-07T06:22:14Z (over 60 minutes). Final metadata publication and post-merge verification followed this checkpoint.

## Outcome and proof boundary

This session did not construct an unforced Navier–Stokes blowup solution.
It supplied conditional curvature estimates, an extension through swirl
zeros, an independently checked finite source-budget certificate, and
runtime/resource fixes. The complete same-solution bounds on a common
interval sufficient for the contradiction remain open. A merge or a passing exact arithmetic test
does not establish a PDE hypothesis, a formal theorem, or end-to-end blowup.

The mathematical notes give their own assumptions and proofs. Their
classification is R1 conditional analysis with R2 independent finite
checks and review. Software changes are validated software behavior, not
mathematical evidence-level upgrades.

## Merged contributions from this session

| Task | PR | Reviewed remote head | Merge commit | Result |
|---|---|---|---|---|
| NS-12-S6-AFF | [1542](https://github.com/MatthewUtzig/navier-stokes/pull/1542) | `207af7fa0242460ef75568f1a5a00c82c41a35fa` | `94bf00a932d6b34a1bb59ffb2afb6d3703ccff59` | CPU affinity and cgroup capacity intersection. |
| NS-71-CALL-CAP | [1545](https://github.com/MatthewUtzig/navier-stokes/pull/1545) | `fee0b8431bb959ded2f7b20c60c1cbeff2d333f6` | `125a3522bae4628f21dc25f1b5b1934636ae7f57` | Shared native-operation admission cap. |
| NS-PNP-PICONE | [1555](https://github.com/MatthewUtzig/navier-stokes/pull/1555) | `732031eec19dfb6d5b07150b8df2b1163feaef35` | `a95e988c6cd0b8329e8e6cb6cc7455e18088aa02` | Overlapping signed-source budget certificates. |
| NS-11-BOCHNER | [1563](https://github.com/MatthewUtzig/navier-stokes/pull/1563) | `8a82c8459d20a46c63a6ffab83bada3274be5614` | `e7fa062de423bfee6e3ad96fd1eb05b8ae261c8c` | Weighted-Hessian curvature budgets. |
| NS-71-ARTIFACT | [1574](https://github.com/MatthewUtzig/navier-stokes/pull/1574) | `10af657f629fd1e837803e88a99899219231dbb8` | `98f3a9d77a5164c4e8dc42c20413b87423e79ed0` | Digest-verified native artifact capture. |
| NS-11-CURVATURE-ZEROS | [1575](https://github.com/MatthewUtzig/navier-stokes/pull/1575) | `153b9cc5711d0ac02ad5087399ecda30ac00da03` | `e97d8f1b0d90bb6dbe8d1121e718ef27ed6b9752` | Curvature moments across swirl zero sets. |
| NS-11-POWERFIELD | [1586](https://github.com/MatthewUtzig/navier-stokes/pull/1586) | `044eab7b7ebe89165fbdcb9afaa64cc212415eaa` | `722e99dbe95991c3586bc8729f71b5b928ecc7b2` | Powered-swirl centered H2 curvature receiver. |
| NS-11-FISHER-ACTION | [1595](https://github.com/MatthewUtzig/navier-stokes/pull/1595) | `299372f14d485c026393b1a2ef681547add28d6b` | `d67407df1aed4e1acb654cd02fe4c0edebf9997b` | Corrected Picone receiver from Fisher action. |
| NS-PNP-PICONE-ZERODUAL | [1596](https://github.com/MatthewUtzig/navier-stokes/pull/1596) | `4fcd3002dae30c4946c6a1bb358b0adc4362ebea` | `f2b5425b4efaaeebef221dee449cd174fea46bfd` | Skip arithmetic for validated zero dual rows. |
| NS-11-NORMALIZER-ACTION | [1603](https://github.com/MatthewUtzig/navier-stokes/pull/1603) | `e1356a405f3948970d99c448cc645f3b82b8e85b` | `3d0cdb88b484337dcfa457f79acdb952c40e6f40` | Uniform normalizer from prefix compression and Fisher action. |
| NS-11-FISHER-WITNESS | [1609](https://github.com/MatthewUtzig/navier-stokes/pull/1609) | `1144ee741010bd19c0e48d9bdf6bba8750f02f13` | `e66a6581b5c6bad19b70c0da90c9e21676debf0d` | Sharp kinetic-plus-Fisher witness cost. |
| NS-11-NORMALIZER-RAW | [1611](https://github.com/MatthewUtzig/navier-stokes/pull/1611) | `be3ea196ec4ae60bca0519734e6804addbca62a7` | `a980c0d7b37fb1fae274dd1f972cbf40cd803c96` | Noncircular normalizer from raw gradient action. |
| NS-11-POWERFIELD-WEAK | [1614](https://github.com/MatthewUtzig/navier-stokes/pull/1614) | `e2853f14fbc457b95d0a5fd967acf2084ad9d52c` | `6ebd7ba84f6f5b6ba598aa5a7943551c30118944` | Nonnegative H2 spatial receiver extension. |

Each published change was reviewed at an exact local commit, transplanted
without content changes through the authenticated GitHub connector, and
merged using the expected remote head SHA. No direct push to `main` or
force-push was used. GitHub reported no configured checks/statuses on these
heads; local checks and independent review are reported as such. An empty
combined-status response saying `pending` was not counted as passing CI.
Concurrent changes to `main` caused one merge retry after a fresh dependency
comparison; the reviewed head was unchanged.

## Mathematical chain

### 1. Full viscous curvature and its domain

All Q5 spatial derivatives, norms and integrals below use the full Euclidean
five-dimensional lift; physical three-dimensional norms cannot be substituted.

The merged general-power receiver from another session, PR1548, supplies

\[
B_p=-\nu\left(2p\frac{\Delta\eta}{\eta}
+p(p-1)\frac{|\nabla\eta|^2}{\eta^2}\right),\qquad
\rho_p=\eta^p/Z_p,
\]

and the scalar debt `Var_p(B_p)/(4(2p-1))`. At p=365 the denominator is
2916. The current session does not claim that earlier receiver as new.
An independently prepared general-power draft was deliberately not
published after the duplicate was found.

The zero-set extension uses the polynomial numerator
`C_p=2p eta Delta eta+p(p-1)|grad eta|²`. For integer p>=4 all required
weighted first and second moments have nonnegative powers of eta.
Even p gives a nonnegative density for signed eta; odd p requires eta>=0.
At p=4 a regular zero lies on a local hypersurface, while a singular zero
has zero gradient and hence C_4=0. Thus arbitrary finite assigned quotient values
on the zero set do not alter the weighted integrals under the stated
smoothness, integrability and boundary hypotheses. A simple-zero example
shows why the same conclusion cannot be asserted indiscriminately for p=2.

### 2. Two different curvature-budget inputs

The Bochner note derives exact centered identities and a sufficient bound
in terms of the normalized weighted raw Hessian of eta. For p=365,d=5,

\[
\frac{\operatorname{Var}_{365}(B_{365})}{2916}
\le\frac{8511362228125}{9170983296}\nu^2
\frac{\int\eta^{363}|D^2\eta|_F^2}{\int\eta^{365}}.
\]

The powered-field formulation instead sets

\[
\psi=\eta^{p/2},\quad
Q=\frac{\|\Delta\psi\|_2^2}{\|\psi\|_2^2},\quad
I=\frac{\|\nabla\psi\|_2^2}{\|\psi\|_2^2},
\]

and proves

\[
\operatorname{Var}_p(B_p)\le16\nu^2\left[
\frac{(p+3)^2}{p^2}Q-
\frac{3p^2+10p+3}{3p^2}I^2\right].
\]

The dimension-independent inequality
`integral |grad psi|^4/psi² <= 9 ||Delta psi||²` is existing mathematics:
Alazard–Bresch, [arXiv:2004.03440v1](https://arxiv.org/pdf/2004.03440),
Proposition 2.8 and Remark 2.9. The repository note gives a whole-space
cutoff proof under positive C3/H2 and finite fourth-gradient hypotheses,
the Q5 transformation, and the centered receiver. It does not claim the
constant 9 as new.

The two displayed estimates use different norms. Their coefficients
cannot be compared as if one alone proved a uniform improvement.
For time integration, Q(t) is normalized at each time. The receiver uses
an upper bound on `integral Q` and a lower bound on `integral I²`; it
never subtracts an upper Fisher bound. If a lower bound on `integral I`
is supplied, the square requires division by the interval width.

### 3. Overlapping signed-source budgets

For nonnegative cell weight ranges `l_i<=w<=u_i`, signed source masses
`integral_cell f>=L_i`, and negative masses N constrained jointly by
`C N<=D`, any exact nonnegative dual lambda with
`d=C^T lambda>=u-l` proves

\[
\int w f\ge
\sum_i l_i\max(0,L_i)-\lambda\cdot D
-\sum_i\max(0,-L_i)\max(0,u_i-d_i).
\]

The checker independently validates schema, exact rationals, problem
digests and all inequalities; the search procedure is not trusted by
the acceptance path. An optional primal certificate with zero gap proves
optimality of this finite allocation problem only.

The three-cell synthetic fixture improves the source lower bound from
-1 to 1/2 after an additional overlapping cap is retained. Its Picone
margin changes from -1 to 1/2. These are finite scalar data, not values
certified along a Navier–Stokes solution.

An independently written vertex enumeration in the original primal
variables checked 40 small instances and 480 dual certificates, including
negative source floors, overlapping constraints and loose certificates.
Every exact optimum matched. The audit output digest is
`3548d4f6ba16a0f4046690ff90f893137258c91352020aaf967b1ae985b3b2c3`.

### 4. Corrected observable and uniform normalization

For the corrected scalar identity `n=m+b`, `n'=m²+F`, the exact Picone
identity retains the opening value m(s) and the integral correction
`integral (-2 phi phi') [b-b(s)]`. For a nonnegative decreasing P1 witness,
`b>=0`, `integral b<=B` and `b(s)>=b0`, finite continuation requires

\[
m(s)\le E_\phi-S_L+W_\phi B-b_0,
\qquad W_\phi=\operatorname*{ess\,sup}(-2\phi\phi').
\]

The source lower bound S_L is independently checked against the complete
corrected source F. The code does not replace m² by n², mix observers, or
infer a bound for b' from an action cap. First-passage conversion additionally
requires peak dominance throughout the same interval.

A separate uniform-normalizer bridge uses the existing mass ODE
`(log Z)'=2(p-1)(m-2 nu I/p)`. With Z(s)>=z0>0, if every prefix has compression integral at
least C and the full interval has normalized gradient action at most F_I, then
`Z(t)>=z0 exp(2(p-1)(C-2 nu F_I/p))` throughout the interval. A directed rational
logarithm check validates a proposed floor. An unnormalized H2 time budget H
then gives `integral Q<=H/z_floor`. Endpoint-only compression and a ratio of
time-integrated masses are insufficient; explicit counterexamples are included.
An assumed normalized Fisher bound must not depend circularly on this floor. The corrected observer uses b=(2 nu/p)I, so its Fisher-action cap is B=(2 nu/p)F_I. Its complete source F(t) is distinct from the direct curvature receiver source; their budgets cannot be interchanged without the appropriate identity.

The pinned initial-data audit of PR1516 confirms its full filtered-datum
spatial dilation, not just Gaussian widths. Under lambda²=20,
`u1(x,t)=lambda u0(x/lambda,t)` and `nu1=lambda² nu0`, physical time is
unchanged and the normalized observer is transported consistently.
Absolute normalizers and raw gradients retain their scaling factors.
This does not fill the interval from the local receiver ending at 8e-13
to the first-passage interval beginning at 0.007116. The displayed copied
curvature cap is 0.24105329<1/4; a summary claim below 0.241 is not that cap.
Relevant exact source pins, observer conventions and audited limitations
are recorded in the Fisher-action note.

### 5. Noncircular mass floor, optimal witness, and weak spatial extension

For the raw-action receiver, write `K1=||grad psi||²`,
`a=2(p-1)`, and `b_loss=4 nu(p-1)/p`. Assume the mass is absolutely
continuous, Z(s)>=z0>0, and the equation `Z'=a m Z-b_loss K1` holds almost everywhere.
If every prefix compression integral is at least C and `integral K1<=G`,
a directed logarithm certificate for `tau<=z0 exp(a C)` gives

\[
z_*:=\tau-\frac{4\nu(p-1)}pG>0
\quad\Longrightarrow\quad Z(t)\ge z_*.
\]

The proof establishes a positive integrating-factor bracket before
multiplying lower bounds. Only after this floor is established does it
return `integral I<=G/z_*` and `integral Q<=H_*/z_*`. This avoids using a
normalized Fisher estimate to prove a floor on which that same estimate
already depends. The independent raw actions and prefix estimate remain
unproved PDE inputs. The final session-record commit explicitly moves
absolute continuity and the almost-everywhere ODE from the proof discussion
into the theorem premise list; code and tests are unchanged. That wording
was independently reviewed at local commit
`c0c3ee2fa0d588eb0c849e1544e51eca62205a41`.

The witness refinement minimizes only `E_phi+B W_phi` over nonnegative,
decreasing H1 witnesses with endpoint traces 1 and 0. For horizon L and
B>0, its unique optimizer is parameterized by

\[
\log x+1/x=1+4B,\qquad
\min(E_\phi+B W_\phi)=\frac{(1+x)^2}{4Lx},\quad 0<x<1.
\]

A convex calibration proves the global bound, including the singular
endpoint limit and terminal zero plateaus. With synthetic `L=1,B=1/10`,
the rational P1 witness with times `(0,11/52,5/13,1)` and values
`(1,5/6,2/3,0)` improves the linear cost `6/5` to `2093/1782`.
The exact improvement is `227/8910`. Its cost and margin were independently
reproduced through the merged Fisher-action adapter. This does not optimize
witness-dependent signed-source terms or supply actual PDE data.

Finally, the weak spatial extension proves

\[
\int_{\{\psi>0\}}\frac{|\nabla\psi|^4}{\psi^2}
\le9\|\Delta\psi\|_2^2
\quad\text{for every nonnegative }\psi\in H^2(\mathbb R^d).
\]

Nonnegative cutoffs, mollification, positive periodic regularization and
Fatou limits remove the earlier separate singular-integral, strict-positivity
and C3 assumptions. Weak first and second derivatives vanish almost
everywhere on the zero set, preserving the centered spatial moment identities when Z=||psi||²>0.
The resulting bound is for `B_tilde=-4 nu(R+G_score/p)`, with
`R=Delta psi/psi` and `G_score=|grad psi|²/psi²` on the positive set.
Identifying this variable with the viscous curvature of eta still requires
the eta-to-psi chain rules and moment hypotheses. Differentiating those
moments in time requires additional PDE regularity. This is not a weak
Navier–Stokes evolution theorem.

## P=NP connection and performance

No verified P=NP theorem was located or used. The useful connection is
the separation of expensive candidate search from a small independent
certificate checker, as in [Efficient Certified RAT Verification / LRAT](https://arxiv.org/abs/1612.02353).
For the finite source problem, the certificate is exact rational primal/dual
data. This removes a need to trust an optimizer; it does not establish the
analytic inputs, decide arbitrary infinite-dimensional PDE behavior, or
show that P equals NP.

Most small proof regressions run in fractions of a second. A bounded profile
at 4,096 cells and 65,536 sparse entries found redundant Fraction arithmetic
for exact zero dual multipliers. After complete row validation, PR1596 skips
only those zero arithmetic contributions. Optional primal checks still visit
all constraints, including inactive dual rows.

Five-repeat local benchmark medians were 0.193393 to 0.127277 seconds for
sparse duals (1.519x), 0.312357 to 0.211003 seconds with a primal certificate
(1.480x), and 0.188111 to 0.195447 seconds for the all-active control
(no improvement). Exact receipt dictionaries matched the pinned original.
This is a fixture-specific Python optimization, not a fleet throughput claim.

No local Zig compiler was available, and no ARM assembly, Graviton kernel
benchmark, Zig build, native numerical speedup, or 100%-CPU Python diagnosis
is claimed. The native artifact tests below check correctness, not speed.

The Moana Kernal remains a user-space Python/native research runtime.
Its native-operation cap now covers candidate entry/self-test as well as
ordinary calls and retained old handles. The artifact adapter fixes a
reproduced same-path native-handle reuse problem. It requires a trusted
host to authenticate the SHA-256, then verifies captured bytes before
loading a unique snapshot path. Tiny C libraries exercise the versioned
ABI: marker 1 changes to marker 2 after replacement, and the old handle
continues returning marker 1.

The adapter is not a native-code sandbox or signer-policy implementation.
It does not authenticate dependencies, control native-created threads,
or defeat a hostile writer with the same credentials. Copying also changes
`$ORIGIN`; adjacent dependencies need their own verified packaging design.

## Fleet observations and X48 checkpoint

The fresh RDC inventory during this session had X48 and two AWS candidate
endpoints online; the two 10.74.16.152/.24 registrations and older spare
X24 registrations were offline. A later inventory around 06:01 UTC confirmed
that online/offline pattern. Online status alone is not compute admission.

| Endpoint | Session observation | Consequence |
|---|---|---|
| gary-i8g48 | Designated X48 hub; `/proc/loadavg` sample 152.73 / 169.40 / 161.31. Several command captures were empty or timed out. | Empty stdout is not health evidence. Keep X48 as hub; avoid added numerical load. |
| 10.75.48.97 | `m8gd.16xlarge`, 64 CPUs, instance `i-0ab7040cdea5c248c`, VPC `vpc-0b7cc71d868be429b`, AZ use2-az2. Earlier session load about 3666 and CPU PSI some avg10 about 79.06%. | This is not a 96-CPU X24. Candidate was not admitted. |
| 10.74.16.72 | `m8gd.24xlarge`, 96 CPUs, instance `i-0afd0edd6343b5e65`, VPC `vpc-0cab561576fe835b1`, AZ use2-az2. Session load about 78.5 and I/O PSI full avg10 about 25.14%. | Correct size alone does not bind a worker role or establish a suitable private route. |

The two online candidates reported different VPC IDs. RFC1918 addresses
and a shared AZ label are insufficient to prove an attested, zero-egress
route. The session did not transfer research payloads between AWS nodes.

Fresh checks around 05:27 UTC did not find the known `moana-fleet`,
`kukulu-fleet`, or `kukulu` executables, known worker-config paths, known
historical tracker script, or matching systemd units on the two candidates.
This is bounded local absence evidence, not proof that no external
control plane exists. No current authenticated signed roster, role map,
private-route attestation, fenced task lease and complete resource
admission record was obtained. Historical hold notes were not treated
as independent current authority.

The repository's live AGENTS.md requires those worker checks; the user's
request to avoid overload and cross-node egress also remains controlling.
No worker job, new AWS instance, routing/security-group change, cleanup of
unknown files, or termination of another research process was performed.
The CPU-capacity patch is merged source code; it is not a claim that a
worker service was deployed or that its launch context was admitted.
Its observation concerns the collecting thread's context. The actual task
context and launch enforcement must be checked separately.

X48 successfully received a small checkpoint and returned its exact text:
`/srv/x48/scratch/ns-research-20261207T0521Z/COORDINATION.json`.
It explicitly identifies itself as research coordination metadata,
not a scheduler lease, and records zero admitted worker jobs. The first
confirmed version lists merged PRs through 1575. A subsequent update was written
and read back successfully with all thirteen merge commits and the final
312-test integration results. It still records zero admitted worker jobs.

The session also read the X48 deposit
`/srv/x48/research-depot-recovery/navier-stokes/20261207T0310Z-q5-p365-launch-compression-lower-candidate-gpt62/RESULT.json`.
It labels its p365 launch integral conditional, records a proposed lower
bound 5777/1000, a 3/10 horizon and a linear witness energy 10/3, and explicitly
sets `pde_source_closure` to NOT_ESTABLISHED and `blowup_proved` to false.
Its historical seed-identity flag is not silently upgraded by a later
equivalence argument about a different exact package.

## Targeted validation

| Contribution | Validation actually run |
|---|---|
| CPU affinity/cgroup capacity | 33 targeted tests in normal/-O/-OO; 143 full fleet tests in the task environment; independent 33-test replay. |
| Native gate | 29 loader/concurrency tests, independently replayed. |
| Native artifact adapter | 44 combined loader/artifact tests with ResourceWarning as an error; includes 15 new tests and real C ABI fixtures. These overlap the 29 gate tests. |
| Joint source certificate | 13 tests in normal/-O/-OO; independent 40-instance/480-certificate primal vertex audit. |
| Bochner receiver | Five exact integration/budget tests with independent replay. |
| Zero-set extension | Four exact polynomial and zero-set checks in normal/-O/-OO, independently reviewed. |
| Powered field | Six exact Gaussian/polynomial/budget tests in normal/-OO with root and independent reviewer replays. |
| Fisher action | 13 new tests; 26 combined with the pre-optimization joint checker, normal/-O; independent review and root replay. |
| Zero-dual optimization | 17 joint-checker tests, independent 40-case/480-certificate oracle with unchanged digest, and bounded before/after benchmark. |
| Normalizer action | Seven directed-logarithm, prefix, scaling and composition tests, normal/-OO, independently reviewed and root-replayed. |
| Raw normalizer | Seven exact scalar-ODE, positivity, scaling and composition tests, with two independent reviews and root replay. |
| Optimal witness | Nine exact candidate geometries, nine convex-square checks, directed root enclosure and rational P1 improvement, normal/-O; global analytic proof independently reviewed. |
| Weak spatial extension | Five exact weak-profile/tensor/zero-set/sharp-limit checks, normal/-O, independently reviewed and root-replayed. |

These counts overlap; they are not added together into an inflated total.
The final compatibility run used exact merged snapshot
`6ebd7ba84f6f5b6ba598aa5a7943551c30118944` in a separate clean worktree.
It passed **64 mathematical tests plus 58 native tests (122 total)** in
1.121494 seconds, and **190 fleet tests** in 1.754962 seconds:
**312 tests, zero failures, errors or skips**. The integrated suites include
other concurrent mainline contributions and are not claimed as 312 tests
newly authored by this session. ResourceWarning was treated as an error;
execution was sequential and local, with numerical-library thread limits one.

The same snapshot reproduced the 40-case/480-certificate vertex audit in
0.581286 seconds and the witness calibration in 0.150565 seconds.
The vertex-audit stdout SHA-256 is
`fc63529074d6ab88fee9f4299bea11721195a3d2576db2afcaccfe41f9a1ef0a`;
the case-results digest is the earlier recorded value. The witness stdout
SHA-256 is
`d97394fb1e98d4ac07ee18cb5bcce206b4dd4eceecb3bda8a0228d797fe958b7`.
The cross-interface rational P1 check returned kinetic cost `1807/1782`,
weight cap `130/81`, full cost `2093/1782` and synthetic margin `269/3564`;
its canonical receipt SHA-256 is
`8e64637d849e9f6660c7e2add1b05d239d81a807b888091a80b16615faaf47dd`.
The worktree stayed clean and its exact HEAD did not move during validation.

## Next concrete obligation

Pin one actual canonical initial datum, observer and time interval; then
prove a same-trajectory pressure/swirl source bound and a compatible
normalized curvature budget. The new normalizer and Fisher interfaces,
where available, only convert explicitly supplied analytic bounds.
Produce the corresponding rational source-budget witness and independently
check it. Only after all those premises and continuation implications are
proved could the strict scalar contradiction support a PDE conclusion.

For distributed work, first obtain the current authenticated worker
crosswalk, private route, fenced lease and fresh resource gate. The X48
checkpoint and public GitHub commits provide reproducible task metadata,
but neither constitutes that admission.
