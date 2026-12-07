# Local runtime discovery without enrollment assumptions

Task: `NS-12-RUNTIME-DISCOVERY`. Initial canonical base:
`890e2779d652e12dea212bb2bdbec9208d32ba6e`. Infrastructure diagnostic only.

`runtime_discovery.py` distinguishes a current installed client from missing
historical paths, and distinguishes client files from authenticated enrollment.
It performs local, read-only observations. It never starts a client or service,
uses `PATH`, scans ports, sends a network request, opens configuration contents,
creates credentials, or authorizes dispatch.

## Why the distinction matters

On 2026-12-07, the documented shared tracker path and the commonly named
`moana-fleet` command were absent in the inspected X48 account. A subsequent
bounded search found the current `kukulu-moana-fleet` and `kukulu-fleet`
wrappers in that account's `.local/bin`, pointing to a pinned release. The
client's exact configured `kukulu-fleet/worker.json` was missing; its directory
contained a coordinator CA certificate only. An actual read-only client health
attempt failed on that missing file before any authenticated health response.

The correct observation was **client installed, enrollment configuration
missing**. Missing historical paths alone did not establish that the runtime
was absent. Conversely, the installed client and CA certificate did not
establish worker identity, fleet admission, a private route or a lease.

## Explicit and bounded discovery

Example for the current X48 account layout:

```sh
python3 -B -m moana.fleet.runtime_discovery \
  --home /srv/x48/home/x48-agent \
  --bin-root /srv/x48/home/x48-agent/.local/bin \
  --bin-root /usr/local/bin \
  --documented-path /mnt/voltmp/moana-tracker-20261117/moana/run.py
```

Only the three basenames `moana-fleet`, `kukulu-moana-fleet` and `kukulu-fleet`
are inspected in the supplied binary roots. There are at most eight binary,
release or configuration roots and sixteen optional historical paths. By
default, release and configuration roots are the two Moana/Kūkulu directories
under the explicitly supplied home. Override them with `--release-root` or
`--config-root` when the deployment has a different known layout.

Leaf symlinks are bounded to eight hops and must stay within the respective
explicit roots. Parent-directory symlinks are not followed; supply their real
directories as explicit roots instead. Linux directory traversal uses
`O_PATH|O_DIRECTORY|O_NOFOLLOW` descriptors: known-name lookup works through
authorized execute-only ancestors without requiring directory-list permission.
Missing search permission still prevents traversal. Platforms without
`O_PATH` conservatively retain read-open directory descriptors. FIFOs and
other nonregular files are rejected without
opening their content. Wrapper reads are capped at 16 KiB, reject changing
files, and handle short reads without accepting a truncated valid prefix.

The parser recognizes only a simple shell `exec /usr/bin/python3 ...`
wrapper with supported flags, a literal double-quoted `"$@"` forwarding
token, no expansions/operators in its fixed prefix, and a full lowercase
64-hex release-directory pin. Other shell programs remain **unrecognized**, and are never executed to
discover their meaning. A release entry point redirected to another path is
reported and is not counted as a complete supported client installation.
This conservative parser may miss another legitimate deployment form; its
report is bounded to the supplied roots and supported layout.

## Output interpretation

| Field | Meaning |
| --- | --- |
| `client_installed` | A recognized executable-mode wrapper and its nonempty regular release entry point were found at the declared path. This is local metadata, not a running-service or identity claim. |
| `wrapper_sha256` | Digest of the wrapper bytes actually read. |
| `declared_release_pin` | The hash-shaped directory name declared by that wrapper. Its contents are not hashed or authenticated; `release_pin_verified` remains false. |
| `configured_client_file_present` | A recognized installed client's configured `worker.json` resolves to a regular file within explicit configuration roots. Its contents, readability by the client, schema and credentials are not validated. |
| `health.status=blocked` | No recognized supported client was found, or installed clients lack the configured identity file. This is a local prerequisite failure. |
| `health.status=not_checked` | Local files exist, but no client request or authentication check has occurred. |
| `authenticated_enrollment_verified=false` | The locator has no authority to verify enrollment. |
| `authenticated_roster=null` | No roster is obtained or inferred from device names, IPs or files. |
| `dispatch_authorized=false` | Every locator outcome leaves dispatch disabled. |

The module intentionally has no `verified` health outcome and accepts no
self-reported health receipt. A separately approved current client must
validate the coordinator identity and pinned policy through its normal
authenticated workflow before a genuine health readback can be recorded.
Worker role, private-route and fenced-lease checks remain separate.

The command exits zero when its diagnostic completes, including a missing
configuration outcome. Exit zero is not an admission signal. Invalid explicit
arguments are errors. Runtime discovery does not install or repair anything.

## Validation

```sh
python3 -B -m unittest moana.tests.test_runtime_discovery -v
```

The material regression cases cover installed wrappers with missing config,
stale historical pointers, config contents never opened or printed, no
enrollment inference, supported and dangling leaf symlinks, loops/hop bounds,
parent symlinks, execute-only ancestors and denied search permission,
release-pin redirection, FIFOs, oversized and short wrapper
reads, extra shell commands, missing releases, nonexecutable wrappers,
launcher-only installations and explicit search limits.

The initial 14 focused cases passed in normal, `-O` and `-OO` modes; the
full Moana test directory reported 191 passing tests. Actual X48 validation
then exposed ancestors that permitted search but not directory reading.
The added execute-only fixture reproduced the original false-unavailable
result before the `O_PATH` correction. The corrected 16 focused cases pass,
including rejection when directory search itself is denied. Permission
fixtures skip only if the runner's privileges prevent the intended denial.
The command does not run a deployed health check, and these fixture tests
do not establish live enrollment or fleet readiness.

Linux descriptor semantics are documented by the
[Linux man-pages `open(2)` reference](https://man7.org/linux/man-pages/man2/open.2.html).
