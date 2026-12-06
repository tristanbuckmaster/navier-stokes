"""Regression tests for the machine-readable Moana four-X24 contract."""
import json
from pathlib import Path
import unittest


CONTRACT_PATH = Path(__file__).with_name("moana_four_x24_contract_v1.json")


class MoanaFourX24ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))

    def test_coordinator_is_x48_and_not_a_worker(self):
        coordinator = self.contract["coordinator"]
        self.assertEqual(coordinator["worker_id"], "x48")
        self.assertFalse(coordinator["dispatch_research_jobs"])

    def test_exactly_four_required_x24_workers(self):
        workers = self.contract["workers"]
        self.assertEqual(
            [worker["worker_id"] for worker in workers],
            ["x24-1", "x24-2", "x24-3", "x24-4"],
        )
        self.assertTrue(all(worker["required"] for worker in workers))
        self.assertTrue(
            all(worker["instance_size_suffix"] == ".24xlarge" for worker in workers)
        )

    def test_worker_concurrency_is_bounded(self):
        for worker in self.contract["workers"]:
            self.assertEqual(worker["max_cpu_slots"], 2)
            self.assertEqual(worker["max_active_jobs"], 1)

    def test_admission_is_all_or_nothing_and_fail_closed(self):
        admission = self.contract["admission"]
        self.assertTrue(admission["all_workers_required"])
        self.assertTrue(admission["fail_closed"])
        self.assertTrue(admission["require_live_heartbeat"])
        self.assertTrue(admission["require_verified_instance_identity"])
        self.assertTrue(admission["require_verified_private_network_path"])
        for field in ("instance_id", "instance_type", "region", "availability_zone",
                      "vpc_id", "subnet_id", "private_ipv4", "agent_heartbeat"):
            self.assertIn(field, admission["identity_fields"])

    def test_no_public_or_direct_cross_vpc_egress(self):
        network = self.contract["network"]
        self.assertEqual(network["public_egress"], "deny")
        self.assertEqual(network["nat_gateway_sync"], "deny")
        self.assertEqual(network["internet_gateway_sync"], "deny")
        self.assertEqual(network["direct_cross_vpc_ec2_sync"], "deny")
        self.assertEqual(network["cross_region_sync"], "deny")
        allowed = {path["kind"] for path in network["allowed_private_paths"]}
        self.assertEqual(allowed, {"same_vpc_private", "regional_s3_gateway_mailbox"})

    def test_s3_mailbox_requires_private_same_region_evidence(self):
        mailbox = next(
            path for path in self.contract["network"]["allowed_private_paths"]
            if path["kind"] == "regional_s3_gateway_mailbox"
        )
        for field in (
            "requires_same_region",
            "requires_gateway_endpoint",
            "requires_private_route",
            "requires_iam_policy",
            "requires_encryption",
        ):
            self.assertTrue(mailbox[field])

    def test_artifacts_are_immutable_and_content_addressed(self):
        protocol = self.contract["artifact_protocol"]
        self.assertTrue(protocol["immutable"])
        self.assertTrue(protocol["content_addressed"])
        self.assertEqual(protocol["hash_algorithm"], "sha256")
        self.assertTrue(protocol["chunked_transfer"])
        self.assertFalse(protocol["whole_worktree_sync"])

    def test_kernel_swaps_only_at_task_boundaries(self):
        kernel = self.contract["kernel"]
        self.assertEqual(kernel["core_language"], "Zig")
        self.assertEqual(kernel["plugin_abi"], "versioned-c-compatible-v1")
        self.assertEqual(kernel["module_replacement"], "task-boundary-only")
        self.assertFalse(kernel["runtime_code_mutation"])
        self.assertEqual(kernel["aarch64_assembly"], "only-after-profiling")

    def test_nav_stokes_is_the_priority_domain(self):
        self.assertEqual(
            self.contract["primary_objective"],
            "unforced-3d-navier-stokes-blowup",
        )
        self.assertIn(
            "dss-profile-and-certificate-audit",
            self.contract["priority_domains"],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
