# X48 and candidate-worker observation — 2026-12-07 05:29 UTC

Task: `MOANA-FLEET-OBSERVATION-20261207T052943Z`.
Evidence: read-only operational measurements, not a signed scheduler decision,
worker lease, route attestation or mathematical result.

## Outcome at collection time

The X48 samples failed the conservative Moana resource comparison. CPU and
available memory alone were not the limiting signals: I/O pressure,
uninterruptible-I/O process count and Git process population exceeded the
configured ceilings, and root-filesystem capacity was unavailable to this
service account. No compute, test replay or Git command was launched on
X48 after this observation. No X24 job or inter-instance research payload
transfer was performed.

The paired acquisition timestamps are
`2026-12-07T05:29:43.030252+00:00` and
`2026-12-07T05:29:48.241454+00:00`, a gap of 5.211207748 seconds.
These measurements are now a historical receipt. Future admission requires
fresh authenticated identity, role, lease, route and resource evidence.

| Signal | First sample | Second sample | Comparison |
| --- | ---: | ---: | --- |
| Logical CPUs in process affinity | 192 | 192 | Observation only |
| One-minute load | 173.50 | 174.18 | Below 192, but insufficient for admission |
| CPU busy across sample interval | 54.0261% | Same interval | Computed from aggregate CPU-tick deltas |
| I/O PSI some, avg60 | 8.40% | 8.43% | Above 5% ceiling |
| I/O PSI full, avg60 | 5.64% | 5.73% | Above 1% ceiling |
| D-state processes | 81 | 54 | Above 2-process ceiling |
| Git-family processes | 215 | 211 | Above 8-process ceiling |
| Visible PID entries visited | 6885 | 6883 | Both scans completed within the 8192-entry budget |
| MemAvailable | 1029790976 kB | 1025916952 kB | Approximately 66% of MemTotal |
| Home and temporary mount free bytes | 422324862976 | 422324862976 | Same device, 49 |
| Scratch free bytes | 35347472056320 | 35345281056768 | Separate device, 53 |
| Shared-memory free bytes | 793819213824 | 793819213824 | Device 28 |
| Root mount sample | PermissionError | PermissionError | Unknown capacity denies a complete storage check |

CPU busy is calculated from the first eight aggregate `/proc/stat` counters
as one minus the idle-plus-I/O-wait delta divided by the total delta. This
is a five-second host observation, not a numerical-kernel profile. Both
samples had `cpu.max=max 100000`, `memory.max=max`, and
`pids.max=629145` in the service cgroup. The cpuset-effective file was
unavailable; process affinity was observed, but a complete trusted ancestor
cgroup-capacity receipt was not established.

## Actual endpoint observations

The noncredential IMDSv2 fields were read through the authenticated Remote
Desktop Commander devices. Tokens remained in memory and were never logged.

| Endpoint | Instance | Type | Availability zone | VPC |
| --- | --- | --- | --- | --- |
| X48, 10.75.48.74 | i-00a5050ab2ebdcd64 | i8g.48xlarge | us-east-2b | vpc-0b7cc71d868be429b |
| Candidate, 10.74.16.72 | i-0afd0edd6343b5e65 | m8gd.24xlarge | us-east-2b | vpc-0cab561576fe835b1 |
| Candidate, 10.75.48.97 | i-0ab7040cdea5c248c | m8gd.16xlarge | us-east-2b | vpc-0b7cc71d868be429b |

X48 and the 16xlarge candidate report subnet
`subnet-06edde6670e679177`, CIDR `10.75.48.64/26`.
The 24xlarge candidate reports subnet `subnet-059654462e844468c`,
CIDR `10.74.16.0/24`, in the other VPC.

The refreshed device inventory exposed these two candidate endpoints
online. The historical `10.74.16.152` and `10.74.16.24` registrations
and the historically named X24-role registrations were offline. This does
not establish their EC2 power state, and device names do not authenticate
logical Moana roles. Four available, signed X24 identities were not obtained.

Same AZ, same subnet or private-looking addresses do not supply a signed
route or transfer-cost receipt. No route tables, peering/TGW authorization,
zero-cost path or fenced task lease was established by this task.

## X48 tool behavior and confinement

The service unit runs as `x48-agent:x48-data`, with working directory and
HOME `/srv/x48/home/x48-agent`. Its observed settings include
`ProtectHome=yes`, `ProtectSystem=strict`,
`ReadWritePaths=/srv/x48`, `NoNewPrivileges=yes`,
`RestrictNamespaces=yes` and `SystemCallFilter=~@mount`.
Those controls were preserved.

Terminal calls returned no captured stdout. An ordinary shell diagnostic
inside the permitted home returned the deliberately selected exit code 7,
showing that the command body executed. The observation script then
completed with exit code 0 in 5.60 seconds and saved one exclusive-created
JSON file under `/srv/x48/tmp`; the file was read through Remote Desktop
Commander. The evidence demonstrates a working same-account file-output
path. It does not identify the cause of suppressed terminal capture.

The exact source file for the sample below is
`/srv/x48/tmp/moana-observe-619e243688be-20261207-0529.json`.
No existing file or service setting was changed.

## Repository and authority discovery

Read-only config and AGENTS inspection identified
`/srv/x48/home/x48-agent/repos/navier-stokes-master` as a clone whose
origin matches `MatthewUtzig/navier-stokes` and whose AGENTS declares that
canonical target. It is a `blob:none` promisor clone. Its current object
availability, working-tree state and code revision were not queried with
Git because the resource comparison failed.

The older `/srv/x48/data/nat-navier-stokes-no-29` checkout points at
`AvenueCo/nat-navier-stokes-no-29`; it was not substituted for the canonical
repository. The recovery/deposit directory is a handoff store, not evidence
of a canonical checked-out revision.

The inspected `/etc/systemd/system` and `/usr/local/bin` inventories and
the existing Moana reconciliation note did not expose a signed four-worker
roster or authenticated scheduler authority. This is a scoped discovery
result, not proof that no such service exists elsewhere. Historical notes
were treated as context, not current admission.

## Exact captured X48 sample

```json
{
  "cpu_busy_pct": 54.02609995555735,
  "dispatch_authorized": false,
  "first": {
    "boot_id": "eb1c1ae1-26f5-4dab-b2bb-bbc5fa9d0722",
    "cgroup": {
      "cpu.max": "max 100000",
      "cpuset.cpus.effective": null,
      "memory.current": "635908325376",
      "memory.max": "max",
      "pids.current": "3043",
      "pids.max": "629145"
    },
    "cgroup_path": "/system.slice/gary-i8g48-commander.service",
    "cpu_affinity_count": 192,
    "cpu_ticks": [
      691251643,
      13220117,
      589235992,
      2396576490,
      84010172,
      0,
      1758976,
      0
    ],
    "loadavg": "173.50 171.36 163.92 121/56059 2958886",
    "memory": {
      "MemAvailable": "1029790976 kB",
      "MemTotal": "1557265684 kB",
      "SwapFree": "3041307056 kB"
    },
    "monotonic_ns": 201937344844823,
    "mounts": [
      {
        "error_type": "PermissionError",
        "path": "/"
      },
      {
        "device": 49,
        "free_bytes": 422324862976,
        "free_inodes": 824853368,
        "path": "/srv/x48/home/x48-agent",
        "total_bytes": 7312942301184,
        "total_inodes": 850053174
      },
      {
        "device": 53,
        "free_bytes": 35347472056320,
        "free_inodes": 69038031504,
        "path": "/srv/x48/scratch",
        "total_bytes": 50508782632960,
        "total_inodes": 69115592554
      },
      {
        "device": 49,
        "free_bytes": 422324862976,
        "free_inodes": 824853368,
        "path": "/srv/x48/tmp",
        "total_bytes": 7312942301184,
        "total_inodes": 850053174
      },
      {
        "device": 28,
        "free_bytes": 793819213824,
        "free_inodes": 194657274,
        "path": "/dev/shm",
        "total_bytes": 797320028160,
        "total_inodes": 194658210
      }
    ],
    "processes": {
      "complete": true,
      "d_state": 81,
      "git_family": 215,
      "visited": 6885
    },
    "psi": {
      "cpu": "some avg10=0.06 avg60=0.32 avg300=0.28 total=1164402409\nfull avg10=0.00 avg60=0.00 avg300=0.00 total=0",
      "io": "some avg10=6.16 avg60=8.40 avg300=5.47 total=10375828020\nfull avg10=4.23 avg60=5.64 avg300=3.67 total=8814749045",
      "memory": "some avg10=0.00 avg60=0.01 avg300=0.00 total=127206797\nfull avg10=0.00 avg60=0.01 avg300=0.00 total=124255779"
    },
    "utc": "2026-12-07T05:29:43.030252+00:00"
  },
  "identity_observation": {
    "instance-id": "i-00a5050ab2ebdcd64",
    "instance-type": "i8g.48xlarge",
    "local-ipv4": "10.75.48.74",
    "placement/availability-zone": "us-east-2b",
    "subnet-id": "subnet-06edde6670e679177",
    "subnet-ipv4-cidr-block": "10.75.48.64/26",
    "vpc-id": "vpc-0b7cc71d868be429b"
  },
  "mode": "read_only_observation",
  "second": {
    "boot_id": "eb1c1ae1-26f5-4dab-b2bb-bbc5fa9d0722",
    "cgroup": {
      "cpu.max": "max 100000",
      "cpuset.cpus.effective": null,
      "memory.current": "640998338560",
      "memory.max": "max",
      "pids.current": "3069",
      "pids.max": "629145"
    },
    "cgroup_path": "/system.slice/gary-i8g48-commander.service",
    "cpu_affinity_count": 192,
    "cpu_ticks": [
      691285755,
      13220124,
      589255289,
      2396614284,
      84017894,
      0,
      1759048,
      0
    ],
    "loadavg": "174.18 171.54 164.02 103/56057 2962326",
    "memory": {
      "MemAvailable": "1025916952 kB",
      "MemTotal": "1557265684 kB",
      "SwapFree": "3041317304 kB"
    },
    "monotonic_ns": 201942556052571,
    "mounts": [
      {
        "error_type": "PermissionError",
        "path": "/"
      },
      {
        "device": 49,
        "free_bytes": 422324862976,
        "free_inodes": 824853368,
        "path": "/srv/x48/home/x48-agent",
        "total_bytes": 7312942301184,
        "total_inodes": 850053174
      },
      {
        "device": 53,
        "free_bytes": 35345281056768,
        "free_inodes": 69033752312,
        "path": "/srv/x48/scratch",
        "total_bytes": 50511322284032,
        "total_inodes": 69111319895
      },
      {
        "device": 49,
        "free_bytes": 422324862976,
        "free_inodes": 824853368,
        "path": "/srv/x48/tmp",
        "total_bytes": 7312942301184,
        "total_inodes": 850053174
      },
      {
        "device": 28,
        "free_bytes": 793819213824,
        "free_inodes": 194657274,
        "path": "/dev/shm",
        "total_bytes": 797320028160,
        "total_inodes": 194658210
      }
    ],
    "processes": {
      "complete": true,
      "d_state": 54,
      "git_family": 211,
      "visited": 6883
    },
    "psi": {
      "cpu": "some avg10=0.19 avg60=0.33 avg300=0.29 total=1164451550\nfull avg10=0.00 avg60=0.00 avg300=0.00 total=0",
      "io": "some avg10=7.10 avg60=8.43 avg300=5.52 total=10376353409\nfull avg10=5.14 avg60=5.73 avg300=3.72 total=8815138272",
      "memory": "some avg10=0.00 avg60=0.01 avg300=0.00 total=127216977\nfull avg10=0.00 avg60=0.01 avg300=0.00 total=124265853"
    },
    "utc": "2026-12-07T05:29:48.241454+00:00"
  }
}
```

