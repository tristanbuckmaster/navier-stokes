"""Actual constructor/ABI tests for sealed native artifact publication.

A tiny local C shared object exercises the existing C ABI and dlopen boundary.
This does not substitute for the separately opt-in Zig compiler tests.
"""
import concurrent.futures
import ctypes
import hashlib
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

import moana_kernel_artifact as artifacts
import moana_kernel_artifacts as digest_adapter
from moana_kernel_loader import KernelError, KernelManager


C_SOURCE = r'''
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>
#ifndef MODULE_NAME
#define MODULE_NAME "approved"
#endif
#ifndef MODULE_ABI
#define MODULE_ABI 1
#endif
struct context {
    uint32_t abi_version, flags;
    const uint8_t *input_ptr;
    uint64_t input_len;
    uint8_t *output_ptr;
    uint64_t output_capacity;
    uint64_t *output_len;
};
struct api {
    uint32_t abi_version, struct_size;
    const char *name;
    int32_t (*self_test)(void);
    int32_t (*run)(const struct context *);
};
__attribute__((constructor)) static void record_constructor(void) {
    const char *path = getenv("MOANA_NATIVE_TEST_MARKER");
    if (path) {
        int fd = open(path, O_WRONLY | O_CREAT | O_APPEND, 0600);
        if (fd >= 0) {
            const char *message = MODULE_NAME "\n";
            (void)write(fd, message, strlen(message));
            (void)close(fd);
        }
    }
}
static int32_t self_test(void) { return 0; }
static int32_t run(const struct context *ctx) {
    if (!ctx || ctx->abi_version != 1 || !ctx->output_len) return -1;
    if (ctx->input_len > ctx->output_capacity) return -2;
    if (ctx->input_len) memcpy(ctx->output_ptr, ctx->input_ptr, (size_t)ctx->input_len);
    *ctx->output_len = ctx->input_len;
    return 0;
}
static const struct api table = { MODULE_ABI, sizeof(struct api), MODULE_NAME, self_test, run };
const struct api *moana_kernel_v1(void) { return &table; }
'''


@unittest.skipUnless(sys.platform == "linux" and hasattr(os, "memfd_create"),
                     "Linux memfd required")
class ArtifactSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="moana-artifact-unit-")
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "source.bin"
        self.path.write_bytes(b"artifact-data")

    def test_snapshot_is_sealed_before_it_can_be_verified(self):
        import fcntl
        before = artifacts.native_artifact_usage()
        snapshot = artifacts.snapshot_native_artifact(str(self.path))
        try:
            identity = snapshot.identity
            descriptor = int(identity.snapshot_path.rsplit("/", 1)[1])
            required = 15  # Linux UAPI F_SEAL_SEAL|SHRINK|GROW|WRITE.
            self.assertEqual(identity.seals & required, required)
            self.assertEqual(fcntl.fcntl(descriptor, 1034) & required, required)
            self.assertEqual(identity.size_bytes, len(b"artifact-data"))
            self.assertEqual(identity.snapshot_mode, 0o500)
            self.assertEqual(identity.sha256, hashlib.sha256(b"artifact-data").hexdigest())
            self.assertEqual(Path(identity.snapshot_path).read_bytes(), b"artifact-data")
            self.path.write_bytes(b"changed-after-copy")
            self.assertEqual(Path(identity.snapshot_path).read_bytes(), b"artifact-data")
            for operation in (lambda: os.write(descriptor, b"x"),
                              lambda: os.ftruncate(descriptor, 1),
                              lambda: os.ftruncate(descriptor, identity.size_bytes + 1)):
                with self.assertRaises(OSError):
                    operation()
        finally:
            snapshot.close_if_unloaded()
        self.assertEqual(artifacts.native_artifact_usage(), before)
        self.assertFalse(Path(identity.snapshot_path).exists())

    def test_nonregular_zero_and_oversize_files_fail_before_copy(self):
        before = artifacts.native_artifact_usage()
        fifo = Path(self.tmp.name) / "fifo"
        os.mkfifo(fifo)
        for path in (fifo, Path(self.tmp.name)):
            with self.assertRaisesRegex(artifacts.ArtifactError, "regular"):
                artifacts.snapshot_native_artifact(str(path))
        self.path.write_bytes(b"")
        with self.assertRaisesRegex(artifacts.ArtifactError, "byte limit"):
            artifacts.snapshot_native_artifact(str(self.path))
        self.path.write_bytes(b"12345")
        with self.assertRaisesRegex(artifacts.ArtifactError, "byte limit"):
            artifacts.snapshot_native_artifact(str(self.path), 4)
        self.assertEqual(artifacts.native_artifact_usage(), before)

    def test_growth_shrink_and_sealing_failures_release_every_reservation(self):
        before = artifacts.native_artifact_usage()
        original_read = os.read
        for replacement, message in ((b"123456", "grew"), (b"123", "shrank")):
            self.path.write_bytes(b"12345")
            first = [True]
            def changing_read(descriptor, count):
                if first[0]:
                    first[0] = False
                    self.path.write_bytes(replacement)
                return original_read(descriptor, count)
            with patch.object(artifacts.os, "read", side_effect=changing_read):
                with self.assertRaisesRegex(artifacts.ArtifactError, message):
                    artifacts.snapshot_native_artifact(str(self.path))
            self.assertEqual(artifacts.native_artifact_usage(), before)
        import fcntl
        with patch.object(fcntl, "fcntl", side_effect=OSError("sealing unavailable")):
            with self.assertRaises(artifacts.ArtifactError):
                artifacts.snapshot_native_artifact(str(self.path))
        self.assertEqual(artifacts.native_artifact_usage(), before)

    def test_concurrent_copy_reservation_is_counted_before_allocation(self):
        baseline = artifacts.native_artifact_usage()
        entered, release = threading.Event(), threading.Event()
        original_read = os.read
        def paused_read(descriptor, count):
            entered.set()
            if not release.wait(5):
                raise RuntimeError("test coordination timed out")
            return original_read(descriptor, count)
        with patch.object(artifacts, "MAX_PROCESS_ARTIFACTS", baseline["reserved_count"] + 1), \
             patch.object(artifacts.os, "read", side_effect=paused_read):
            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                future = pool.submit(artifacts.snapshot_native_artifact, str(self.path))
                try:
                    self.assertTrue(entered.wait(5))
                    with self.assertRaisesRegex(artifacts.ArtifactError, "budget exhausted"):
                        artifacts.snapshot_native_artifact(str(self.path))
                finally:
                    release.set()
                snapshot = future.result(timeout=5)
                snapshot.close_if_unloaded()
        self.assertEqual(artifacts.native_artifact_usage(), baseline)

    def test_byte_budget_and_unsupported_platform_fail_closed(self):
        baseline = artifacts.native_artifact_usage()
        with patch.object(artifacts, "MAX_PROCESS_ARTIFACT_BYTES", baseline["reserved_bytes"]):
            with self.assertRaisesRegex(artifacts.ArtifactError, "budget exhausted"):
                artifacts.snapshot_native_artifact(str(self.path))
        with patch.object(artifacts.sys, "platform", "unsupported"):
            with self.assertRaisesRegex(artifacts.ArtifactError, "Linux"):
                artifacts.snapshot_native_artifact(str(self.path))
        self.assertEqual(artifacts.native_artifact_usage(), baseline)

    def test_alternate_module_imports_share_the_same_budget(self):
        name = "moana_artifact_alternate_fixture"
        spec = importlib.util.spec_from_file_location(name, artifacts.__file__)
        alternate = importlib.util.module_from_spec(spec)
        sys.modules[name] = alternate
        self.addCleanup(sys.modules.pop, name, None)
        spec.loader.exec_module(alternate)
        baseline = artifacts.native_artifact_usage()
        snapshot = artifacts.snapshot_native_artifact(str(self.path))
        try:
            self.assertEqual(alternate.native_artifact_usage(), artifacts.native_artifact_usage())
            with patch.object(alternate, "MAX_PROCESS_ARTIFACTS", baseline["reserved_count"] + 1):
                with self.assertRaisesRegex(alternate.ArtifactError, "budget exhausted"):
                    alternate.snapshot_native_artifact(str(self.path))
        finally:
            snapshot.close_if_unloaded()
        self.assertEqual(alternate.native_artifact_usage(), baseline)


@unittest.skipUnless(sys.platform == "linux" and hasattr(os, "memfd_create") and shutil.which("cc"),
                     "Linux memfd and an existing C compiler required")
class NativeConstructorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="moana-native-abi-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.root = Path(cls.tmp.name)
        source = cls.root / "fixture.c"
        source.write_text(C_SOURCE)
        cls.paths, cls.bytes = {}, {}
        for name, abi in (("approved", 1), ("second", 1), ("rejected", 99)):
            path = cls.root / (name + ".so")
            command = [shutil.which("cc"), "-shared", "-fPIC", "-O1", "-Wall", "-Wextra", "-Werror",
                       '-DMODULE_NAME="' + name + '"', "-DMODULE_ABI=" + str(abi),
                       str(source), "-o", str(path)]
            subprocess.run(command, check=True, capture_output=True, timeout=30)
            cls.paths[name], cls.bytes[name] = path, path.read_bytes()

    def setUp(self):
        self.case = tempfile.TemporaryDirectory(prefix="moana-native-case-")
        self.addCleanup(self.case.cleanup)
        self.source = Path(self.case.name) / "module.so"
        self.source.write_bytes(self.bytes["approved"])
        self.marker = Path(self.case.name) / "constructor.log"
        self.env = patch.dict(os.environ, {"MOANA_NATIVE_TEST_MARKER": str(self.marker)})
        self.env.start()
        self.addCleanup(self.env.stop)

    def manager(self, expected="approved", **kwargs):
        digest = hashlib.sha256(self.bytes[expected]).hexdigest()
        return KernelManager(native_artifact_verifier=lambda identity: identity.sha256 == digest, **kwargs)

    def test_approved_snapshot_loads_real_abi_and_retains_digest_provenance(self):
        manager = self.manager()
        self.assertEqual(manager.swap(str(self.source)), "approved")
        self.assertEqual(self.marker.read_text(), "approved\n")
        self.assertEqual(manager.run(b"native\0bytes"), b"native\0bytes")
        with manager.lease() as handle:
            identity = handle.artifact_identity
            self.assertEqual(identity.source_path, str(self.source))
            self.assertEqual(identity.sha256, hashlib.sha256(self.bytes["approved"]).hexdigest())
            self.assertEqual(identity.size_bytes, len(self.bytes["approved"]))
            self.assertEqual(identity.source_inode, self.source.stat().st_ino)
            self.assertNotEqual(identity.snapshot_path, identity.source_path)
            self.source.unlink()
            self.assertEqual(Path(identity.snapshot_path).read_bytes(), self.bytes["approved"])
            self.assertEqual(handle.run(b"retained"), b"retained")

    def test_rejected_digest_never_runs_a_constructor_and_reclaims_snapshot(self):
        self.source.write_bytes(self.bytes["rejected"])
        before = artifacts.native_artifact_usage()
        with self.assertRaisesRegex(KernelError, "manifest verification"):
            self.manager().swap(str(self.source))
        self.assertFalse(self.marker.exists())
        self.assertEqual(artifacts.native_artifact_usage(), before)

    def test_path_replacement_after_approval_cannot_change_loaded_bytes(self):
        expected = hashlib.sha256(self.bytes["approved"]).hexdigest()
        observed = []
        def verifier(identity):
            observed.append(identity)
            approved = identity.sha256 == expected
            self.source.write_bytes(self.bytes["rejected"])
            return approved
        manager = KernelManager(native_artifact_verifier=verifier)
        self.assertEqual(manager.swap(str(self.source)), "approved")
        self.assertEqual(self.marker.read_text(), "approved\n")
        self.assertEqual(self.source.read_bytes(), self.bytes["rejected"])
        self.assertEqual(Path(observed[0].snapshot_path).read_bytes(), self.bytes["approved"])

    def test_legacy_path_callback_cannot_approve_native_loading(self):
        called = []
        manager = KernelManager(manifest_verifier=lambda path: called.append(path) or True)
        with self.assertRaisesRegex(KernelError, "native_artifact_verifier"):
            manager.swap(str(self.source))
        self.assertEqual(called, [])
        self.assertFalse(self.marker.exists())

    def test_nonboolean_or_exceptional_native_approval_releases_budget(self):
        baseline = artifacts.native_artifact_usage()
        for result in (1, "yes", {}, None):
            manager = KernelManager(native_artifact_verifier=lambda _identity, r=result: r)
            with self.assertRaisesRegex(KernelError, "verification failed"):
                manager.swap(str(self.source))
            self.assertEqual(artifacts.native_artifact_usage(), baseline)
        def failed(_identity):
            raise OSError("no signature authority")
        with self.assertRaisesRegex(KernelError, "verifier failed"):
            KernelManager(native_artifact_verifier=failed).swap(str(self.source))
        self.assertEqual(artifacts.native_artifact_usage(), baseline)
        self.assertFalse(self.marker.exists())

    def test_postload_failure_retains_alias_and_previous_active_generation(self):
        manager = KernelManager(native_artifact_verifier=lambda _identity: True)
        manager.swap(str(self.source))
        before = artifacts.native_artifact_usage()
        self.source.write_bytes(self.bytes["rejected"])
        with self.assertRaisesRegex(KernelError, "ABI version"):
            manager.swap(str(self.source))
        self.assertEqual(manager.current_name, "approved")
        self.assertEqual(manager.run(b"still good"), b"still good")
        self.assertEqual(self.marker.read_text(), "approved\nrejected\n")
        self.assertEqual(artifacts.native_artifact_usage()["retained_count"], before["retained_count"] + 1)

    def test_swap_rollback_and_repeated_source_path_keep_distinct_native_generations(self):
        manager = KernelManager(native_artifact_verifier=lambda _identity: True)
        manager.swap(str(self.source))
        with manager.lease() as first:
            first_alias = first.artifact_identity.snapshot_path
            first_pointer = ctypes.addressof(first.api)
            self.source.write_bytes(self.bytes["second"])
            manager.swap(str(self.source))
            with manager.lease() as second:
                self.assertNotEqual(second.artifact_identity.snapshot_path, first_alias)
                self.assertNotEqual(ctypes.addressof(second.api), first_pointer)
                self.assertEqual(second.name, "second")
            epoch = manager.activation_epoch
            self.assertEqual(manager.rollback(expected_epoch=epoch), "approved")
            self.assertEqual(manager.run(b"rollback"), b"rollback")
            self.assertEqual(first.run(b"lease"), b"lease")
        self.assertEqual(self.marker.read_text(), "approved\nsecond\n")

    def test_native_limits_and_configuration_reject_before_verifier(self):
        called = []
        manager = KernelManager(native_artifact_verifier=lambda identity: called.append(identity) or True,
                                max_artifact_bytes=1)
        with self.assertRaisesRegex(KernelError, "byte limit"):
            manager.swap(str(self.source))
        self.assertEqual(called, [])
        self.assertFalse(self.marker.exists())
        for value in (True, 0, -1, artifacts.MAX_ARTIFACT_BYTES + 1, 1.0):
            with self.assertRaises(ValueError):
                KernelManager(max_artifact_bytes=value)
        with self.assertRaises(ValueError):
            KernelManager(native_artifact_verifier=True)

    def test_existing_digest_adapter_rechecks_its_sealed_bytes_before_constructor(self):
        expected = hashlib.sha256(self.bytes["approved"]).hexdigest()
        manager = digest_adapter.DigestVerifiedKernelManager(
            digest_verifier=lambda _path: expected, staging_parent=self.case.name)
        original_snapshot = artifacts.snapshot_native_artifact
        def replace_before_capture(path, limit):
            os.chmod(path, 0o600)
            Path(path).write_bytes(self.bytes["rejected"])
            return original_snapshot(path, limit)
        before = artifacts.native_artifact_usage()
        with patch.object(digest_adapter, "snapshot_native_artifact", side_effect=replace_before_capture):
            with self.assertRaisesRegex(KernelError, "sealed kernel bytes"):
                manager.swap(self.source)
        self.assertFalse(self.marker.exists())
        self.assertEqual(artifacts.native_artifact_usage(), before)

    def test_existing_digest_adapter_ignores_replacement_after_sealing(self):
        expected = hashlib.sha256(self.bytes["approved"]).hexdigest()
        manager = digest_adapter.DigestVerifiedKernelManager(
            digest_verifier=lambda _path: expected, staging_parent=self.case.name)
        original_snapshot = artifacts.snapshot_native_artifact
        def replace_after_capture(path, limit):
            snapshot = original_snapshot(path, limit)
            os.chmod(path, 0o600)
            Path(path).write_bytes(self.bytes["rejected"])
            return snapshot
        with patch.object(digest_adapter, "snapshot_native_artifact", side_effect=replace_after_capture):
            self.assertEqual(manager.swap(self.source), "approved")
        self.assertEqual(self.marker.read_text(), "approved\n")
        receipt = manager.current_artifact
        self.assertEqual(receipt["immutable_snapshot"]["sha256"], expected)
        self.assertEqual(manager.current_artifact_identity.sha256, expected)
        self.assertEqual(Path(receipt["immutable_snapshot"]["snapshot_path"]).read_bytes(),
                         self.bytes["approved"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
