# Moana instantaneous pressure and Git process admission

Task: `MOANA-GIT-ADMISSION-20261207` (parent infrastructure task `NS-12`).
Base: `127bee1870d65d5d2b6a7ab39c72e8c438470e2a` in the canonical
`MatthewUtzig/navier-stokes` repository.
Evidence: software regression validation only; no mathematical result or
Navier–Stokes blowup claim.

## Problem and observation

A read-only Remote Desktop Commander survey on 2026-12-07 around 05:04 UTC
found one candidate worker with 64 logical CPUs and load averages
3331.74 / 1554.78 / 621.48. A subsequent process-name/state summary contained
3645 running `git` processes and 3636 sleeping `git-upload-pack` processes,
among many additional sleeping `git` and shell processes. CPU PSI `some`
avg10 was 89.91%. A bounded parent-chain inspection showed one `git fetch`
process directly descending from another, each accompanied by an upload-pack
helper. These observations support a Git fanout investigation; they do not
establish the owning task, the initiating command, or the root cause.

The other inspected candidate had 96 logical CPUs and load averages
104.79 / 105.78 / 92.56. X48 separately reported load averages
153.71 / 146.62 / 141.43 and 100/55032 runnable/total scheduling entities.
These were observational snapshots at different times, not an authenticated
same-boot two-sample admission bundle. Candidate hostnames or CPU counts do
not establish the four signed X24 role identities.

No process was stopped, no service/configuration was changed, and no worker
job or cross-node research payload was dispatched by this task. Existing
pressure checks already deny the severely overloaded candidate; the change
below addresses a new burst *before* averaged load and PSI have risen.

## Change

`moana/fleet/resource_pressure.py` now captures and requires schema-2
telemetry with:

1. Instantaneous runnable and total scheduling-entity counts from the fourth
   `/proc/loadavg` field. The default runnable/effective-CPU ceiling is 1.0,
   independent of the existing one-minute load check.
2. A bounded process census using only `/proc/<pid>/stat`. It counts D-state
   processes, all observed processes, and names equal to `git` or beginning
   with `git-`. The default Git-family ceiling is eight; callers may tighten
   this ceiling but cannot relax it.
3. Explicit completeness and truncation flags. The scan reads at most 8192
   numeric PID entries and 4096 bytes per stat file. Unknown, malformed,
   oversized, unreadable, or truncated census data deny admission. A process
   disappearing during the scan is a normal race.

The existing `gate_preflight_report()` applies these checks to the hub and
every candidate's two snapshots. A Git burst on the hub blocks an otherwise
healthy candidate. All results retain `dispatch_permitted=false`, empty
admitted workers, and no dispatch authority.

Schema-1 snapshots now fail closed. Trusted collectors must produce a new
pair of schema-2 snapshots; callers must not fill missing telemetry with
synthetic zeroes. No transport, signed identity, lease policy, scheduler, or
live service is changed by this patch.

## Validation and expected results

From repository root:

```sh
python3 -B -m unittest moana.tests.test_resource_pressure moana.tests.test_resource_process_pressure -v
python3 -B -m unittest discover -s moana/tests -v
git diff --check
```

The focused suite reports 23 passing tests. It covers a fresh Git burst
with low load/PSI, a runnable burst before averages rise, policy ceilings,
schema-1 rejection, malformed or huge counts, helper names and parenthesized
process names, non-UTF-8 task names, disappearing PIDs, malformed/oversized
stat files, unreadable procfs, scan-budget exhaustion and a busy hub blocking
healthy worker snapshots. A fake-clock regression advances the collector by
40 seconds during its census and confirms that the early load/PSI sample is
rejected as stale: timestamps are captured before acquisition, never after.
The full Moana fleet suite reports 133 passing tests; `git diff --check`
passes. These local validation
results do not imply deployment or worker admission.

## Limits and next operation

This gate stops new admission through callers that integrate it; it neither
terminates existing work nor repairs an already running Git fanout. The
process census is name based, cannot authenticate executable identity and
must run in the host PID namespace with adequate procfs visibility. Its
bounded nature intentionally denies hosts with an uninspectably large
process population. It does not replace cgroup PID/CPU/memory enforcement or
signed resource evidence.

The next fleet operation is an authenticated X48 investigation of the owning
Git task and current worker topology, followed by fresh signed role, route,
lease and resource evidence. No additional compute should be admitted on
the overloaded candidate based on these observations. A Zig port of an
unrelated numerical loop would not address the observed Git process fanout.

## Primary references

- [Linux procfs documentation](https://docs.kernel.org/filesystems/proc.html)
  for `/proc/loadavg` and per-process state.
- [Linux PSI documentation](https://docs.kernel.org/accounting/psi.html)
  for pressure averages and the limitation of averages for short spikes.
