import copy
import json
import unittest
from pathlib import Path

from domain_plugins import RegistryError, validate_registry


EXAMPLE = Path(__file__).with_name("domain_plugins.example.json")


class DomainPluginRegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads(EXAMPLE.read_text())

    def test_planned_multidomain_registry_is_valid_but_loads_nothing(self):
        result = validate_registry(self.registry, host_architecture="aarch64")
        self.assertTrue(result["valid"])
        self.assertEqual(result["enabled_domains"], ("navier-stokes",))
        self.assertEqual(result["plugin_count"], 3)
        self.assertEqual(result["enabled_plugin_count"], 0)
        self.assertFalse(result["native_code_loaded"])
        self.assertFalse(result["dispatch_enabled"])

    def test_math_and_physics_remain_gated_until_primary_objective_complete(self):
        candidate = copy.deepcopy(self.registry)
        candidate["runtime_policy"]["enabled_domains"] = ["navier-stokes", "mathematics"]
        candidate["domains"][1]["state"] = "enabled"
        with self.assertRaisesRegex(RegistryError, "remain gated"):
            validate_registry(candidate, host_architecture="aarch64")
        result = validate_registry(candidate, host_architecture="aarch64", primary_objective_complete=True)
        self.assertIn("mathematics", result["enabled_domains"])

    def test_primary_objective_cannot_be_replaced(self):
        candidate = copy.deepcopy(self.registry)
        candidate["runtime_policy"]["primary_objective"] = "general-physics"
        with self.assertRaisesRegex(RegistryError, "primary objective"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_runtime_hot_swap_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["runtime_policy"]["swap_policy"] = "hot-patch"
        with self.assertRaisesRegex(RegistryError, "task boundaries"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_native_execution_requires_signature_and_sandbox(self):
        for key in ("native_execution_requires_signature", "native_execution_requires_sandbox"):
            candidate = copy.deepcopy(self.registry)
            candidate["runtime_policy"][key] = False
            with self.subTest(key=key), self.assertRaises(RegistryError):
                validate_registry(candidate, host_architecture="aarch64")

    def test_architecture_mismatch_is_rejected(self):
        with self.assertRaisesRegex(RegistryError, "does not match host"):
            validate_registry(self.registry, host_architecture="x86_64")

    def test_duplicate_plugin_id_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        candidate["plugins"].append(copy.deepcopy(candidate["plugins"][0]))
        with self.assertRaisesRegex(RegistryError, "duplicated"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_planned_plugin_cannot_claim_execution_artifacts(self):
        candidate = copy.deepcopy(self.registry)
        candidate["plugins"][0]["sha256"] = "a" * 64
        with self.assertRaisesRegex(RegistryError, "cannot claim"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_verified_plugin_requires_all_receipts(self):
        candidate = copy.deepcopy(self.registry)
        plugin = candidate["plugins"][0]
        plugin.update(status="verified", abi_version=1, target_architectures=["aarch64"], version="1.0.0",
                      artifact="plugins/ns/audit.so", sha256="a"*64, signature_ref="secret://ns/audit",
                      sandbox_profile="container:moana-plugin-v1", self_test_passed=True,
                      differential_test_passed=True, enabled=True)
        result = validate_registry(candidate, host_architecture="aarch64")
        self.assertEqual(result["enabled_plugin_count"], 1)
        del plugin["sandbox_profile"]
        with self.assertRaisesRegex(RegistryError, "sandbox profile"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_unsafe_artifact_path_is_rejected(self):
        candidate = copy.deepcopy(self.registry)
        plugin = candidate["plugins"][0]
        plugin.update(status="verified", abi_version=1, target_architectures=["aarch64"], version="1.0.0",
                      artifact="../../tmp/evil.so", sha256="a"*64, signature_ref="secret://ns/audit",
                      sandbox_profile="container:moana-plugin-v1", self_test_passed=True,
                      differential_test_passed=True, enabled=True)
        with self.assertRaisesRegex(RegistryError, "safe relative path"):
            validate_registry(candidate, host_architecture="aarch64")

    def test_unsupported_abi_and_target_are_rejected(self):
        candidate = copy.deepcopy(self.registry)
        plugin = candidate["plugins"][0]
        plugin.update(status="verified", abi_version=2, target_architectures=["x86_64"], version="1.0.0",
                      artifact="plugins/ns/audit.so", sha256="a"*64, signature_ref="secret://ns/audit",
                      sandbox_profile="container:moana-plugin-v1", self_test_passed=True,
                      differential_test_passed=True, enabled=True)
        with self.assertRaisesRegex(RegistryError, "ABI"):
            validate_registry(candidate, host_architecture="aarch64")
        plugin["abi_version"] = 1
        with self.assertRaisesRegex(RegistryError, "architecture"):
            validate_registry(candidate, host_architecture="aarch64")


if __name__ == "__main__":
    unittest.main()
