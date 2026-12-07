"""Bind schema/artifact validation and signature trust to one byte snapshot."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

KERNEL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KERNEL_ROOT))

import registry
import runtime
import test_runtime as lifecycle_fixtures


class ManifestSnapshotTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.pack = lifecycle_fixtures.RuntimeLifecycleTests().make_signed_pack(Path(temporary.name))
        self.path = self.pack / "manifest.json"
        self.original = self.path.read_bytes()
        self.original_digest = hashlib.sha256(self.original).hexdigest()

    def replacement(self):
        manifest = json.loads(self.original)
        manifest["pack_id"] = "different.signed-pack"
        manifest["resource_profile"]["max_memory_mib"] = 256
        manifest["artifacts"][0]["sha256"] = "f" * 64
        manifest["backends"][0]["artifact_sha256"] = "f" * 64
        return json.dumps(manifest, sort_keys=True).encode()

    @staticmethod
    def trust_exact_bytes(expected):
        # A deterministic host-verifier stand-in, not cryptographic evidence.
        # Model independently trusted signed snapshots, without trusting disk.
        return lambda manifest, raw, root: raw == expected

    def test_replaced_manifest_is_never_staged_under_an_earlier_validation(self):
        replacement = self.replacement()
        machine = runtime.MoanaKernelRuntime(trust_verifier=self.trust_exact_bytes(replacement))

        def replace_before_validation(root, raw):
            self.path.write_bytes(replacement)
            return registry.validate_pack_bytes(root, raw)

        with patch("runtime.validate_pack_bytes", side_effect=replace_before_validation):
            with self.assertRaisesRegex(runtime.AdmissionError, "did not positively authenticate"):
                machine.stage_pack("replacement", self.pack)
        self.assertFalse(registry.validate_pack(self.pack)["artifact_hashes_valid"])
        with self.assertRaises(runtime.StateError):
            machine.generation_snapshot("replacement")

    def test_staged_metadata_and_digest_remain_bound_to_original_snapshot(self):
        replacement = self.replacement()
        machine = runtime.MoanaKernelRuntime(trust_verifier=self.trust_exact_bytes(self.original))

        def replace_after_validation(root, raw):
            report = registry.validate_pack_bytes(root, raw)
            self.path.write_bytes(replacement)
            return report

        with patch("runtime.validate_pack_bytes", side_effect=replace_after_validation):
            result = machine.stage_pack("original", self.pack)
        self.assertEqual(result["manifest_sha256"], self.original_digest)
        self.assertEqual(result["pack_id"], json.loads(self.original)["pack_id"])
        self.assertEqual(result["resource_profile"]["max_memory_mib"], 128)
        self.assertNotEqual(result["manifest_sha256"], hashlib.sha256(self.path.read_bytes()).hexdigest())

    def test_staging_opens_manifest_exactly_once(self):
        machine = runtime.MoanaKernelRuntime(trust_verifier=self.trust_exact_bytes(self.original))
        with patch("runtime.open_regular_file_beneath", wraps=registry.open_regular_file_beneath) as opening:
            machine.stage_pack("single-read", self.pack)
        self.assertEqual(opening.call_count, 1)
        self.assertEqual(opening.call_args.args[1], "manifest.json")

    def test_unsafe_manifest_read_still_raises_admission_error(self):
        machine = runtime.MoanaKernelRuntime(trust_verifier=self.trust_exact_bytes(self.original))
        with patch("runtime.open_regular_file_beneath", side_effect=ValueError("not a regular file")):
            with self.assertRaisesRegex(runtime.AdmissionError, "cannot read manifest safely"):
                machine.stage_pack("unsafe-file", self.pack)

    def test_signature_callback_mutation_cannot_rewrite_resource_contract(self):
        def verifier(manifest, raw, _root):
            if raw != self.original:
                return False
            manifest["pack_id"] = "mutated.callback-pack"
            manifest["resource_profile"]["max_cpu_threads"] = 64
            manifest["resource_profile"]["max_memory_mib"] = 100000
            manifest["artifacts"].clear()
            return True

        machine = runtime.MoanaKernelRuntime(trust_verifier=verifier)
        staged = machine.stage_pack("unchanged", self.pack)
        self.assertEqual(staged["manifest_sha256"], self.original_digest)
        self.assertEqual(staged["pack_id"], json.loads(self.original)["pack_id"])
        self.assertEqual(staged["resource_profile"]["max_cpu_threads"], 1)
        self.assertEqual(staged["resource_profile"]["max_memory_mib"], 128)
        machine.initialize_generation("unchanged", lambda _metadata: True)
        machine.activate_generation("unchanged")
        with self.assertRaises(runtime.AdmissionError):
            machine.issue_lease("over-budget", cpu_threads=2, memory_mib=128, runtime_seconds=10)

    def test_artifact_change_before_hash_check_is_rejected_before_trust(self):
        verifier = Mock(return_value=True)
        machine = runtime.MoanaKernelRuntime(trust_verifier=verifier)

        def change_artifact(root, raw):
            (self.pack / "verify.py").write_bytes(b"changed artifact\n")
            return registry.validate_pack_bytes(root, raw)

        with patch("runtime.validate_pack_bytes", side_effect=change_artifact):
            with self.assertRaisesRegex(runtime.AdmissionError, "SHA-256 mismatch"):
                machine.stage_pack("artifact-changed", self.pack)
        verifier.assert_not_called()

    def test_byte_validator_preserves_digest_and_never_claims_execution(self):
        self.path.write_bytes(self.replacement())
        report = registry.validate_pack_bytes(self.pack, self.original)
        self.assertTrue(report["manifest_valid"])
        self.assertTrue(report["artifact_hashes_valid"])
        self.assertEqual(report["manifest_sha256"], self.original_digest)
        for field in ("trusted", "execution_allowed", "dispatch_authorized"):
            self.assertFalse(report[field])
        replacement_report = registry.validate_pack(self.pack)
        self.assertFalse(replacement_report["artifact_hashes_valid"])

    def test_snapshot_parser_rejects_duplicate_keys_and_mutable_byte_buffers(self):
        bad_values = (self.original.decode(), bytearray(self.original), memoryview(self.original),
                      b'{"pack_id":"a","pack_id":"b"}', b"\xff", b"{")
        for value in bad_values:
            with self.subTest(type=type(value).__name__):
                report = registry.validate_pack_bytes(self.pack, value)
                self.assertFalse(report["manifest_valid"])
                self.assertFalse(report["artifact_hashes_valid"])
                self.assertFalse(report["dispatch_authorized"])


if __name__ == "__main__":
    unittest.main()
