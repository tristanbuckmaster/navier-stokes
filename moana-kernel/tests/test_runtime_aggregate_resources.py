#!/usr/bin/env python3
"""Regression tests for generation-wide local resource reservations.

Signature approval is a test double; these tests do not authorize fleet jobs.
"""
import concurrent.futures
import json
import shutil
import sys
import tempfile
import threading
import unittest
from pathlib import Path

KERNEL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KERNEL_ROOT))

from runtime import AdmissionError, LeaseState, MoanaKernelRuntime, StateError

PACK = KERNEL_ROOT / "packs" / "navier_stokes" / "finite_window_enstrophy"


class FakeClock:
    def __init__(self):
        self.value = 100.0

    def __call__(self):
        return self.value


class AggregateReservationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.clock = FakeClock()
        self.runtime = MoanaKernelRuntime(
            trust_verifier=lambda manifest, raw, root: True,
            clock=self.clock,
            max_inflight_leases=8,
        )
        self.prepare_generation("generation-1")
        self.runtime.activate_generation("generation-1")

    def prepare_generation(self, generation_id):
        pack = Path(self.temp.name) / generation_id
        shutil.copytree(PACK, pack)
        manifest_path = pack / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["trust_state"] = "signed"
        # Use explicit allowed fixture budgets, independent of pack tuning.
        manifest["resource_profile"]["max_cpu_threads"] = 1
        manifest["resource_profile"]["max_memory_mib"] = 256
        manifest["signature"] = {
            "algorithm": "test-only",
            "key_id": "not-a-production-key",
            "signature": "0" * 128,
        }
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        self.runtime.stage_pack(generation_id, pack)
        self.runtime.initialize_generation(generation_id, lambda metadata: True)

    def issue(self, task_id, memory=64, duration=10):
        return self.runtime.issue_lease(
            task_id, cpu_threads=1, memory_mib=memory, runtime_seconds=duration
        )

    def test_raised_count_limit_cannot_overcommit_cpu(self):
        self.issue("first")
        with self.assertRaisesRegex(AdmissionError, "aggregate.*max_cpu_threads"):
            self.issue("second")

    def test_aggregate_memory_is_checked_even_when_each_request_fits(self):
        self.issue("first", memory=160)
        # Both requests fit 256 MiB separately, but together reserve 320 MiB.
        with self.assertRaisesRegex(AdmissionError, "aggregate.*max_memory_mib"):
            self.issue("second", memory=160)

    def test_rejected_request_does_not_reserve_resources(self):
        first = self.issue("first", memory=80)
        for index in range(3):
            with self.assertRaises(AdmissionError):
                self.issue("rejected-" + str(index))
        current = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(current["active_leases"], 1)
        self.assertEqual(current["active_cpu_threads"], 1)
        self.assertEqual(current["active_memory_mib"], 80)
        self.runtime.release_lease(first["lease_id"])
        self.issue("replacement", memory=256)
        self.assertEqual(
            self.runtime.generation_snapshot("generation-1")["active_memory_mib"], 256
        )

    def test_release_reclaims_exact_reservation(self):
        lease = self.issue("first", memory=256)
        self.runtime.release_lease(lease["lease_id"])
        empty = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(
            (empty["active_leases"], empty["active_cpu_threads"], empty["active_memory_mib"]),
            (0, 0, 0),
        )
        replacement = self.issue("second", memory=256)
        self.assertEqual(replacement["state"], LeaseState.ACTIVE.value)

    def test_expiration_reclaims_budget_at_exact_deadline(self):
        lease = self.issue("first", memory=256, duration=10)
        self.clock.value = lease["expires_at"]
        replacement = self.issue("second", memory=256)
        self.assertEqual(replacement["state"], LeaseState.ACTIVE.value)
        self.assertEqual(
            self.runtime.lease_snapshot(lease["lease_id"])["state"], LeaseState.EXPIRED.value
        )
        with self.assertRaises(StateError):
            self.runtime.release_lease(lease["lease_id"])
        snapshot = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(snapshot["active_leases"], 1)
        self.assertEqual(snapshot["active_cpu_threads"], 1)
        self.assertEqual(snapshot["active_memory_mib"], 256)

    def test_generation_snapshot_excludes_expired_reservations(self):
        lease = self.issue("short", memory=128)
        self.clock.value = lease["expires_at"]
        snapshot = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(snapshot["active_leases"], 0)
        self.assertEqual(snapshot["active_cpu_threads"], 0)
        self.assertEqual(snapshot["active_memory_mib"], 0)

    def test_concurrent_callers_reserve_atomically(self):
        workers = 8
        barrier = threading.Barrier(workers)

        def attempt(index):
            barrier.wait(timeout=10)
            try:
                self.issue("parallel-" + str(index))
                return "admitted"
            except AdmissionError:
                return "rejected"

        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(attempt, range(workers)))
        self.assertEqual(results.count("admitted"), 1)
        self.assertEqual(results.count("rejected"), workers - 1)
        snapshot = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(snapshot["active_cpu_threads"], 1)
        self.assertEqual(snapshot["active_memory_mib"], 64)

    def test_replacement_generation_starts_with_no_reservations(self):
        lease = self.issue("old", memory=192)
        self.prepare_generation("generation-2")
        self.runtime.begin_drain("generation-1")
        with self.assertRaises(StateError):
            self.runtime.activate_generation("generation-2")
        self.runtime.release_lease(lease["lease_id"])
        activated = self.runtime.activate_generation("generation-2")
        self.assertEqual(activated["active_cpu_threads"], 0)
        self.assertEqual(activated["active_memory_mib"], 0)
        self.issue("new", memory=256)
        previous = self.runtime.generation_snapshot("generation-1")
        self.assertEqual(previous["active_cpu_threads"], 0)
        self.assertEqual(previous["active_memory_mib"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
