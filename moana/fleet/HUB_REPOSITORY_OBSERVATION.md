# Hub commit-presence observation

`hub_repository_observation.observe_hub_commit` connects a controller-pinned
commit SHA to the bounded offline Git object probe. It is an observation
adapter, not a deployed scheduler or a replacement for the pure fleet validators.

The trusted controller must authorize observation from fresh resource and
identity evidence before calling it. A failing resource gate means do not call
this adapter. The repository path and full nonzero lowercase SHA-1 must come
from controller-owned task state, not unchecked worker claims.

```python
from moana.fleet.hub_repository_observation import observe_hub_commit

# Only after separate authorization for this local observation:
observation = observe_hub_commit(
    controller_pinned_repository,
    controller_pinned_commit_sha,
    timeout_seconds=2.0,
)
```

One invocation performs at most one `probe_local_object` call. It never retries,
resolves symbolic refs, walks history, fetches missing objects or reads source
blobs. The underlying probe denies all Git transport protocols and bounds stdout
and subprocess lifetime, including its owned-process-group cleanup. A missing
object, noncommit object, malformed result, failed request or timeout cannot
produce `local_commit_available=true`. Tags are not peeled into commits.

The result uses schema `moana.hub.commit_observation.v1`. Its local-commit flag
means only that Git reported the exact pinned object as an available commit.
It does not verify object-content integrity, the entire object graph, remote
repository identity, HEAD, worktree cleanliness, ancestry or publication.
Availability may change after collection. The controller must bind observation
time and identity when creating its own authenticated receipt.

`dispatch_authorized` is always false; publication and scientific verification
remain `not_assessed`. Do not insert this observation into a publication trust
set or turn it into a lease. Existing topology, role, resource, route and fenced
task checks remain required independently. No live node was used to test this
adapter.

Run the local temporary-repository and boundary checks with:

```sh
python3 -B -m unittest moana.tests.test_hub_repository_observation -v
```
