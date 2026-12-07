# Navier–Stokes research and Moana integration — session 619e243688be

**Date:** 2026-12-07 UTC. Work began at **05:03:22 UTC** and continued
past 06:03:22 UTC with root and all three available subagents.
Canonical integration target: `MatthewUtzig/navier-stokes`, `main`.

**Scientific outcome:** several conditional inequalities, exact finite-model
calculations, and diagnostic examples are now independently checked and
merged. This session has **not** constructed or certified a Navier–Stokes
blowup. No synthetic scalar receipt, finite Fourier cancellation, unit test,
native ABI run, or fleet observation is promoted to such a result.

## 1. The mathematical path now has a more precise missing input

The quartic observer uses `Z=integral_R5 eta^4>0`,
`m=-<A>_4`, and `v=Var_4(A)`. The original global positive barrier
`A+m>=a0>0` cannot hold because `<A+m>_4=0`. The local pointwise square
is valid; applying its positive hypothesis to the whole centered support
is impossible. Concurrent main work independently found the equivalent
whole-viscosity identity and is explicitly credited in the merged notes.

The division-free replacement defines

\[
I=Z^{-1}\int\eta^2|\nabla\eta|^2,\quad
W=12|\nabla\eta|^2+8\eta\Delta_5\eta+12I\eta^2,\quad
H=Z^{-1}\int W^2.
\]

It gives `V=-nu/Z integral(A+m) eta^2 W` and

\[
m'\ge m^2+P-\nu^2H/28,\qquad P=\langle\Pi-\eta^2\rangle_4.
\]

The same square can retain a verified strain-variance lower bound. Its
optimal scalar consequence is implemented with outward integer-square-root
arithmetic. This improves both pointwise envelopes and integrated budgets.
The constructive signed Picone checker handles finite minima, negative
quadratic directions and null-linear escape without treating an indefinite
stationary point as a minimum. Returned witnesses have their costs checked
again by exact arithmetic.

The integrated receiver is especially useful for the next PDE work. If a
cell has certified curvature-debt mass
`B>=integral nu^2 H/28`, variance mass `S<=integral v`, pressure signed
mass lower `p`, and pressure negative-part cap `n`, put `p_eff=max(p,-n)`.
Combining the merged adapters yields the sufficient signed source mass

\[
L=\begin{cases}
p_{\rm eff}-B,&B\ge7S,\\
p_{\rm eff}+7S-\sqrt{28BS},&B<7S,
\end{cases}
\qquad D=n+B.
\]

The negative cap `D` must remain separate from the signed lower mass `L`.
These are time integrals, so no additional cell-width factor is inserted.
For positive viscosity the existing adapter receives `h=28B/nu^2`.
This composition identifies when a variance lower bound actually helps:
`S>B/7`. It supplies no estimate of those quantities on a solution.

The physical bridge provides one candidate source for `B`. In reduced
axisymmetric normalization it is

\[
\int_s^t\frac{\nu^2H}{28}\,d\tau
\le B_{\rm phys}:=\frac{28\nu M_*^2}{z_*}
\left[o(s)_{\rm upper}-o(t)_{\rm lower}
      +\left(\int_s^t\sigma\right)_{\rm upper}\right],
\]

where `z>=z_*>0` is the reduced lifted quartic mass, `M_*` bounds the
swirl quotient `eta`, `o` is reduced physical enstrophy, and `sigma` is
reduced vortex stretching. One can take `B=B_phys` in the preceding
integrated receiver when these input bounds are verified. The derivation
uses the exact relation between the three-dimensional swirl Laplacian and its five-dimensional lift and
`o'=sigma-nu d`. Vortex stretching, amplitude, positive mass, pressure,
and the Q5 observer hypotheses still need compatible estimates along one
actual solution. Terminal enstrophy enters through a lower bound because
it is subtracted.

## 2. Diagnostics prevent false blowup signals

An explicit smooth divergence-free pure-swirl family has exactly fixed
initial energy after normalization, bounded enstrophy and Fisher ratio,
but `H_k/k^2 -> 32`. Thus those low-order bounds do not control
instantaneous H. The actual initial strain and viscous covariance in this
family are zero: a large curvature *upper debt* is not itself evidence
of actual destabilizing viscous feedback.

The weighted inequality
`integral|grad eta|^4 <= (d+8) integral eta^2|D^2 eta|^2`
gives the sufficient five-dimensional bound `H<=1104 Q/Z`. This identifies
a higher-derivative input while keeping its local `eta^2` weight. The
concurrent positive Hessian identity is reused, not counted as a separate
discovery of this session.

The exact scalar heat evolution of the high-frequency family has

\[
\int_0^T H_k\,dt\longrightarrow
\frac{125}{\nu}\left(1-\frac1{1+2\nu T}\right)+\frac{16}{\nu}.
\]

The stronger limit as time measures has a Gaussian density plus an initial
atom of mass `16/nu`. For any fixed continuous Picone witness with
`phi(0)=1`, that atom contributes `4nu/7` after the curvature-debt factor
`nu^2/28`; refining cells cannot simply erase it. A frequency-dependent
witness requires separate analysis of its kinetic cost. This is a linear
heat/Stokes comparator. Its nonlinear acceleration has nonzero curl, so
it is not a coupled Navier–Stokes solution or a bound for one.

### Actual initial-pressure benchmark

Under the merged note's axisymmetric Schwartz-lift and moment-differentiability
hypotheses, every nonzero pure-swirl initial velocity has a strictly negative
initial derivative for the quadratic Eulerian global mean. For spherical
radial profiles the quadratic and quartic means have the exact actual-NS
initial slopes

\[
m_p'(0)=-\frac{Z_{p+2}(0)}{5Z_p(0)}<0,\qquad p=2,4.
\]

The factor one fifth is independently checked by Fourier/Leray projection
and physical pressure harmonics. The Gaussian benchmark is
`-c^2/5*(p/(p+2))^(5/2)`. This rules out a favorable initial slope for this
specific radial pure-swirl mechanism, not a later change of sign or a
singularity. The next initial-data search can examine the mixed projection
pairing for nonradial quartic profiles or nonzero initial meridional strain;
any favorable slope would still need propagated trajectory budgets.

## 3. D19 and the P=NP connection

The true Floquet radial exponent is `lambda=1+2a-i*kappa*n`; holding a
separate phase fixed during spatial differentiation is a different model.
The new exact coupling replay retains this derivative, binds the declared
typed vector basis and amplitudes, and independently checks spherical and
Cartesian formulas. A spatial half-turn preserves `n`; reality reverses it.

Two complete six-packet constructions have 24 nonzero signed modes and all
16 unordered pairs in the specified `n=0` resonance. Their positive seed
parameters cancel that projection for every `kappa>0`. The neighboring
`n=±2` projections are nonzero in the exact `kappa=1` controls. These singular exterior finite fields are
neither smooth finite-energy initial data nor solutions of the profile
equations. The result removes an invalid inference from individual
nonzero couplings to universal noncancellation; it does not establish
profile existence.

No independently validated result from a separate parallel P=NP project
was available in the repository, accessible prior context, or scoped hub
inventory. No P=NP theorem was assumed or imported. The concrete transferable
method was the split between finite candidate construction and independent
exact verification. A finite verifier does not supply analytic tails,
nonlinear convergence, stability, or finite-energy reconstruction.

## 4. Moana Kernal and fleet reality

The loader now rejects nonbuffer coercion, checks true byte sizes and strict
capacity types before copying, requires exact boolean verification approval,
and copies only the validated native output length. The local one-MiB output
allocation probe changed peak traced allocation from 9,437,217 to 1,048,769
bytes. That is a local allocation measurement, not an ARM speedup claim.

The existing Zig identity module was compiled with trusted Zig 0.17.1,
safe optimization and one compiler job. Five actual native ABI tests passed
independently. They exercised binary/NUL buffers, native capacity failure,
verification rejection and a new generation while an older lease remained
active. The host was Linux x86_64. AArch64 was cross-compiled and its ELF
header inspected; it was not executed on Graviton. The test digest callback
is a fixture authenticator, not a production signature system or native
sandbox. Concurrent native-call admission work from another session is
preserved and is not included in this session's own PR count.

Remote overload involved Git/promisor activity and I/O pressure, not an
identified Python numerical hotspot. New Moana controls bound the process
census and reject stale/incomplete resource reports. The offline object probe
disables all transports and lazy fetch, bounds time/output, and signals only
its own retained process group. Its hub adapter queries one controller-pinned
commit and gives no checkout, graph-completeness, publication or dispatch
authority. These changes have been merged; they were not deployed live.

The exact two-sample observation at 05:29:43–05:29:48 UTC identified:

| Endpoint | Observed instance type | VPC relative to hub |
| --- | --- | --- |
| Actual X48, 10.75.48.74 | i8g.48xlarge | Hub VPC |
| Candidate, 10.74.16.72 | m8gd.24xlarge | Different VPC |
| Candidate, 10.75.48.97 | m8gd.16xlarge | Same VPC/subnet |

The hub's aggregate CPU busy was about 54%, but its I/O PSI exceeded both
ceilings, D-state counts were 81 and 54, and Git-family counts were 215 and
211. Root-filesystem capacity was unavailable to the service account. This
denied new compute. Historical/offline device registrations did not establish
four available X24 workers. No signed four-worker role roster, route/cost
receipt or fenced task lease was obtained. No research payload moved between
instances, and no hub compute/Git replay followed the failed comparison.

Concurrent PR #1573 contains a newer candidate-host observation which also
denies admission. Its label of `.97` as X48 conflicts with this session's
noncredential IMDS hardware identity; it supplies no signed role attestation.
Its `.97` measurements must not be treated as recovery of the `.74` X48 hub.
Both records are historical and must be refreshed before future execution.

## 5. Review, publication and remaining work

Each PR used isolated work, independent agent/root review, focused replay,
and an exact published head check before merge. GitHub-created complete trees
were compared with the reviewed local trees; remote commit IDs may differ
from local review IDs because publication metadata differs. The task ledger
records published heads and merge commits, not interchangeable local SHAs.
No R3 certificate, R4 formal proof or R5 blowup claim is inferred from tests.

The next research obligation is a compatible same-trajectory estimate strong
enough to feed the signed receiver: pressure negative-part control, curvature
or enstrophy-production control, a useful variance bound, positive quartic
mass, and observer regularity. The profile route separately needs all modes,
tails, an actual profile, its period/stability, and finite-energy matching.
The infrastructure obligation is fresh authenticated fleet admission and
private routing before dispatch. No unattended search or remote job remains
running from this session.

## Merged contribution receipts

<!-- SESSION_RECEIPT_TABLE_START -->
| PR | Contribution and artifact | Validation / scope |
| --- | --- | --- |
| [#1523](https://github.com/MatthewUtzig/navier-stokes/pull/1523) | [Validate Python buffer and verifier boundaries before native kernel entry](NS-MOANA-ABI-INPUT_BOUNDARIES_20261207.md) | 22 loader/boundary tests; independent infrastructure review; exact publication head checked. |
| [#1524](https://github.com/MatthewUtzig/navier-stokes/pull/1524) | [Derive D19 true log-radius Floquet couplings](NS-PNP-S2_D19_FLOQUET_COUPLING_REPLAY_20261207.md) | 13 new tests, 17 inventory and 13 aggregate tests; independent Cartesian/spherical exact replay. |
| [#1525](https://github.com/MatthewUtzig/navier-stokes/pull/1525) | [Construct signed Picone witnesses including noncoercive escape](NS-11_SIGNED_PICONE_ESCAPE_20261207.md) | 14 tests normal/-O/-OO; independent 64-case symbolic integral/PSD/rank oracle. |
| [#1526](https://github.com/MatthewUtzig/navier-stokes/pull/1526) | [Gate on fresh instantaneous runnable and bounded Git process telemetry](MOANA-GIT-ADMISSION-20261207.md) | 133 then-current Moana tests; acquisition-start timestamp and slow scan stale rejection. |
| [#1551](https://github.com/MatthewUtzig/navier-stokes/pull/1551) | [Centered curvature receiver and pointwise Picone adapter](NS-11_CENTERED_CURVATURE_RECEIVER_20261207.md) | 9 new and 8 companion curvature tests after rebase; independent proof review. |
| [#1552](https://github.com/MatthewUtzig/navier-stokes/pull/1552) | [Close full half-turn and reality Floquet packets](NS-PNP_D19_REAL_SYMMETRY_PACKETS_20261207.md) | 11 tests normal/-O/-OO; Cartesian orbit and ordered pair replay. |
| [#1556](https://github.com/MatthewUtzig/navier-stokes/pull/1556) | [Bound offline Git object metadata probes](MOANA-OFFLINE-GIT-PROBE-20261207.md) | 11 focused tests; 154 then-current full Moana tests after rebase. |
| [#1557](https://github.com/MatthewUtzig/navier-stokes/pull/1557) | [Replay the actual Zig ABI and AArch64 cross-build](NS-MOANA-ZIG_ABI_VALIDATION_20261207.md) | 5 actual native tests independently replayed; 29 current loader tests. |
| [#1560](https://github.com/MatthewUtzig/navier-stokes/pull/1560) | [Optimize curvature bounds using a variance lower bound](NS-11_CURVATURE_VARIANCE_OPTIMIZER_20261207.md) | 7 tests normal/-OO; independent minimizer/root-direction review. |
| [#1561](https://github.com/MatthewUtzig/navier-stokes/pull/1561) | [Construct positive-parameter true Floquet n=0 cancellation families](NS-PNP_D19_POSITIVE_FLOQUET_CANCELLATION_20261207.md) | 8 tests normal/-O/-OO; independent complete Cartesian replay. |
| [#1562](https://github.com/MatthewUtzig/navier-stokes/pull/1562) | [Identify low-order limits and a weighted Hessian curvature input](NS-11_CURVATURE_LOW_ORDER_OBSTRUCTION_20261207.md) | 9 symbolic checks normal/-OO; independent proof/code replay. |
| [#1564](https://github.com/MatthewUtzig/navier-stokes/pull/1564) | [Observe one pinned hub commit without fetch or retry](MOANA_HUB_COMMIT_OBSERVATION_20261207.md) | 17 focused temporary-repository/boundary tests after rebase. |
| [#1569](https://github.com/MatthewUtzig/navier-stokes/pull/1569) | [Retain variance in time-integrated curvature budgets](NS-11_CURVATURE_INTEGRATED_VARIANCE_20261207.md) | 6 tests normal/-OO; independent time-Cauchy and signed-cap review. |
| [#1580](https://github.com/MatthewUtzig/navier-stokes/pull/1580) | [Resolve a scalar heat curvature initial layer](NS-11_SCALAR_HEAT_CURVATURE_LAYER_20261207.md) | 9 symbolic checks independently replayed; uniform analytic domination reviewed. |
| [#1581](https://github.com/MatthewUtzig/navier-stokes/pull/1581) | [Connect Q5 curvature debt to physical enstrophy production](NS-11_PHYSICAL_ENSTROPHY_CURVATURE_BRIDGE_20261207.md) | 6 exact/symbolic checks; independent three-/five-dimensional normalization and Sobolev review. |
| [#1556](https://github.com/MatthewUtzig/navier-stokes/pull/1556) | [Observe actual X48 and candidate identities and resource pressure](MOANA_FLEET_OBSERVATION_20261207T052943Z.md) | Two samples 05:29:43/05:29:48 UTC; exact captured JSON and IMDS identity fields. |
| [#1598](https://github.com/MatthewUtzig/navier-stokes/pull/1598) | [Check actual pure-swirl initial acceleration and radial pressure benchmark](NS-11_RADIAL_SWIRL_INITIAL_ACCELERATION_20261207.md) | 7 symbolic checks normal/-OO; independent Fourier/Leray and pressure-harmonic proofs. |
<!-- SESSION_RECEIPT_TABLE_END -->

16 distinct implementation/research PRs are recorded above; the operational receipt shares PR #1556. Published head and merge SHAs are recorded in `TASK_LEDGER.json`.
