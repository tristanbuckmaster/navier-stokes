#!/usr/bin/env python3
"""Read-only Moana X24 resource preflight; never dispatches, builds, or transfers."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import urllib.error
import urllib.request
import ipaddress
import re


_IMDS_ROOT = "http://169.254.169.254/latest/"
_IMDS_TIMEOUT_SECONDS = 0.75
_IMDS_MAX_RESPONSE_BYTES = 16 * 1024
_IMDS_MAC = r"(?:[0-9a-f]{2}:){5}[0-9a-f]{2}"
_IMDS_METADATA_PATH = re.compile(
    r"meta-data/network/interfaces/macs/(?:"
    + _IMDS_MAC
    + r"/(?:vpc-id|subnet-id|subnet-ipv4-cidr-block|local-ipv4s|interface-id))?"
)


class _NoIMDSRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _build_imds_opener():
    # The IMDSv2 token is a credential. Never send it through environment
    # proxies or follow a metadata response to a different endpoint.
    return urllib.request.build_opener(
        urllib.request.ProxyHandler({}), _NoIMDSRedirect()
    )


_IMDS_OPENER = _build_imds_opener()


def _imds_read(request: urllib.request.Request) -> str | None:
    """Bounded read from the fixed metadata endpoint; errors reveal no token."""
    url = request.full_url
    token_request = url == _IMDS_ROOT + "api/token" and request.get_method() == "PUT"
    metadata_request = (
        request.get_method() == "GET" and url.startswith(_IMDS_ROOT)
        and _IMDS_METADATA_PATH.fullmatch(url[len(_IMDS_ROOT):]) is not None
    )
    if not (token_request or metadata_request):
        return None
    try:
        with _IMDS_OPENER.open(request, timeout=_IMDS_TIMEOUT_SECONDS) as response:
            if response.geturl() != request.full_url:
                return None
            raw = response.read(_IMDS_MAX_RESPONSE_BYTES + 1)
            if len(raw) > _IMDS_MAX_RESPONSE_BYTES:
                return None
            value = raw.decode("utf-8").strip()
            return value or None
    except (OSError, urllib.error.URLError, UnicodeError, ValueError):
        return None


def _imds_token() -> str | None:
    request = urllib.request.Request(
        _IMDS_ROOT + "api/token", data=b"", method="PUT",
        headers={"X-aws-ec2-metadata-token-ttl-seconds": "60"},
    )
    token = _imds_read(request)
    # A token is only ever held in memory and copied into a request header.
    # Reject control characters before the HTTP library sees that header.
    if token is None or any(ord(char) < 33 or ord(char) > 126 for char in token):
        return None
    return token


def parse_mountinfo(text: str) -> list[dict]:
    mounts = []
    for line in text.splitlines():
        left, sep, right = line.partition(" - ")
        if not sep:
            raise ValueError("malformed mountinfo separator")
        a, b = left.split(), right.split()
        if len(a) < 6 or len(b) < 3:
            raise ValueError("malformed mountinfo record")
        mountpoint = a[4].replace("\\040", " ").replace("\\011", "\t").replace("\\134", "\\")
        mounts.append({
            "mount_id": int(a[0]), "parent_id": int(a[1]), "device": a[2],
            "root": a[3], "mountpoint": mountpoint,
            "mount_options": a[5].split(","), "fs_type": b[0],
            "source": b[1], "super_options": b[2].split(","),
        })
    return mounts


def resolve_mount(path: str, mounts: list[dict]) -> dict:
    target = os.path.realpath(path)
    candidates = []
    for mount in mounts:
        mp = os.path.realpath(mount["mountpoint"])
        if target == mp or target.startswith(mp.rstrip("/") + "/"):
            candidates.append((len(mp), mount))
    if not candidates:
        raise ValueError(f"no mount covers {path}")
    candidates.sort(key=lambda item: item[0], reverse=True)
    if len(candidates) > 1 and candidates[0][0] == candidates[1][0]:
        raise ValueError(f"ambiguous longest-prefix mount for {path}")
    return candidates[0][1]


def read_text(path: str) -> str | None:
    try:
        return Path(path).read_text().strip()
    except (OSError, UnicodeError):
        return None


def parse_limit(value: str | None) -> int | None:
    if value is None or value == "max":
        return None
    try:
        n = int(value)
        return n if n >= 0 else None
    except ValueError:
        return None


def valid_limit_token(value: str | None) -> bool:
    if value == "max":
        return True
    return value is not None and value.isdigit()


def cpu_set_count(value: str | None) -> int | None:
    if not value:
        return None
    cpus: set[int] = set()
    try:
        for part in value.split(","):
            ends = part.split("-")
            if len(ends) == 1:
                lo = hi = int(ends[0])
            elif len(ends) == 2:
                lo, hi = map(int, ends)
            else:
                return None
            if lo < 0 or hi < lo:
                return None
            for cpu in range(lo, hi + 1):
                if cpu in cpus:
                    return None
                cpus.add(cpu)
        return len(cpus) if cpus else None
    except ValueError:
        return None


def valid_cpu_set(value: str | None) -> bool:
    return cpu_set_count(value) is not None


def cgroup_snapshot(proc_cgroup: str, cgroup_root: str = "/sys/fs/cgroup") -> dict:
    rel = None
    for line in proc_cgroup.splitlines():
        parts = line.split(":", 2)
        if len(parts) == 3 and parts[0] == "0" and parts[1] == "":
            rel = parts[2].lstrip("/")
            break
    if rel is None:
        return {"valid": False, "error": "unified cgroup v2 path missing"}
    base = Path(cgroup_root) / rel
    cpu_max = read_text(str(base / "cpu.max"))
    cpus = read_text(str(base / "cpuset.cpus.effective"))
    mem_cur = parse_limit(read_text(str(base / "memory.current")))
    mem_max_raw = read_text(str(base / "memory.max"))
    pids_cur = parse_limit(read_text(str(base / "pids.current")))
    pids_max_raw = read_text(str(base / "pids.max"))
    quota = period = None
    if cpu_max:
        fields = cpu_max.split()
        if len(fields) == 2 and fields[0] != "max":
            try:
                quota, period = int(fields[0]), int(fields[1])
            except ValueError:
                pass
    cpu_fields = cpu_max.split() if cpu_max else []
    cpu_ok = (
        len(cpu_fields) == 2
        and (cpu_fields[0] == "max" or cpu_fields[0].isdigit())
        and cpu_fields[1].isdigit() and int(cpu_fields[1]) > 0
    )
    limits_ok = valid_limit_token(mem_max_raw) and valid_limit_token(pids_max_raw)
    cpuset_count = cpu_set_count(cpus)
    quota_capacity = (quota / period) if quota is not None and period else None
    effective_cpu_capacity = (
        min(float(cpuset_count), quota_capacity)
        if cpuset_count is not None and quota_capacity is not None
        else float(cpuset_count) if cpuset_count is not None and len(cpu_fields) == 2 and cpu_fields[0] == "max"
        else None
    )
    memory_max = parse_limit(mem_max_raw)
    pids_max = parse_limit(pids_max_raw)
    return {
        "valid": cpu_ok and cpuset_count is not None and mem_cur is not None
                 and mem_max_raw is not None and pids_cur is not None
                 and pids_max_raw is not None and limits_ok,
        "path": str(base), "cpu_max": cpu_max, "cpu_quota": quota,
        "cpu_period": period, "cpuset_cpus_effective": cpus,
        "cpuset_cpu_count": cpuset_count,
        "quota_cpu_capacity": quota_capacity,
        "effective_cpu_capacity": effective_cpu_capacity,
        "memory_current_bytes": mem_cur, "memory_max_bytes": memory_max,
        "memory_headroom_bytes": max(memory_max - mem_cur, 0) if memory_max is not None else None,
        "pids_current": pids_cur, "pids_max": pids_max,
        "pids_headroom": max(pids_max - pids_cur, 0) if pids_max is not None else None,
    }


def psi_snapshot(name: str) -> dict:
    result = {}
    raw = read_text(f"/proc/pressure/{name}")
    if raw is None:
        return result
    for line in raw.splitlines():
        fields = line.split()
        if not fields:
            continue
        result[fields[0]] = {
            k: float(v) for item in fields[1:]
            for k, sep, v in [item.partition("=")] if sep and k.startswith("avg")
        }
    return result


def imds_get(path: str, token: str) -> str | None:
    if (
        not isinstance(path, str)
        or _IMDS_METADATA_PATH.fullmatch(path) is None
        or not isinstance(token, str) or not token
        or len(token) > _IMDS_MAX_RESPONSE_BYTES
        or any(ord(char) < 33 or ord(char) > 126 for char in token)
    ):
        return None
    req = urllib.request.Request(
        _IMDS_ROOT + path,
        headers={"X-aws-ec2-metadata-token": token},
    )
    return _imds_read(req)


def parse_route_output(output: str | None) -> dict:
    if not output:
        return {"status": "unavailable", "route_class": "unknown"}
    line = output.splitlines()[0] if output.splitlines() else ""
    fields = line.split()
    if not fields or "unreachable" in fields:
        return {"status": "unreachable", "route_class": "unreachable", "raw": line}
    route = {"status": "available", "route_class": "via_gateway" if "via" in fields else "on_link"}
    if fields[0] == "local":
        route["route_class"] = "local_host"
    for key in ("via", "dev", "src"):
        if key in fields and fields.index(key) + 1 < len(fields):
            route[{"via": "next_hop", "dev": "device", "src": "source_ip"}[key]] = fields[fields.index(key) + 1]
    route["raw"] = line
    return route


def compare_vpc_ids(local_vpc: str | None, peer_vpc: str | None) -> str:
    if not local_vpc or not peer_vpc:
        return "unknown"
    return "same_vpc" if local_vpc == peer_vpc else "cross_vpc"


def compare_subnet(peer_ip: str | None, subnet_cidr: str | None) -> str:
    if not peer_ip or not subnet_cidr:
        return "unknown"
    try:
        return (
            "same_subnet"
            if ipaddress.ip_address(peer_ip) in ipaddress.ip_network(subnet_cidr, strict=False)
            else "different_subnet"
        )
    except ValueError:
        return "unknown"


def network_snapshot(peer_ip: str | None = None, peer_vpc_id: str | None = None) -> dict:
    token = _imds_token()
    if token is None:
        return {"metadata_available": False, "route_attestation_signed": False}
    macs = imds_get("meta-data/network/interfaces/macs/", token)
    raw_mac = macs.splitlines()[0].strip().rstrip("/").lower() if macs else None
    mac = raw_mac + "/" if raw_mac and re.fullmatch(_IMDS_MAC, raw_mac) else None
    fields = {}
    if mac:
        for key in ("vpc-id", "subnet-id", "subnet-ipv4-cidr-block", "local-ipv4s", "interface-id"):
            fields[key] = imds_get("meta-data/network/interfaces/macs/" + mac + key, token)
    route = None
    subnet_relation = compare_subnet(peer_ip, fields.get("subnet-ipv4-cidr-block"))
    if peer_ip:
        try:
            completed = subprocess.run(
                ["ip", "route", "get", peer_ip], capture_output=True, text=True,
                timeout=1.0, check=False,
            )
            route = parse_route_output(completed.stdout if completed.returncode == 0 else completed.stderr)
        except (OSError, subprocess.TimeoutExpired):
            route = {"status": "unavailable", "route_class": "unknown"}
    local_vpc = fields.get("vpc-id")
    relation = compare_vpc_ids(local_vpc, peer_vpc_id)
    return {
        "metadata_available": bool(local_vpc and fields.get("subnet-id")),
        "vpc_id": local_vpc, "subnet_id": fields.get("subnet-id"),
        "subnet_ipv4_cidr": fields.get("subnet-ipv4-cidr-block"),
        "local_ipv4s": fields.get("local-ipv4s"),
        "interface_id": fields.get("interface-id"),
        "peer_ip": peer_ip, "peer_vpc_relation": relation,
        "peer_subnet_relation": subnet_relation,
        "peer_route": route, "route_attestation_signed": False,
    }


def snapshot(paths: list[str], peer_ip: str | None = None, peer_vpc_id: str | None = None) -> dict:
    mounts = parse_mountinfo(Path("/proc/self/mountinfo").read_text())
    mount_rows = []
    mount_errors = []
    for path in paths:
        try:
            m = resolve_mount(path, mounts)
            st = os.statvfs(path)
            mount_rows.append({
                "path": path, "mount_id": m["mount_id"], "device": m["device"],
                "mountpoint": m["mountpoint"], "fs_type": m["fs_type"],
                "readonly": "ro" in m["mount_options"],
                "free_bytes": st.f_bavail * st.f_frsize,
                "free_inodes": st.f_favail,
            })
        except (OSError, ValueError) as exc:
            mount_errors.append({"path": path, "error": str(exc)})
    load = [float(x) for x in Path("/proc/loadavg").read_text().split()[:3]]
    cg = cgroup_snapshot(Path("/proc/self/cgroup").read_text())
    required = len(mount_rows) == len(paths) and not mount_errors and cg["valid"]
    return {
        "utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "hostname": os.uname().nodename, "logical_cpus": os.cpu_count(),
        "loadavg": load, "mounts": mount_rows, "mount_errors": mount_errors,
        "cgroup_v2": cg,
        "psi": {name: psi_snapshot(name) for name in ("cpu", "memory", "io")},
        "network": network_snapshot(peer_ip, peer_vpc_id),
        "snapshot_complete": required,
        "dispatch_admissible": False,
        "dispatch_reason": "read-only preflight supplies no signed worker identity, task lease, reservation, or VPC route attestation",
        "action": "NO_DISPATCH_NO_BUILD_NO_TRANSFER_NO_GIT_WRITE",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=1)
    ap.add_argument("--interval", type=float, default=300.0)
    ap.add_argument("--output", default="-")
    ap.add_argument("--paths", nargs="*", default=["/", "/home", "/tmp", "/dev/shm"])
    ap.add_argument("--peer-ip", default=None)
    ap.add_argument("--peer-vpc-id", default=None)
    args = ap.parse_args()
    if args.samples < 1 or args.samples > 1000 or args.interval < 0:
        raise SystemExit("invalid sample count or interval")
    out = None if args.output == "-" else open(args.output, "a", encoding="utf-8")
    try:
        for i in range(args.samples):
            record = snapshot(args.paths, args.peer_ip, args.peer_vpc_id)
            record["sample"] = i
            line = json.dumps(record, sort_keys=True)
            print(line, flush=True)
            if out:
                out.write(line + "\n")
                out.flush()
            if i + 1 < args.samples:
                time.sleep(args.interval)
    finally:
        if out:
            out.close()


if __name__ == "__main__":
    main()
