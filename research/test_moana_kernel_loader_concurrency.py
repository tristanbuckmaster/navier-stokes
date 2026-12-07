"""Concurrent ABI callers share one slot, including retained generations."""
import contextlib
import threading
import unittest
from unittest.mock import patch

import moana_kernel_loader as loader
from moana_kernel_loader import KernelBusyError, KernelError, KernelManager, RunFn, SelfTestFn
from test_moana_kernel_loader import FakeLibrary


class BlockingLibrary(FakeLibrary):
    def __init__(self, name, *, block_self_test=False):
        super().__init__(name)
        self.entered = threading.Event()
        self.release = threading.Event()
        self.calls = 0
        self._original_run = self._run_callback

        def run(pointer):
            self.calls += 1
            self.entered.set()
            if not self.release.wait(5):
                return -90
            return self._original_run(pointer)

        def self_test():
            self.entered.set()
            return 0 if self.release.wait(5) else -91

        if block_self_test:
            self._self_test_callback = SelfTestFn(self_test)
            self._api.self_test = self._self_test_callback
        else:
            self._run_callback = RunFn(run)
            self._api.run = self._run_callback


class KernelConcurrencyTests(unittest.TestCase):
    def manager(self, libraries):
        self.loaded = []
        self.verified = []

        def load(path):
            self.loaded.append(path)
            return libraries[path]

        def verify(path):
            self.verified.append(path)
            return path in libraries

        return KernelManager(library_loader=load, manifest_verifier=verify)

    @contextlib.contextmanager
    def background(self, operation, release):
        outcomes = []

        def invoke():
            try:
                outcomes.append((True, operation()))
            except BaseException as exc:
                outcomes.append((False, exc))

        thread = threading.Thread(target=invoke, daemon=True)
        thread.start()
        try:
            yield outcomes
        finally:
            release.set()
            thread.join(5)
            self.assertFalse(thread.is_alive(), "native-operation worker did not drain")

    def test_concurrent_run_rejected_before_copying_and_native_entry(self):
        library = BlockingLibrary("one")
        manager = self.manager({"one": library})
        manager.swap("one")
        with self.background(lambda: manager.run(b"first"), library.release) as outcomes:
            self.assertTrue(library.entered.wait(2))
            with patch.object(loader.ctypes, "memmove") as copy:
                with self.assertRaises(KernelBusyError):
                    manager.run(b"second")
                copy.assert_not_called()
            self.assertEqual(library.calls, 1)
        self.assertEqual(outcomes, [(True, b"first")])
        self.assertEqual(manager.run(b"next"), b"next")
        with manager.lease() as handle:
            self.assertEqual(handle.inflight, 1)

    def test_old_leased_handle_and_new_generation_share_slot(self):
        old_library = BlockingLibrary("old")
        manager = self.manager({"old": old_library, "new": FakeLibrary("new")})
        manager.swap("old")
        with manager.lease() as old:
            manager.swap("new")
            self.assertEqual(manager.retired_count, 1)
            with self.background(lambda: old.run(b"old"), old_library.release) as outcomes:
                self.assertTrue(old_library.entered.wait(2))
                with self.assertRaises(KernelBusyError):
                    manager.run(b"new")
                self.assertEqual(manager.current_name, "new")
            self.assertEqual(outcomes, [(True, b"old")])
            self.assertEqual(manager.run(b"new"), b"new")
        self.assertEqual(manager.retired_count, 0)

    def test_running_call_rejects_swap_before_verifier_or_library_load(self):
        library = BlockingLibrary("old")
        manager = self.manager({"old": library, "new": FakeLibrary("new")})
        manager.swap("old")
        with self.background(lambda: manager.run(b"work"), library.release) as outcomes:
            self.assertTrue(library.entered.wait(2))
            with self.assertRaises(KernelBusyError):
                manager.swap("new")
            self.assertEqual(self.verified, ["old"])
            self.assertEqual(self.loaded, ["old"])
            self.assertEqual(manager.current_name, "old")
        self.assertEqual(outcomes, [(True, b"work")])
        self.assertEqual(manager.swap("new"), "new")

    def test_candidate_self_test_blocks_calls_and_other_swaps_until_publication(self):
        candidate = BlockingLibrary("new", block_self_test=True)
        manager = self.manager({
            "old": FakeLibrary("old"), "new": candidate, "third": FakeLibrary("third"),
        })
        manager.swap("old")
        with self.background(lambda: manager.swap("new"), candidate.release) as outcomes:
            self.assertTrue(candidate.entered.wait(2))
            with self.assertRaises(KernelBusyError):
                manager.run(b"old")
            with self.assertRaises(KernelBusyError):
                manager.swap("third")
            self.assertEqual(manager.current_name, "old")
            self.assertEqual(self.loaded, ["old", "new"])
        self.assertEqual(outcomes, [(True, "new")])
        self.assertEqual(manager.run(b"new"), b"new")

    def test_native_failure_validation_failure_and_host_exception_release_slot(self):
        manager = self.manager({
            "bad-run": FakeLibrary("bad-run", run_status=-8), "good": FakeLibrary("good"),
            "bad-self-test": FakeLibrary("bad-self-test", self_test_status=1),
        })
        manager.swap("bad-run")
        with self.assertRaisesRegex(KernelError, "status -8"):
            manager.run(b"input")
        manager.swap("good")
        with self.assertRaisesRegex(KernelError, "payload must"):
            manager.run(100)
        with patch.object(loader.ctypes, "memmove", side_effect=MemoryError("copy failed")):
            with self.assertRaises(MemoryError):
                manager.run(b"input")
        with self.assertRaisesRegex(KernelError, "self-test"):
            manager.swap("bad-self-test")
        self.assertEqual(manager.current_name, "good")
        self.assertEqual(manager.run(b"after-errors"), b"after-errors")
        with manager.lease() as handle:
            self.assertEqual(handle.inflight, 1)

    def test_reentrant_callback_rejects_instead_of_deadlocking(self):
        library = FakeLibrary("reentrant")
        manager = self.manager({"fixture": library})
        original = library._run_callback
        rejected = []

        def run(pointer):
            try:
                manager.run(b"nested")
            except KernelBusyError:
                rejected.append("run")
            try:
                manager.swap("fixture")
            except KernelBusyError:
                rejected.append("swap")
            return original(pointer)

        library._run_callback = RunFn(run)
        library._api.run = library._run_callback
        manager.swap("fixture")
        release = threading.Event()
        with self.background(lambda: manager.run(b"outer"), release) as outcomes:
            pass
        self.assertEqual(outcomes, [(True, b"outer")])
        self.assertEqual(rejected, ["run", "swap"])

    def test_simultaneous_callers_admit_exactly_one_and_reclaim_all_leases(self):
        library = BlockingLibrary("race")
        manager = self.manager({"race": library})
        manager.swap("race")
        ready = threading.Barrier(9)
        rejections_done = threading.Event()
        outcome_lock = threading.Lock()
        outcomes = []

        def contender():
            ready.wait(3)
            try:
                result = (True, manager.run(b"one"))
            except KernelBusyError as exc:
                result = (False, exc)
            with outcome_lock:
                outcomes.append(result)
                if sum(not success for success, _ in outcomes) == 7:
                    rejections_done.set()

        threads = [threading.Thread(target=contender, daemon=True) for _ in range(8)]
        try:
            for thread in threads:
                thread.start()
            ready.wait(3)
            self.assertTrue(library.entered.wait(2))
            self.assertTrue(rejections_done.wait(2))
            self.assertEqual(library.calls, 1)
        finally:
            library.release.set()
            for thread in threads:
                thread.join(5)
        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(sum(success for success, _ in outcomes), 1)
        self.assertEqual(len(outcomes), 8)
        self.assertEqual(manager.run(b"recovered"), b"recovered")
        with manager.lease() as handle:
            self.assertEqual(handle.inflight, 1)


if __name__ == "__main__":
    unittest.main()
