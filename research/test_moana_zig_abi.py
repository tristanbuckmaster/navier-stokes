"""Opt-in ABI replay of the actual Zig identity module.

Set MOANA_ZIG to a trusted Zig 0.17.1 compiler. This fixture builds with one
compiler job; it does not download a toolchain or authorize fleet execution.
The digest callback authenticates only this locally built test artifact, not a
production signature. AArch64 is cross-compiled and inspected, never executed
on a host of a different architecture.
"""
import ctypes
import hashlib
import os
from pathlib import Path
import platform
import shutil
import struct
import subprocess
import tempfile
import unittest

from moana_kernel_loader import (
    ABI_VERSION, KernelContextV1, KernelError, KernelManager, KernelV1,
)


@unittest.skipUnless(
    platform.system() == "Linux" and os.environ.get("MOANA_ZIG"),
    "opt in on Linux with MOANA_ZIG pointing to a trusted Zig 0.17.1 compiler",
)
class ZigKernelAbiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.compiler = str(Path(os.environ["MOANA_ZIG"]).resolve(strict=True))
        version = subprocess.run(
            [cls.compiler, "version"], check=True, capture_output=True,
            text=True, timeout=5,
        ).stdout.strip()
        if version != "0.17.1":
            raise RuntimeError("this reproducible ABI fixture requires Zig 0.17.1")
        machine = platform.machine().lower()
        host_targets = {"x86_64": "x86_64-linux-gnu", "aarch64": "aarch64-linux-gnu"}
        if machine not in host_targets:
            raise unittest.SkipTest("native replay is implemented for Linux x86_64 and AArch64")
        cls.tmp = tempfile.TemporaryDirectory(prefix="moana-zig-abi-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.root = Path(cls.tmp.name)
        cls.source = Path(__file__).with_name("moana_kernel_identity.zig")
        cls.libraries = {}
        cls.digests = {}
        # Both target checks reuse one bounded temporary cache, not the user's
        # global compiler cache. -j1 applies to compiler job concurrency.
        for target in ("x86_64-linux-gnu", "aarch64-linux-gnu"):
            output = cls.root / ("identity-" + target + ".so")
            command = [
                cls.compiler, "build-lib", str(cls.source), "-dynamic",
                "-O", "safe", "-j1", "-target", target, "-fstrip",
                "--cache-dir", str(cls.root / "local-cache"),
                "--global-cache-dir", str(cls.root / "global-cache"),
                "-femit-bin=" + str(output),
            ]
            built = subprocess.run(command, capture_output=True, text=True, timeout=90)
            if built.returncode:
                raise RuntimeError("Zig ABI fixture build failed: " + built.stderr[-8000:])
            cls.libraries[target] = output
            cls.digests[str(output)] = hashlib.sha256(output.read_bytes()).hexdigest()
        cls.host_library = cls.libraries[host_targets[machine]]

    def manager(self, limit=8192):
        def test_artifact_verifier(identity):
            expected = self.digests.get(identity.source_path)
            actual = hashlib.sha256(Path(identity.snapshot_path).read_bytes()).hexdigest()
            return expected is not None and identity.sha256 == actual == expected
        return KernelManager(native_artifact_verifier=test_artifact_verifier, max_buffer_bytes=limit)

    def test_elf_targets_and_native_abi_layout(self):
        for target, expected_machine in (("x86_64-linux-gnu", 62), ("aarch64-linux-gnu", 183)):
            with self.subTest(target=target):
                header = self.libraries[target].read_bytes()[:64]
                self.assertEqual(header[:6], b"\x7fELF\x02\x01")  # ELF64, little-endian
                self.assertEqual(struct.unpack_from("<H", header, 16)[0], 3)  # shared object
                self.assertEqual(struct.unpack_from("<H", header, 18)[0], expected_machine)
        manager = self.manager()
        manager.swap(str(self.host_library))
        with manager.lease() as handle:
            self.assertEqual(handle.api.abi_version, ABI_VERSION)
            self.assertEqual(handle.api.struct_size, ctypes.sizeof(KernelV1))
            self.assertEqual(ctypes.sizeof(KernelV1), 32)
            self.assertEqual(ctypes.sizeof(KernelContextV1), 48)

    def test_real_zig_roundtrip_and_binary_buffers(self):
        manager = self.manager()
        self.assertEqual(manager.swap(str(self.host_library)), "identity-copy")
        for data in (b"", b"Navier-Stokes\0Moana", bytes(range(256)) * 16,
                     bytearray(b"mutable"), memoryview(bytearray(range(16)))[::2]):
            with self.subTest(size=len(data)):
                self.assertEqual(manager.run(data), bytes(data))

    def test_native_capacity_error_and_host_boundary_rejection(self):
        manager = self.manager(limit=4)
        manager.swap(str(self.host_library))
        with self.assertRaisesRegex(KernelError, "status -5"):
            manager.run(b"abcd", output_capacity=3)
        for data in (b"abcde", bytearray(b"abcde"), memoryview(b"abcde")):
            with self.assertRaisesRegex(KernelError, "input exceeds"):
                manager.run(data)
        with self.assertRaisesRegex(KernelError, "capacity must"):
            manager.run(b"x", output_capacity=1.0)
        self.assertEqual(manager.run(b"a\0b\0", output_capacity=4), b"a\0b\0")

    def test_default_and_wrong_digest_are_rejected_before_loading(self):
        with self.assertRaisesRegex(KernelError, "manifest"):
            KernelManager().swap(str(self.host_library))
        other = self.root / "unregistered.so"
        shutil.copyfile(self.host_library, other)
        manager = self.manager()
        manager.swap(str(self.host_library))
        with self.assertRaisesRegex(KernelError, "manifest"):
            manager.swap(str(other))
        self.digests[str(other)] = "0" * 64
        with self.assertRaisesRegex(KernelError, "manifest"):
            manager.swap(str(other))
        self.assertEqual(manager.current_name, "identity-copy")
        self.assertEqual(manager.run(b"retained"), b"retained")

    def test_native_generation_swap_retains_an_active_lease(self):
        other = self.root / "generation-2.so"
        shutil.copyfile(self.host_library, other)
        self.digests[str(other)] = hashlib.sha256(other.read_bytes()).hexdigest()
        manager = self.manager()
        manager.swap(str(self.host_library))
        with manager.lease() as old:
            old_address = ctypes.addressof(old.api)
            manager.swap(str(other))
            self.assertEqual(manager.retired_count, 1)
            self.assertEqual(old.run(b"old lease"), b"old lease")
            self.assertEqual(manager.run(b"new lease"), b"new lease")
            with manager.lease() as current:
                self.assertNotEqual(ctypes.addressof(current.api), old_address)
        self.assertEqual(manager.retired_count, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
