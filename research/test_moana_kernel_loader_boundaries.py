"""Resource and trust boundaries exercised before native code is called."""
import array
import unittest

from moana_kernel_loader import KernelError, KernelManager
from test_moana_kernel_loader import FakeLibrary


class KernelBoundaryTests(unittest.TestCase):
    def manager(self, limit=8):
        library = FakeLibrary("identity")
        manager = KernelManager(
            library_loader=lambda _path: library,
            manifest_verifier=lambda _path: True,
            max_buffer_bytes=limit,
        )
        manager.swap("fixture")
        return manager

    def test_integer_payload_is_not_a_buffer_size(self):
        manager = self.manager()
        for value in (0, 8, True, 10**30, "data", [1, 2]):
            with self.subTest(value=value):
                with self.assertRaisesRegex(KernelError, "payload must"):
                    manager.run(value)

    def test_custom_coercion_is_not_executed(self):
        class CoercionTrap:
            def __bytes__(self):
                raise AssertionError("__bytes__ must not run")

            def __int__(self):
                raise AssertionError("__int__ must not run")

        manager = self.manager()
        with self.assertRaisesRegex(KernelError, "payload must"):
            manager.run(CoercionTrap())
        with self.assertRaisesRegex(KernelError, "capacity must"):
            manager.run(b"data", CoercionTrap())

    def test_output_capacity_is_a_strict_integer(self):
        manager = self.manager()
        for value in (True, False, 4.0, 4.9, "4", float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(KernelError, "capacity must"):
                    manager.run(b"data", value)
        with self.assertRaisesRegex(KernelError, "cannot be negative"):
            manager.run(b"", -1)
        self.assertEqual(manager.run(b"", 0), b"")

    def test_multibyte_and_multidimensional_views_use_nbytes(self):
        manager = self.manager(limit=4)
        multibyte = memoryview(array.array("I", [1, 2]))
        multidimensional = memoryview(bytearray(range(8))).cast("B", shape=(2, 4))
        for view in (multibyte, multidimensional):
            with self.subTest(format=view.format, shape=view.shape):
                self.assertLessEqual(len(view), 4)
                self.assertGreater(view.nbytes, 4)
                with self.assertRaisesRegex(KernelError, "input exceeds"):
                    manager.run(view)

    def test_valid_views_and_mutable_buffers_roundtrip(self):
        manager = self.manager()
        source = bytearray(b"abcdef")
        view = memoryview(source)[::2]
        self.assertEqual(manager.run(source), b"abcdef")
        self.assertEqual(manager.run(view), b"ace")
        self.assertEqual(manager.run(memoryview(b"")), b"")
        # The loader's temporary exported view is released on return.
        view.release()
        source.extend(b"g")
        self.assertEqual(source, b"abcdefg")

    def test_binary_output_preserves_embedded_nuls_and_exact_length(self):
        manager = self.manager()
        self.assertEqual(manager.run(b"a\0b\0", output_capacity=8), b"a\0b\0")
        self.assertEqual(manager.run(b"", output_capacity=8), b"")

    def test_released_view_and_failed_capacity_leave_no_leases(self):
        manager = self.manager()
        view = memoryview(b"data")
        view.release()
        with self.assertRaisesRegex(KernelError, "released"):
            manager.run(view)
        source = bytearray(b"data")
        with self.assertRaisesRegex(KernelError, "output capacity exceeds"):
            manager.run(source, 9)
        source.extend(b"x")
        with manager.lease() as handle:
            self.assertEqual(handle.inflight, 1)
        self.assertEqual(manager.run(b"ok"), b"ok")

    def test_truthy_manifest_results_do_not_authorize_loading(self):
        class TruthinessTrap:
            def __bool__(self):
                raise AssertionError("truthiness must not be consulted")

        for value in (1, "approved", {"approved": False}, [True], TruthinessTrap(), None):
            loaded = []
            manager = KernelManager(
                library_loader=lambda path: loaded.append(path),
                manifest_verifier=lambda _path, value=value: value,
            )
            with self.subTest(type=type(value).__name__):
                with self.assertRaisesRegex(KernelError, "manifest verification"):
                    manager.swap("unapproved")
                self.assertEqual(loaded, [])
                self.assertIsNone(manager.current_name)

    def test_verifier_exception_keeps_previous_generation(self):
        library = FakeLibrary("good")
        loaded = []

        def verifier(path):
            if path == "good":
                return True
            raise OSError("signature service unavailable")

        def loader(path):
            loaded.append(path)
            return library

        manager = KernelManager(library_loader=loader, manifest_verifier=verifier)
        manager.swap("good")
        with self.assertRaisesRegex(KernelError, "manifest verifier failed"):
            manager.swap("bad")
        self.assertEqual(loaded, ["good"])
        self.assertEqual(manager.current_name, "good")
        self.assertEqual(manager.run(b"still active"), b"still active")

    def test_falsey_callable_verifier_is_preserved(self):
        class Verifier:
            def __bool__(self):
                return False

            def __call__(self, _path):
                return True

        library = FakeLibrary("approved")
        manager = KernelManager(
            library_loader=lambda _path: library, manifest_verifier=Verifier(),
        )
        self.assertEqual(manager.swap("fixture"), "approved")

    def test_invalid_verifier_configuration_is_rejected(self):
        for verifier in (True, False, 1, "approved", {}):
            with self.subTest(verifier=verifier):
                with self.assertRaisesRegex(ValueError, "must be callable"):
                    KernelManager(manifest_verifier=verifier)


if __name__ == "__main__":
    unittest.main()
