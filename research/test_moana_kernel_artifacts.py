"""Captured-artifact provenance, budgets, lifetimes and real native swaps."""
import ctypes
import errno
import gc
import hashlib
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

import moana_kernel_artifacts as artifacts
from moana_kernel_artifacts import DigestVerifiedKernelManager
from moana_kernel_loader import KernelBusyError, KernelError
from test_moana_kernel_loader import FakeLibrary


def digest(data):
    return hashlib.sha256(data).hexdigest()


@unittest.skipUnless(sys.platform.startswith("linux"), "Linux artifact adapter")
class ArtifactCaptureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="moana-artifact-tests-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.staging = self.root / "staging"
        self.staging.mkdir()
        self.source = self.root / "source.so"
        self.source.write_bytes(b"fixture-one")
        self.expected = digest(self.source.read_bytes())
        self.loads = []

    def manager(self, **options):
        def load(path):
            self.loads.append(path)
            return FakeLibrary(Path(path).stem)

        return DigestVerifiedKernelManager(
            digest_verifier=options.pop("digest_verifier", lambda _: self.expected),
            library_loader=options.pop("library_loader", load),
            staging_parent=self.staging,
            **options,
        )

    def test_snapshot_identity_private_permissions_and_source_independence(self):
        manager = self.manager()
        manager.swap(self.source)
        receipt = manager.current_artifact
        captured = Path(receipt["artifact_path"])
        self.assertEqual(receipt["sha256"], self.expected)
        self.assertEqual(receipt["size_bytes"], len(b"fixture-one"))
        self.assertEqual(captured.name, self.expected + ".so")
        self.assertNotEqual(captured, self.source)
        self.assertEqual(self.loads, [str(captured)])
        self.assertEqual(stat.S_IMODE(captured.stat().st_mode), 0o400)
        self.assertEqual(stat.S_IMODE(captured.parent.stat().st_mode), 0o700)
        self.source.write_bytes(b"replacement")
        self.assertEqual(captured.read_bytes(), b"fixture-one")
        self.assertEqual(manager.run(b"still-active"), b"still-active")
        receipt["sha256"] = "0" * 64
        self.assertEqual(manager.current_artifact["sha256"], self.expected)

    def test_verifier_result_requires_exact_authenticated_digest(self):
        for value in (True, False, None, 1, {}, "A" * 64, "0" * 63, "g" * 64):
            with self.subTest(value=value):
                manager = self.manager(digest_verifier=lambda _, value=value: value)
                with self.assertRaisesRegex(KernelError, "authenticated lowercase SHA-256"):
                    manager.swap(self.source)
                self.assertIsNone(manager.current_artifact)
                self.assertEqual(manager.artifact_count, 0)
        self.assertEqual(self.loads, [])
        self.assertEqual(list(self.staging.iterdir()), [])

    def test_digest_mismatch_and_verifier_exception_keep_previous_generation(self):
        manager = self.manager()
        manager.swap(self.source)
        receipt = manager.current_artifact
        self.source.write_bytes(b"unapproved replacement")
        with self.assertRaisesRegex(KernelError, "do not match authenticated digest"):
            manager.swap(self.source)
        self.assertEqual(manager.current_artifact, receipt)
        self.assertEqual(manager.artifact_count, 1)
        self.assertEqual(len(list(self.staging.iterdir())), 1)
        self.assertEqual(len(self.loads), 1)
        self.assertEqual(manager.run(b"old"), b"old")

        def unavailable(_):
            raise OSError("signer service unavailable")

        unavailable_manager = self.manager(digest_verifier=unavailable)
        with self.assertRaisesRegex(KernelError, "digest verifier failed"):
            unavailable_manager.swap(self.source)
        self.assertEqual(unavailable_manager.artifact_count, 0)

    def test_mutation_after_verification_rejects_captured_wrong_bytes(self):
        approved = self.expected

        def verify_then_replace(_):
            self.source.write_bytes(b"different bytes after verifier")
            return approved

        manager = self.manager(digest_verifier=verify_then_replace)
        with self.assertRaisesRegex(KernelError, "do not match authenticated digest"):
            manager.swap(self.source)
        self.assertEqual(self.loads, [])
        self.assertEqual(manager.artifact_bytes, 0)
        self.assertEqual(list(self.staging.iterdir()), [])

    def test_nonregular_symlink_and_empty_sources_rejected_without_native_load(self):
        directory = self.root / "directory.so"
        directory.mkdir()
        fifo = self.root / "fifo.so"
        os.mkfifo(fifo)
        symlink = self.root / "symlink.so"
        symlink.symlink_to(self.source)
        empty = self.root / "empty.so"
        empty.touch()
        for source in (directory, fifo, symlink, empty):
            with self.subTest(source=source.name):
                manager = self.manager()
                with self.assertRaises(KernelError):
                    manager.swap(source)
                self.assertEqual(manager.artifact_count, 0)
        self.assertEqual(self.loads, [])
        self.assertEqual(list(self.staging.iterdir()), [])

    def test_count_and_total_byte_caps_preserve_active_artifact(self):
        first_size = self.source.stat().st_size
        for limits in ({"max_artifacts": 1}, {"max_total_bytes": first_size + 2}):
            with self.subTest(limits=limits):
                self.source.write_bytes(b"fixture-one")
                self.expected = digest(self.source.read_bytes())
                manager = self.manager(**limits)
                manager.swap(self.source)
                receipt = manager.current_artifact
                self.source.write_bytes(b"second-artifact")
                self.expected = digest(self.source.read_bytes())
                with self.assertRaisesRegex(KernelError, "budget"):
                    manager.swap(self.source)
                self.assertEqual(manager.current_artifact, receipt)
                self.assertEqual(manager.artifact_count, 1)
                self.assertEqual(manager.artifact_bytes, first_size)

    def test_size_limit_enforced_after_stale_stat_hint_and_capture_is_cleaned(self):
        manager = self.manager(max_artifact_bytes=12)
        real_fstat = os.fstat
        stat_calls = 0

        def change_after_stat(fd):
            nonlocal stat_calls
            result = real_fstat(fd)
            stat_calls += 1
            if stat_calls == 2:
                self.source.write_bytes(b"x" * 13)
            return result

        with patch.object(artifacts.os, "fstat", side_effect=change_after_stat):
            with self.assertRaisesRegex(KernelError, "byte budget"):
                manager.swap(self.source)
        self.assertEqual(manager.artifact_count, 0)
        self.assertEqual(self.loads, [])
        self.assertEqual(list(self.staging.iterdir()), [])

    def test_failed_exclusive_publication_cleans_pending_capture(self):
        manager = self.manager()
        with patch.object(artifacts.os, "link", side_effect=FileExistsError("occupied")):
            with self.assertRaisesRegex(KernelError, "unable to capture"):
                manager.swap(self.source)
        self.assertEqual(manager.artifact_count, 0)
        self.assertEqual(manager.artifact_bytes, 0)
        self.assertEqual(self.loads, [])
        self.assertEqual(list(self.staging.iterdir()), [])
        self.assertEqual(manager.swap(self.source), self.expected)

    def test_destination_wrapper_failure_closes_raw_descriptor(self):
        manager = self.manager()
        real_fdopen = os.fdopen
        failed_descriptors = []

        def reject_destination(fd, mode):
            if mode == "wb":
                failed_descriptors.append(fd)
                raise OSError(errno.EMFILE, "destination wrapper failed")
            return real_fdopen(fd, mode)

        with patch.object(artifacts.os, "fdopen", side_effect=reject_destination):
            with self.assertRaisesRegex(KernelError, "unable to capture"):
                manager.swap(self.source)
        self.assertEqual(len(failed_descriptors), 1)
        with self.assertRaises(OSError) as caught:
            os.fstat(failed_descriptors[0])
        self.assertEqual(caught.exception.errno, errno.EBADF)
        self.assertEqual(manager.artifact_count, 0)
        self.assertEqual(self.loads, [])
        self.assertEqual(list(self.staging.iterdir()), [])
        self.assertEqual(manager.swap(self.source), self.expected)

    def test_exact_size_boundary_and_cached_digest_reuse(self):
        size = self.source.stat().st_size
        manager = self.manager(max_artifact_bytes=size, max_total_bytes=size, max_artifacts=1)
        manager.swap(self.source)
        first = manager.current_artifact
        manager.swap(self.source)
        self.assertEqual(manager.current_artifact, first)
        self.assertEqual(manager.artifact_count, 1)
        self.assertEqual(manager.artifact_bytes, size)
        self.assertEqual(self.loads, [first["artifact_path"]] * 2)

    def test_live_handle_keeps_artifact_after_manager_is_collected(self):
        manager = self.manager()
        manager.swap(self.source)
        captured = Path(manager.current_artifact["artifact_path"])
        with manager.lease() as handle:
            pass
        del manager
        gc.collect()
        self.assertTrue(captured.exists())
        self.assertEqual(handle.run(b"retained"), b"retained")
        del handle
        gc.collect()
        self.assertFalse(captured.exists())

    def test_capture_and_verifier_share_native_operation_gate(self):
        entered = threading.Event()
        release = threading.Event()
        block = False

        def verifier(_):
            if block:
                entered.set()
                if not release.wait(5):
                    raise RuntimeError("test verifier timed out")
            return self.expected

        manager = self.manager(digest_verifier=verifier)
        manager.swap(self.source)
        block = True
        outcomes = []

        def swap():
            try:
                outcomes.append(manager.swap(self.source))
            except BaseException as exc:
                outcomes.append(exc)

        thread = threading.Thread(target=swap, daemon=True)
        try:
            thread.start()
            self.assertTrue(entered.wait(2))
            with self.assertRaises(KernelBusyError):
                manager.run(b"overlap")
            with self.assertRaises(KernelBusyError):
                manager.swap(self.source)
        finally:
            release.set()
            thread.join(5)
        self.assertFalse(thread.is_alive())
        self.assertEqual(outcomes, [self.expected])

    def test_configuration_is_strict_and_bounded(self):
        for option in ("max_artifact_bytes", "max_total_bytes", "max_artifacts"):
            for value in (0, -1, True, 1.5, 2**40):
                with self.subTest(option=option, value=value), self.assertRaises(ValueError):
                    self.manager(**{option: value})
        with self.assertRaises(ValueError):
            self.manager(digest_verifier=None)


_C_ABI_FIXTURE = r"""
#include <stdint.h>
#include <stddef.h>
typedef struct {
    uint32_t abi_version, flags;
    const uint8_t *input_ptr;
    uint64_t input_len;
    uint8_t *output_ptr;
    uint64_t output_capacity;
    uint64_t *output_len;
} Context;
typedef struct {
    uint32_t abi_version, struct_size;
    const char *name;
    int32_t (*self_test)(void);
    int32_t (*run)(const Context *);
} Kernel;
static int32_t self_test(void) { return 0; }
static int32_t run(const Context *ctx) {
    if (!ctx || ctx->abi_version != 1 || !ctx->output_len) return -1;
    if (ctx->output_capacity < 1 || !ctx->output_ptr) return -2;
    ctx->output_ptr[0] = MARKER;
    *ctx->output_len = 1;
    return 0;
}
static const Kernel kernel = {1, sizeof(Kernel), NAME, self_test, run};
const Kernel *moana_kernel_v1(void) { return &kernel; }
"""


@unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("cc"), "Linux and C compiler required")
class NativeArtifactSwapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.build = tempfile.TemporaryDirectory(prefix="moana-native-fixture-")
        cls.addClassCleanup(cls.build.cleanup)
        cls.images = {}
        for value in (1, 2):
            source = Path(cls.build.name) / f"marker{value}.c"
            target = source.with_suffix(".so")
            source.write_text(f'#define MARKER {value}\n#define NAME "marker-{value}"\n' + _C_ABI_FIXTURE)
            subprocess.run(
                [shutil.which("cc"), "-shared", "-fPIC", "-O0", str(source), "-o", str(target)],
                check=True, capture_output=True, timeout=15,
            )
            cls.images[value] = target.read_bytes()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="moana-native-swap-")
        self.addCleanup(self.tmp.cleanup)
        self.source = Path(self.tmp.name) / "plugin.so"
        self.source.write_bytes(self.images[1])
        self.expected = digest(self.images[1])

    def test_real_abi_switches_markers_at_same_source_path_and_retains_old_handle(self):
        manager = DigestVerifiedKernelManager(digest_verifier=lambda _: self.expected)
        self.assertEqual(manager.swap(self.source), "marker-1")
        self.assertEqual(manager.run(b"", output_capacity=1), b"\x01")
        first = manager.current_artifact
        with manager.lease() as old:
            replacement = self.source.with_name("replacement.so")
            replacement.write_bytes(self.images[2])
            os.replace(replacement, self.source)
            self.expected = digest(self.images[2])
            self.assertEqual(manager.swap(self.source), "marker-2")
            self.assertEqual(manager.run(b"", output_capacity=1), b"\x02")
            self.assertEqual(old.run(b"", output_capacity=1), b"\x01")
            self.assertTrue(Path(first["artifact_path"]).exists())
        second = manager.current_artifact
        self.assertNotEqual(first["artifact_path"], second["artifact_path"])
        self.assertNotEqual(first["sha256"], second["sha256"])
        self.assertEqual(second["sha256"], self.expected)
        self.assertEqual(manager.retired_count, 0)

    def test_replacing_source_at_native_load_does_not_change_verified_capture(self):
        approved = self.expected

        def replace_then_load(captured_path):
            self.source.write_bytes(self.images[2])
            return ctypes.CDLL(captured_path)

        manager = DigestVerifiedKernelManager(
            digest_verifier=lambda _: approved, library_loader=replace_then_load,
        )
        self.assertEqual(manager.swap(self.source), "marker-1")
        self.assertEqual(manager.run(b"", output_capacity=1), b"\x01")
        self.assertEqual(manager.current_artifact["sha256"], approved)
        self.assertEqual(digest(self.source.read_bytes()), digest(self.images[2]))


if __name__ == "__main__":
    unittest.main()
