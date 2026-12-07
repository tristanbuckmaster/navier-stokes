# Local Git object probes without transport

`offline_git.py` supplies a bounded observation primitive for an already
authorized repository. It answers whether one full Git object ID is locally
available and, if so, returns its type and declared size. It does not read or
return the object contents.

```sh
python3 -B -m moana.fleet.offline_git \
  --repository /absolute/path/to/repository \
  --object-id FULL_LOWERCASE_OBJECT_ID \
  --timeout-seconds 5
```

The object ID must be a nonzero full lowercase SHA-1 or SHA-256. Revision
names, abbreviated IDs and revision/path expressions are rejected. Exit
codes are 0 for `available`, 1 for `missing` and 2 for `unknown`.

## Why an ordinary read can start work

Git partial clones may fetch promised objects when a command asks for an
object that is absent locally. A metadata or ancestry inspection therefore
needs explicit transport controls. In particular, a local clone of another
partial clone can involve more than one promisor repository. A timeout that
only kills the immediate process can leave its helpers running.

The Moana probe runs one `cat-file --batch-check` request with:

- `GIT_ALLOW_PROTOCOL` set to the empty list, denying every Git transport,
  including local/file and custom remote-helper protocols. This overrides
  repository `protocol.*.allow` allowances.
- `GIT_NO_LAZY_FETCH=1` as an additional missing-object guard.
- Inherited `GIT_*` routing/configuration removed, and system/global Git
  configuration disabled. The requested repository supplies its object
  database; inherited `GIT_DIR`, alternate object directories or command
  config cannot silently redirect the probe.
- Replacement objects, optional locks, hooks, fsmonitor, automatic
  maintenance and parallel fetch settings disabled or restricted.

These controls do not enable a fetch when an object is missing. Callers
must report an unavailable object and arrange any later acquisition through
the separately authorized X48/private-route workflow.

## Resource and process ownership

The timeout defaults to five seconds and cannot exceed ten. Standard output
is bounded to 512 bytes; stderr is discarded so diagnostic strings cannot
leak remote URLs or credentials. Output must exactly match the requested
object ID and the documented metadata or missing-object form. Nonzero exit,
malformed/oversized output, timeout and executable errors return `unknown`.

Each probe starts its own POSIX session/process group. On timeout, excessive
output or cancellation it signals only that group. It uses SIGTERM followed
by SIGKILL and reaps its immediate child, with at most 1.2 seconds of bounded
cleanup beyond the command timeout. The API never accepts a PID to terminate
and never discovers or signals another task's process group. Failure to reap
the immediate child within the cleanup budget remains `unknown` with a
cleanup-incomplete reason.

The group leader remains unreaped until the final group signal, so its PID
cannot be recycled during the grace period. If it was already reaped, the
utility refuses to signal the recycled numeric identifier. Callers must not
install a competing child reaper for this owned subprocess.

This is a cooperative observation utility, not a native-code sandbox. The
Git binary and repository location must be trusted. It does not constrain
allocations inside Git, prove object integrity/content correspondence,
authenticate the filesystem or its backing transport, or police unrelated
jobs. Process groups do not contain a malicious program that deliberately
creates a new session. Signed identity/role, VPC route, resource admission,
fenced leases and cgroup budgets remain the control plane's responsibility.
Every result has `dispatch_permitted=false`.

## Validation

```sh
python3 -B -m unittest moana.tests.test_offline_git -v
```

Eleven tests pass on Git 2.56.1. All repositories, helpers and processes in the
tests are temporary local fixtures. A one-shot custom helper first proves
that a promisor lookup would invoke transport when explicitly enabled; the
guarded probe then proves that the same helper is not invoked, even with
repository and inherited protocol allowances. A timeout test verifies that
an owned helper ignoring SIGTERM is stopped while an unrelated process
continues running. No test uses the live overloaded worker or a network
remote.

## Primary references

- [Git partial-clone design](https://git-scm.com/docs/partial-clone): missing
  objects and promisor demand fetch.
- [Git environment documentation](https://git-scm.com/docs/git):
  `GIT_ALLOW_PROTOCOL`, `GIT_NO_LAZY_FETCH`, `GIT_NO_REPLACE_OBJECTS` and
  `GIT_OPTIONAL_LOCKS`.
- [Git cat-file documentation](https://git-scm.com/docs/git-cat-file):
  `--batch-check` metadata and missing-object output.
