"""Generation fencing and retained-handle rollback through the native ABI."""
import ctypes
import gc
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import weakref

from moana_kernel_loader import KernelBusyError, KernelError, KernelManager, RunFn
from test_moana_kernel_loader import FakeLibrary


class KernelRollbackTests(unittest.TestCase):
    def manager(self, names=("a", "b", "c")):
        libraries = {name: FakeLibrary(name) for name in names}
        loaded, verified = [], []

        def load(path):
            loaded.append(path)
            return libraries[path]

        def verify(path):
            verified.append(path)
            return path in libraries

        manager = KernelManager(library_loader=load, manifest_verifier=verify)
        return manager, libraries, loaded, verified

    def test_rollback_restores_exact_handle_without_reloading_or_reverification(self):
        manager, libraries, loaded, verified = self.manager()
        manager.swap("a")
        with manager.lease() as original:
            manager.swap("b")
            self.assertEqual(manager.rollback(expected_epoch=2), "a")
            with manager.lease() as restored:
                self.assertIs(restored, original)
                self.assertIs(restored.library, libraries["a"])
            self.assertEqual(original.run(b"same module"), b"same module")
        self.assertEqual(loaded, ["a", "b"])
        self.assertEqual(verified, ["a", "b"])
        self.assertEqual(manager.activation_epoch, 3)
        self.assertEqual(manager.retired_count, 0)

    def test_rollback_is_single_use_and_does_not_restore_the_failed_generation(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        manager.rollback(expected_epoch=2)
        self.assertFalse(manager.rollback_available)
        with self.assertRaisesRegex(KernelError, "no previous"):
            manager.rollback(expected_epoch=3)
        self.assertEqual(manager.current_name, "a")
        self.assertEqual(manager.activation_epoch, 3)

    def test_identical_names_do_not_defeat_the_epoch_fence(self):
        manager, libraries, _, _ = self.manager()
        libraries["b"] = FakeLibrary("a")
        manager.swap("a")
        old_epoch = manager.activation_epoch
        manager.swap("b")
        with self.assertRaisesRegex(KernelError, "stale"):
            manager.rollback(expected_epoch=old_epoch)
        self.assertEqual(manager.activation_epoch, 2)
        self.assertTrue(manager.rollback_available)
        with manager.lease() as handle:
            self.assertIs(handle.library, libraries["b"])

    def test_stale_close_preserves_newer_fallback(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        manager.swap("c")
        with self.assertRaisesRegex(KernelError, "stale"):
            manager.close_rollback_window(expected_epoch=2)
        self.assertTrue(manager.rollback_available)
        self.assertEqual(manager.rollback(expected_epoch=3), "b")

    def test_invalid_fences_do_not_mutate_state(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        for token in (0, -1, True, False, 2.0, "2", None):
            for operation in (manager.rollback, manager.close_rollback_window):
                with self.subTest(token=token, operation=operation.__name__):
                    with self.assertRaisesRegex(KernelError, "positive integer"):
                        operation(expected_epoch=token)
                    self.assertEqual(manager.activation_epoch, 2)
                    self.assertEqual(manager.current_name, "b")
                    self.assertTrue(manager.rollback_available)

    def test_no_fallback_before_second_successful_activation(self):
        manager, _, _, _ = self.manager()
        self.assertEqual(manager.activation_epoch, 0)
        self.assertFalse(manager.rollback_available)
        manager.swap("a")
        with self.assertRaisesRegex(KernelError, "no previous"):
            manager.rollback(expected_epoch=1)
        self.assertEqual(manager.activation_epoch, 1)

    def test_failed_candidate_keeps_active_epoch_and_fallback(self):
        manager, libraries, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        libraries["bad"] = FakeLibrary("bad", self_test_status=1)
        for path in ("bad", "unsigned"):
            with self.subTest(path=path):
                with self.assertRaises(KernelError):
                    manager.swap(path)
                self.assertEqual(manager.current_name, "b")
                self.assertEqual(manager.activation_epoch, 2)
                self.assertTrue(manager.rollback_available)
        self.assertEqual(manager.rollback(expected_epoch=2), "a")

    def test_two_generations_with_open_leases_survive_rollback_and_drain(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        with manager.lease() as first:
            manager.swap("b")
            with manager.lease() as second:
                self.assertEqual(manager.retired_count, 1)
                manager.rollback(expected_epoch=2)
                self.assertEqual(manager.retired_count, 1)
                self.assertFalse(first.retired)
                self.assertTrue(second.retired)
                self.assertEqual(first.run(b"a task"), b"a task")
                self.assertEqual(second.run(b"b task"), b"b task")
            self.assertEqual(manager.retired_count, 0)
        self.assertEqual(manager.retired_count, 0)

    def test_new_swap_after_rollback_starts_a_new_single_fallback_window(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        manager.rollback(expected_epoch=2)
        manager.swap("c")
        self.assertEqual(manager.activation_epoch, 4)
        self.assertEqual(manager.rollback(expected_epoch=4), "a")
        self.assertEqual(manager.activation_epoch, 5)

    def test_old_fallback_is_bounded_but_lease_retention_is_independent(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        with manager.lease() as first:
            reference = weakref.ref(first)
        del first
        manager.swap("b")
        gc.collect()
        self.assertIsNotNone(reference())
        manager.swap("c")
        gc.collect()
        self.assertIsNone(reference())
        with manager.lease() as last:
            self.assertEqual(last.name, "c")

    def test_closing_window_preserves_leased_prior_handle(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        with manager.lease() as first:
            manager.swap("b")
            manager.close_rollback_window(expected_epoch=2)
            self.assertFalse(manager.rollback_available)
            self.assertEqual(manager.retired_count, 1)
            self.assertEqual(first.run(b"in progress"), b"in progress")
        self.assertEqual(manager.retired_count, 0)
        self.assertEqual(manager.run(b"current"), b"current")

    def test_running_native_call_rejects_rollback_and_window_close(self):
        manager, libraries, _, _ = self.manager()
        entered, release = threading.Event(), threading.Event()
        errors = []

        def blocked(context_pointer):
            entered.set()
            if not release.wait(5):
                return -99
            context_pointer.contents.output_len.contents.value = 0
            return 0

        callback = RunFn(blocked)
        libraries["b"]._api.run = callback
        manager.swap("a")
        manager.swap("b")

        def run():
            try:
                manager.run(b"")
            except BaseException as exc:
                errors.append(exc)

        thread = threading.Thread(target=run)
        thread.start()
        try:
            self.assertTrue(entered.wait(5))
            for operation in (manager.rollback, manager.close_rollback_window):
                with self.assertRaises(KernelBusyError):
                    operation(expected_epoch=2)
            self.assertEqual(manager.activation_epoch, 2)
            self.assertTrue(manager.rollback_available)
        finally:
            release.set()
            thread.join(5)
        self.assertFalse(thread.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(manager.rollback(expected_epoch=2), "a")

    def test_two_competing_rollback_requests_only_one_can_activate(self):
        manager, _, _, _ = self.manager()
        manager.swap("a")
        manager.swap("b")
        barrier = threading.Barrier(3)
        results = []

        def attempt():
            barrier.wait(5)
            try:
                results.append(("ok", manager.rollback(expected_epoch=2)))
            except KernelError as exc:
                results.append(("rejected", str(exc)))

        threads = [threading.Thread(target=attempt) for _ in range(2)]
        for thread in threads:
            thread.start()
        barrier.wait(5)
        for thread in threads:
            thread.join(5)
            self.assertFalse(thread.is_alive())
        self.assertEqual(sum(kind == "ok" for kind, _ in results), 1)
        self.assertEqual(sum(kind == "rejected" for kind, _ in results), 1)
        self.assertEqual(manager.activation_epoch, 3)


@unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("cc"),
                     "native ABI regression requires Linux and cc")
class NativeRollbackTests(unittest.TestCase):
    def test_unlinked_previous_shared_library_is_restored_after_new_run_failure(self):
        source = r'''
#include <stdint.h>
#include <string.h>
struct Context {
    uint32_t abi, flags;
    const uint8_t *input;
    uint64_t length;
    uint8_t *output;
    uint64_t capacity, *written;
};
struct Api {
    uint32_t abi, size;
    const char *name;
    int32_t (*self_test)(void);
    int32_t (*run)(struct Context *);
};
static int32_t self_test(void) { return 0; }
static int32_t run(struct Context *c) {
    if (RUN_STATUS) return RUN_STATUS;
    if (c->abi != 1 || c->length > c->capacity) return -2;
    if (c->length) memcpy(c->output, c->input, c->length);
    *c->written = c->length;
    return 0;
}
static struct Api api = {1, sizeof(struct Api), "same-declared-name", self_test, run};
struct Api *moana_kernel_v1(void) { return &api; }
'''
        with tempfile.TemporaryDirectory(prefix="moana-rollback-") as directory:
            root = pathlib.Path(directory)
            source_path = root / "fixture.c"
            source_path.write_text(source)
            digests = {}
            for name, status in (("good", 0), ("bad", -17)):
                artifact = root / (name + ".so")
                subprocess.run(
                    [shutil.which("cc"), "-shared", "-fPIC", "-O2",
                     f"-DRUN_STATUS={status}", str(source_path), "-o", str(artifact)],
                    check=True, capture_output=True, timeout=30,
                )
                digests[str(artifact)] = hashlib.sha256(artifact.read_bytes()).hexdigest()
            loaded, verified = [], []

            def loader(path):
                loaded.append(path)
                return ctypes.CDLL(path)

            def verifier(path):
                verified.append(path)
                return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest() == digests[path]

            # Fixture-only hash allowlist, not a production signature verifier.
            manager = KernelManager(library_loader=loader, manifest_verifier=verifier)
            good, bad = str(root / "good.so"), str(root / "bad.so")
            manager.swap(good)
            self.assertEqual(manager.run(b"before\0swap"), b"before\0swap")
            manager.swap(bad)
            epoch = manager.activation_epoch
            with self.assertRaisesRegex(KernelError, "status -17"):
                manager.run(b"new candidate failed")
            pathlib.Path(good).unlink()
            manager.rollback(expected_epoch=epoch)
            self.assertEqual(manager.run(b"after\0rollback"), b"after\0rollback")
            self.assertEqual(loaded, [good, bad])
            self.assertEqual(verified, [good, bad])
            self.assertEqual(manager.activation_epoch, 3)


if __name__ == "__main__":
    unittest.main()
