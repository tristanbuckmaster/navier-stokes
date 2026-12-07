# Moana local object inspection without promisor transport

Task: `MOANA-OFFLINE-GIT-PROBE-20261207`, parent `NS-12`.
Base: `c2de4caa320d6178f6e719f24c93dac201427c6c`.
Evidence: software tests and read-only process/configuration observation;
no mathematical theorem or blowup result.

## Motivation and attribution limits

The earlier `MOANA-GIT-ADMISSION-20261207` survey observed thousands of Git
processes on an overloaded candidate worker. Follow-up inspection of two
existing fetch processes found a common publishing checkout, a common
process group and the Remote Desktop Commander service cgroup. Its origin
was a local bare repository; both the publishing clone and the bare origin
were configured as `blob:none` promisor repositories, and the bare repository
was also shallow. The bare origin in turn used GitHub. The installed worker
Git reported 2.43.0.

This narrows the investigation to a partial-clone publishing chain but does
not prove the trigger or owning chat. No running process, checkout, Git
configuration, lock or service was modified. The observed config/index lock
paths were absent; absence of those locks does not establish task ownership
or permission to terminate work. The live process tree was left intact.

## Improvement

Added `moana/fleet/offline_git.py`, an observation primitive that checks one
full object ID with `git cat-file --batch-check`. All Git protocols are
disabled, lazy fetching is disabled, inherited Git routing is removed, and
an exact metadata response is required. Missing objects remain missing;
the utility never attempts an authorized or fallback acquisition.

Each invocation has a new POSIX process group, a maximum ten-second command
timeout and a 512-byte stdout budget. Timeout, cancellation or excessive
output terminates only that newly created group, including helpers that
would otherwise outlive an immediate parent. No caller-supplied PID can be
signaled. Stderr is discarded and errors use fixed reason labels.

The probe is usable by repository observers within their existing capability
and admission. It does not change the pinned worker roles, dispatch jobs,
obtain leases, authorize publication or establish a private VPC route.
See `moana/fleet/OFFLINE_GIT_PROBES.md` for the API, limitations and primary
Git documentation.

## Validation

```sh
python3 -B -m unittest moana.tests.test_offline_git -v
git diff --check
```

Eleven tests pass on Git 2.56.1 in temporary local repositories. Coverage
includes local availability/missing outcomes, strict object/time bounds,
inherited routing removal, replacement-object exclusion, executable errors,
oversized/malformed output, and structured CLI denial. A local custom remote
helper positive control demonstrates the potentially lazy-fetching lookup;
the guarded lookup never starts the helper. An owned process-group fixture
contains a child ignoring SIGTERM; the timeout kills that child while an
unrelated fixture process survives. No networking or live-worker execution
was used in these tests.

An independent review identified a PID-reuse race if the group leader were
reaped during SIGTERM grace before a later group SIGKILL. Cleanup now keeps
the leader unreaped until the final signal and refuses to signal an already
reaped leader. Two regressions verify signal/reap order and the already-reaped
case. The caller must not independently reap this utility's child process.

## Remaining work

The trusted control plane still needs to integrate this primitive wherever
repository observation would otherwise trigger unbounded Git work. Existing
running fanout needs its task owner's diagnosis; this patch does not repair
or terminate it. Runtime cgroup CPU/memory/PID limits and authenticated
resource/route/lease evidence remain separate requirements. Metadata
availability is not a content hash verification or a numerical certificate.
