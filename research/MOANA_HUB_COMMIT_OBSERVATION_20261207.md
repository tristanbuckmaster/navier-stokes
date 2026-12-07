# Offline hub commit observation adapter

Task: `MOANA-HUB-COMMIT-OBSERVATION-20261207`.
Date: 2026-12-07 UTC. Evidence: local software regression checks only.

## Integration gap and change

The Moana topology/admission modules intentionally validate supplied evidence
without Git I/O. Their full SHA syntax checks do not establish that an object
is available locally or is a commit. The general offline Git probe can report
blobs, trees and tags as available, so a hub reconciliation caller must not
treat its generic availability flag as evidence of a usable commit pin.

The new `moana.fleet.hub_repository_observation.observe_hub_commit` adapter
checks one controller-pinned nonzero lowercase SHA-1 through that bounded
probe. It accepts only an exact available commit result. Missing objects,
noncommit objects, timeout/failure, malformed metadata, transport allowances
or an unexpected dispatch flag leave commit availability false. There is no
retry, ref resolution, graph walk, fetch or production-scheduler deployment.

A separate preceding commit removes a test-only numeric-PID fallback after
an orphan may have been reaped. Production process-group cleanup already
retains its child identity through the final signal. The timeout regression
still verifies that its owned helper terminated and its unrelated retained
test process survived. On regression failure, the helper's own 30-second
sleep expires; the test never signals its potentially reused numeric PID.

## Validation

Six adapter tests cover temporary Git repositories and strict result/input
boundaries. Together with the eleven offline Git tests, all seventeen passed
using `python3 -B -m unittest moana.tests.test_hub_repository_observation
moana.tests.test_offline_git -v`. No remote node or network transport was used.

## Evidence limits

Commit metadata presence does not establish object-content integrity, complete
object availability, the current checkout, clean working tree, remote identity,
ancestry, scientific correctness or a verified publication. Observation has no
dispatch authority, and resource/identity admission must precede invocation.
The X48 pressure denial recorded in the separate 05:29 UTC fleet observation
was not overridden and no live hub or worker replay was attempted.
