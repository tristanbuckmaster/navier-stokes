# Moana pinned X24 role and fleet admission

## Topology

- **X48:** coordinator, canonical Git integration point, validation aggregator and only normal GitHub publisher; compute jobs remain disabled on the hub.
- **x24-01:** conditional compute candidate. It may receive one bounded compute task only after separate authenticated admission, route verification, operator approval and a fenced lease.
- **x24-02:** observer-only; read-only observation, no compute or build jobs.
- **x24-i8g:** repository observation; read-only repository inspection, no compute or build jobs.
- **x24-original** (historical device label `sparking-x24-spares`): control-plane witness; state/identity observation only, no compute or build jobs.
- **lanai2:** auxiliary coordinator-compute node outside the pinned X24 roster. It must never be counted as, or substituted for, a fourth X24 slot.
- **No public-IP fallback:** worker-to-hub traffic must use verified RFC1918 addresses over a direct private path. Do not send bulk artifacts through public Git remotes from workers.
- Same-VPC private routing remains the default. Cross-VPC operation is permitted only when explicitly enabled and backed by a route receipt for VPC peering or Transit Gateway, in the same region and AZ, with bidirectional direct-private-IP reachability and zero estimated egress cost.
- Cross-VPC receipts must bind the connection ID, both VPC IDs, route/security-group SHA-256 digests, regions, AZs and a transfer-cost review ID. NAT, internet-gateway, public-IP fallback, cross-AZ and cross-region paths remain forbidden. A self-reported receipt never authenticates the path.
- The four pinned X24 names are logical roles, not guessed device identities. Populate any physical-device manifest only after the actual Desktop Commander device, instance family, private IP, VPC ID, AZ and health are independently verified.

The role/capability contract is encoded by `pinned_roster.py` and `pinned_roster.example.json`. It pins logical roles only: it contains no live device IDs, IP addresses, VPC identifiers or admission receipts. Role labels never grant admission. The older generic `brokered_admission.py` schema describes a hypothetical four-compute topology and is not the current pinned role roster.

## Admission policy

Default conservative limits:

| Control | Limit |
|---|---:|
| Pinned X24 role slots | 4 |
| Conditional X24 compute slots | 1 (x24-01 only) |
| Concurrent compute jobs on x24-01 | 1 |
| Observer/repository/witness slots | 3 (read-only or witness only) |
| Worker CPU busy admission | at most 70% |
| X48 CPU busy admission | at most 75% |
| Worker/hub free memory | at least 20% |
| Heartbeat age | at most 60 seconds |
| Worker CPU quota | 60% |
| Worker memory limit | 70% |
| Public-IP fallback | forbidden |
| Workspace state | clean |
| Git base | pinned to X48 main SHA |

These are admission limits, not a promise that four machines are currently online. Unknown telemetry is a denial, not a zero. If a device ID or private IPv4 address is claimed by multiple roster entries, every worker making that claim is denied preflight, regardless of roster order or the other claimant's health. A worker cannot reuse the hub's identity or address. The trusted control plane remains responsible for authenticating identities.

## Storage feasibility subcheck

`storage_preflight.py` samples each mount using one opened directory descriptor and binds `st_dev` and `statvfs` values to that same descriptor. The subcheck requires explicit positive integer byte floors for root, home and scratch. Root and home may share a filesystem, which is a normal Linux layout; scratch must be on a distinct device from both so numerical work cannot consume the capacity reserved for the OS or user workspace. It distinguishes an impossible configuration (filesystem total capacity below its floor) from temporary pressure (available bytes below the floor). The result always has `dispatch_authorized=false` and is never a worker lease or dispatch token.

The trusted X48 control plane must collect all three samples in the same host, boot and mount namespace, bind them to authenticated identity and sample time, and require a passing storage subcheck before issuing a fenced lease. Floors are task-policy inputs, not worker-controlled values. Example test floors are 64 GiB root, 32 GiB home and 128 GiB scratch; production values must be selected from the actual worker volume layout and task artifacts.

```python
from moana.fleet.storage_preflight import read_storage, assess_storage

report = assess_storage(
    read_storage("/"),
    read_storage("/home/ubuntu"),
    read_storage("/srv/x24-01"),
    min_root_free_bytes=64 * (1 << 30),
    min_home_free_bytes=32 * (1 << 30),
    min_scratch_free_bytes=128 * (1 << 30),
)
```

## Preflight

From the repository root:

```sh
python3 -B -m unittest moana.tests.test_pinned_roster -v
python3 -B -m moana.fleet.pinned_roster --manifest moana/fleet/pinned_roster.example.json
python3 -B -m unittest moana.tests.test_admission -v
python3 -B -m moana.fleet.admission --manifest moana/fleet/fleet.example.json --require-all
```

The checked-in example intentionally has unverified/null device IDs and addresses. It must produce zero preflight-eligible workers, zero admitted workers, dispatch_permitted=false, and a nonzero preflight exit. A valid-looking manifest may pass preflight but still cannot authorize dispatch.

`admission.py` is schema/telemetry preflight only. Its `preflight_eligible_workers` are self-reported candidates, not admitted workers. The compatibility field `dispatch_permitted` is always false and `admitted_workers` is always empty. The module does not authenticate workers, perform network probes, launch jobs, or authorize dispatch. A trusted X48 control plane must separately verify signed registration and heartbeat evidence, bidirectional private-VPC reachability and transfer-cost path, acquire a fenced worker lease, enforce cgroup CPU/memory quotas, consume explicit operator approval, and only then call a distinct scheduler. A preflight success is never a dispatch token.

## Work distribution

Use independent, bounded tasks with:
- job ID and lease expiry;
- immutable input commit SHA;
- assigned worker slot and capability;
- output branch and expected artifact list;
- CPU, memory and wall-clock budget;
- test command and reproducibility receipt.

Keep tasks small enough to retry independently. Workers never merge into main. X48 reviews the mathematical claim, checks the branch, merges validated improvements and pushes to GitHub.

Role-bounded division:
1. **x24-01:** one bounded profile/certificate compute task, only after authenticated admission.
2. **x24-02:** read-only observation and independent log/result inspection.
3. **x24-i8g:** repository, diff, provenance and branch observation only.
4. **x24-original:** control-plane witness for roster, route and task-state observations.
5. **lanai2:** optional auxiliary coordinator-compute work only under its own admission; never an X24 worker substitute.

Do not assign the same proof obligation twice unless the second worker is explicitly an independent verifier. Observer and witness roles must not be upgraded to compute by changing a manifest field.

## CPU and architecture policy

- Reserve capacity for the operating system and X48 coordinator.
- Stop admission when CPU busy exceeds the thresholds; never aim for 100% sustained CPU.
- Keep Python for orchestration, symbolic exploration and quick experiments.
- Move only profiled hot loops into Zig through a stable C ABI.
- On Graviton/ARM64, prefer portable Zig vector operations and measured SIMD. Handwritten assembly is a last resort after profiling and scalar-equivalence tests.
- Do not rewrite code merely because it is Python; conversion must be justified by measured CPU saturation and a reproducible benchmark.

## Current configuration status

The pinned role example deliberately contains no private IP, VPC ID, device ID, instance-family claim or worker health. It is a valid role map but always returns zero admitted workers and dispatch_permitted=false. The physical roster, identity, private route, signed heartbeat, resource telemetry, operator approval and fenced lease remain separate admission requirements. Only x24-01 is a conditional compute candidate; the other pinned X24 roles remain non-compute.


## Strict policy schema

The admission validator rejects booleans, strings, complex values, non-finite values, and fractional values where JSON integers are required. Resource percentages must be finite numeric values within the conservative configured caps; the worker concurrency limit remains exactly one, heartbeat TTL and task runtime are bounded, and private-VPC, same-region/same-AZ, clean-workspace, and pinned-Git-base requirements cannot be disabled. Same-VPC mode is the default. Cross-VPC mode requires `require_same_vpc=false`, `allow_cross_vpc_private=true`, a VPC-peering or Transit Gateway path, and a route receipt proving same-region, same-AZ, direct bidirectional private-IP reachability, zero estimated egress cost, no NAT/internet-gateway/public fallback, and matching connection/VPC/route/security-group identifiers. Cross-AZ and cross-region routes remain denied. The receipt is self-reported preflight evidence only; trusted control-plane authentication is still required. Missing or malformed policy fields fail closed.

## Git isolation preflight

The hub base must be a full nonzero 40-character lowercase Git SHA-1 object ID.
Workers must match that exact ID, not a matching abbreviated or fabricated-format
placeholder. This is syntax/equality validation only; the trusted hub still
verifies actual Git object identity. Output branches must be valid short branch
names outside main/master/HEAD/refs. Exact duplicate branch claims and
ancestor/descendant ref collisions (for example research/a and research/a/child)
deny every claimant, including otherwise unhealthy or offline claimants.
The entire roster is checked independently of input order. These checks prevent
ambiguous task destinations at preflight; they do not establish task ownership,
a fenced lease, a private route, or any authority to dispatch.

## Route receipt contract

Each worker's route_attestation object must contain:
- receipt_sha256: exactly 64 hexadecimal characters;
- exact true flags: same_region, same_az, direct_private_ip, bidirectional;
- exact false flags: nat_gateway, internet_gateway, cross_az, cross_region, public_ip_fallback;
- same_vpc/cross_vpc: exact complementary Booleans matching the hub/worker VPC IDs;
- estimated_egress_usd_per_gb: a finite numeric value equal to zero.

For cross-VPC routes, also require connection_id, hub_vpc_id, worker_vpc_id, network_path, hub_region, worker_region, hub_availability_zone, worker_availability_zone, transfer_cost_review_id, route_table_sha256 and security_group_sha256. The identifiers and digests must match the manifest and the route receipt. Same-VPC paths use `network_path=vpc-private`; cross-VPC paths use `vpc-peering` or `transit-gateway`. All flags are exact Booleans; missing, string-valued, numeric, or unknown flags fail closed. The digest is only a content pin. It does not prove who signed the receipt or whether the receipt matches live AWS configuration.

## Current runtime discovery

Use [RUNTIME_DISCOVERY.md](RUNTIME_DISCOVERY.md) for bounded local inspection of
current Moana/Kūkulu wrappers before treating a missing historical path as a
runtime absence. The locator reads wrapper bytes and configuration metadata
only. It never executes a wrapper, reads configuration secrets, contacts the
network, verifies enrollment or returns an authenticated worker roster.
Installed client files, configuration presence, authenticated health and
fleet dispatch remain separate facts.

## Linux pressure preflight

See [RESOURCE_PRESSURE_PREFLIGHT.md](RESOURCE_PRESSURE_PREFLIGHT.md) for strict CPU/I/O/memory PSI parsing, load normalized by the effective cgroup-v2 CPU capacity, D-state process scanning, and a two-snapshot stability gate. This is an additional fail-closed preflight only; it does not authenticate workers or authorize dispatch.

## Validation

See [VALIDATION.md](VALIDATION.md) for the normal, `-O`, and `-OO` test results and the limits of the preflight checks.


## Live resource recheck — 2026-12-07 05:52 UTC

See [LIVE_RESOURCE_RECHECK_20261207T0552Z.md](LIVE_RESOURCE_RECHECK_20261207T0552Z.md) for the latest read-only X48/X24 resource snapshot and fail-closed admission decision. It is observational evidence only; it does not authenticate workers or authorize dispatch.
