# Moana session fleet observation — 2026-12-07

Task: `NS-MOANA-FLEET-OBSERVATION-20261207-0557`. Base:
`da7d1ed3d02162be60f40d2a3ec99fa5e8667b91`. The master chat coordinated this
isolated record. Evidence class: operational observation; no mathematical
certificate or theorem level is asserted.

**The observed resource gates denied new hub compute, and no authenticated
four-X24 worker pool was established.** This session did not dispatch worker
jobs, transfer research artifacts between instances, start a hub mathematical
replay, change services or network policy, or provision resources. Local
analysis and normal GitHub integration continued. Further hub sampling stopped
after the official denial.

The [structured receipt](NS-MOANA-FLEET-OBSERVATION-20261207-0557.json) copies
the tool-returned observations, including the full official pressure pair.
It is historical evidence, not a signed worker receipt, active policy,
current health assertion, or dispatch token. Its bytes were transcribed from
the successful Remote Desktop Commander responses; no extra remote read was
made to create this record. Times below are UTC.

## Endpoint identity and capacity

| Registered endpoint | Observed logical CPUs | Observation and disposition |
| --- | ---: | --- |
| `gary-i8g48` | 192 | User-designated X48 integration hub. Official pressure sampler independently reported effective capacity 192. Signed Moana fleet identity was not obtained. |
| `ip-10-74-16-72` | 96 | Online candidate endpoint. At 06:03:41, I/O full PSI was 3.36/1.51/1.25% over 10/60/300-second averages. Canonical X24 slot and role unverified. |
| `ip-10-75-48-97` | 64 | Online candidate endpoint. At 06:03:39, I/O full PSI was 15.57/11.07/8.88%. The observed count does not establish an X24 instance size or slot. |

The session inventory also reported `ip-10-74-16-152`, `ip-10-74-16-24`,
`sparking-dev-spare-secondary-x24-01`, `sparking-dev-spare-secondary-x24-02`,
and `sparking-x24-spares` offline. The inventory's exact wall-clock timestamp
was not retained; it preceded the 06:03:39 pressure read. These labels and
Remote Desktop device IDs identify connection endpoints only. They do not
authenticate AWS instance IDs, instance types, VPCs, availability zones, or
canonical Moana roles. There is no inferred mapping to X24-A/B/C/D.

The checked-in [pinned role example](pinned_roster.example.json) describes one
conditional compute candidate plus observer, repository-observation and
control-plane-witness roles. It has dispatch disabled and is not a signed
live roster. It must not be interpreted as authorization to turn all four
slots into compute workers. A changed topology needs an authenticated role
policy and matching physical identities.

## Missing enrollment and route evidence

No signed enrollment/role roster, attested private route, signed heartbeat,
current fenced task lease, or verified worker-service readiness was obtained.
Presence-only checks found none of `/etc/moana`, `/etc/kukulu`, `/run/moana`,
`/run/kukulu`, `/srv/moana`, or `/var/lib/moana` on the hub and two online
candidates. Candidate service-name inventories showed no names containing
`moana`, `kukulu`, or `worker`. Those limited checks do not exclude
configuration elsewhere or services with different names. No credential
contents were inspected. Their exact individual timestamps were not retained.

No inter-instance connectivity probe or artifact copy was used to infer a
private path. Private-looking addresses alone do not establish the required
route or transfer-cost facts. The trusted control plane must verify instance,
VPC/subnet/AZ, route and security-group identifiers and the permitted cost path
under the existing [admission contract](README.md). A brokered transport
proposal remains a separate preflight and was not deployed here.

## Official X48 resource denial

The official sampler was evaluated from the already-present Git object
`a465e37848003796ec71ab22927437535fcc8db0:moana/fleet/resource_pressure.py`,
whose SHA-256 was
`9a22c4c8e89628328716a55b8c68edf6fa208e12a34ea632298d97faf25c1499`.
No fetch or checkout update was required. The wall-clock anchor immediately
before the first sample was **06:25:15.983159**. The samples started at
monotonic nanoseconds `205270297820624` and `205275779140910`, separated by
5.481320286 seconds. Exact acquisition completions and per-resource read
brackets are preserved in the JSON; an unrecorded second wall-clock timestamp
is not invented.

| Signal | First sample | Second sample | Default ceiling |
| --- | ---: | ---: | ---: |
| Effective CPU capacity | 192 | 192 | Capacity observation |
| One-minute load | 194.78 | 191.35 | 192 at this capacity |
| Visible Git-family processes | 312 | 306 | 8 |
| D-state processes | 60 | 63 | 2 |
| I/O full PSI, maximum average | 2.20% | 2.21% | 1% |
| Runnable tasks | 92 | 126 | 192 at this capacity |
| Visible process census | 6,960 | 6,980 | Scan bounded to 8,192 |

Both process censuses were complete. The pair failed on both D-state and Git
counts, both I/O full averages, the first load/capacity ratio, and the
conservative short-window I/O full counter bound. Process names are a
conservative pressure signal; these counts do not identify which operator or
program caused the pressure. No process was killed or reconfigured.

The preceding storage read at **06:24:52.462674** reported `/srv/x48` and the
agent home at **96.70% used**, with 241,500,291,072 available bytes on a
7,319,896,195,072-byte filesystem. Root was 23.43% used; `/dev/shm` was 0.51%
used. These are bounded `shutil.disk_usage` observations, not signed storage
admission. Task-specific floors and distinct scratch-device evidence were not
obtained. The pressure denial alone already prevented a new bounded replay.

The live collector requires two fresh, distinct, same-boot samples 5–15
seconds apart, with complete procfs/cgroup visibility and caller-context CPU
capacity. Each sample must satisfy the [resource policy](RESOURCE_PRESSURE_PREFLIGHT.md),
including CPU some PSI at most 10%, I/O some at most 5%, I/O full at most 1%,
memory some/full at most 5%/1%, load and runnable counts at most one per
effective CPU, Git-family count at most eight, and D-state count at most two.
The validator also checks bounded acquisition/read windows, cumulative stall
counters, and trusted receiver age at most 30 seconds. This archived pair is
already historical and cannot be reused for a later admission.

## X48 integration observation

At **06:13:16**, the supported read-only helper returned exit 0 for exact PR
[#1593](https://github.com/MatthewUtzig/navier-stokes/pull/1593), head
`a196eb747391337ac8ff8a6e1ce443b101ab3c01`, base `main`: state **merged**,
merge commit `9d95b8039cc5a652fb766241410211f9d3cfe4c9`. A separate GraphQL
main-ref read on the hub returned
`06caf16f333955de4093850b92609e154bbc2596`. The observer did not perform that
merge. The helper's post-merge mergeability field was null/unknown; this
record relies on its explicit merged-state and merge-commit fields.

The shared remote checkout was on an older research branch with unrelated
README modifications; it was not edited. The current hub `AGENTS.md` permits
independent research and Git following the ordinary exact-head review flow.
Historical Reservation 242 notes did not prohibit those operations. Fleet
claims, shared-worktree ownership, and compute admission remain separately
scoped. This receipt does not require a new global Git writer hold.

## Concrete admission sequence

1. Have the current resource owners address the observed I/O/D-state pressure,
   Git fanout and storage headroom. Do not terminate unknown jobs, delete data,
   or relax thresholds to obtain a passing result.
2. Obtain the signed physical roster and role policy from the existing trusted
   control plane. Bind each endpoint to its canonical identity and permitted
   capabilities; retain non-compute roles unless that authority changes them.
3. Verify each authorized path and its cost constraints independently. Keep
   artifacts local until private-route evidence is valid; do not use a public
   transfer fallback.
4. Bind a unique task, immutable source/input digests, bounded CPU/memory/time
   budget, worker identity and fencing epoch in a current signed lease. Verify
   worker service readiness and isolated scratch/worktree ownership.
5. Collect fresh official host and worker pressure pairs plus storage/shared
   memory evidence in the intended execution contexts. Passing static
   preflight is still not dispatch authority.
6. Let the authenticated scheduler admit one bounded task only within the
   signed role/concurrency policy. A small exact-rational verifier is a useful
   first compute check after all gates pass; this observation did not run it.

Python-to-Zig migration or ARM assembly is not indicated by these host
snapshots. They do not profile a specific numerical Python kernel. The Moana
Kernel remains a user-space research runtime; immutable artifact identity,
deterministic equivalence, measured benefit and rollback are prerequisites
for any runtime code change. No fleet runtime was deployed by this record.

## Record validation

Local validation parsed the JSON, matched the sampler SHA-256 to its exact Git
object, and replayed the captured reason set using the second sample's
completion as a deterministic archive clock. That clock is for checking the
archived arithmetic only; it is not a new receiver attestation or live sample.
The complete reason set matched the captured official output. Zero-dispatch
fields and `git diff --check` also passed. No remote validation workload was
started to produce or check these files.
