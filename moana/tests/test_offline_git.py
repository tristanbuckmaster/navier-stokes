"""Temporary-repository tests: no network or live worker jobs are involved."""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch

from moana.fleet.offline_git import _terminate_owned_group, offline_git_environment, probe_local_object

_MISSING = "1" * 40


@unittest.skipUnless(os.name == "posix" and shutil.which("git"), "requires POSIX and Git")
class OfflineGitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-q")

    def git(self, *args, data=None, env=None):
        completed = subprocess.run(
            ["git", "-C", str(self.repo), *args], input=data, capture_output=True,
            timeout=3, check=True, env=offline_git_environment() if env is None else env,
        )
        return completed.stdout.decode().strip()

    def executable(self, name, body):
        path = self.root / name
        path.write_text(f"#!{sys.executable}\n" + body)
        path.chmod(0o700)
        return str(path)

    def test_available_and_missing_objects_in_temporary_repository(self):
        payload = b"navier-stokes\0bounded metadata probe\n"
        oid = self.git("hash-object", "-w", "--stdin", data=payload)
        report = probe_local_object(self.repo, oid)
        self.assertEqual(report["status"], "available")
        self.assertEqual(report["object_type"], "blob")
        self.assertEqual(report["size_bytes"], len(payload))
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(probe_local_object(self.repo, _MISSING)["status"], "missing")

    def test_environment_drops_inherited_git_routing_and_overrides_allowances(self):
        with patch.dict(os.environ, {
            "GIT_DIR": "/unrelated", "GIT_WORK_TREE": "/other",
            "GIT_OBJECT_DIRECTORY": "/objects", "GIT_CONFIG_PARAMETERS": "bad",
            "GIT_CONFIG_KEY_0": "protocol.trap.allow", "GIT_CONFIG_VALUE_0": "always",
            "GIT_ALLOW_PROTOCOL": "https:trap:file", "GIT_NO_LAZY_FETCH": "0",
        }):
            env = offline_git_environment()
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_OBJECT_DIRECTORY", "GIT_CONFIG_PARAMETERS",
                    "GIT_CONFIG_KEY_0", "GIT_CONFIG_VALUE_0"):
            self.assertNotIn(key, env)
        self.assertEqual(env["GIT_ALLOW_PROTOCOL"], "")
        self.assertEqual(env["GIT_NO_LAZY_FETCH"], "1")
        self.assertEqual(env["GIT_CONFIG_COUNT"], "0")

    def test_promisor_helper_cannot_run_even_if_repository_allows_protocol(self):
        marker = self.root / "transport-was-invoked"
        self.executable("git-remote-trap", f"from pathlib import Path\nPath({str(marker)!r}).write_text('invoked')\nraise SystemExit(1)\n")
        self.git("config", "remote.origin.url", "trap::fixture")
        self.git("config", "remote.origin.promisor", "true")
        self.git("config", "remote.origin.partialclonefilter", "blob:none")
        self.git("config", "protocol.trap.allow", "always")
        env = offline_git_environment()
        env.update(PATH=str(self.root) + os.pathsep + os.environ["PATH"],
                   GIT_ALLOW_PROTOCOL="trap", GIT_NO_LAZY_FETCH="0")
        # Positive control is a one-shot local helper that writes a marker and
        # exits; it has no networking code and cannot recurse.
        control = subprocess.run(
            ["git", "-C", str(self.repo), "cat-file", "--batch-check"],
            input=(_MISSING + "\n").encode(), stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, env=env, timeout=3, check=False,
        )
        self.assertTrue(marker.exists(), "positive-control helper was not reachable")
        marker.unlink()
        with patch.dict(os.environ, env):
            report = probe_local_object(self.repo, _MISSING)
        self.assertIn(report["status"], ("missing", "unknown"))
        self.assertFalse(marker.exists(), "offline probe invoked a Git transport")
        self.assertEqual(report["git_protocols_allowed"], [])

    def test_replacement_objects_are_not_used(self):
        first = self.git("hash-object", "-w", "--stdin", data=b"a")
        second = self.git("hash-object", "-w", "--stdin", data=b"longer replacement")
        self.git("replace", first, second)
        self.assertEqual(probe_local_object(self.repo, first)["size_bytes"], 1)

    def test_strict_oid_and_time_bounds_reject_before_spawn(self):
        with patch("moana.fleet.offline_git.subprocess.Popen") as spawn:
            for oid in ("HEAD", "a" * 39, "a" * 41, "0" * 40, "A" * 40,
                        _MISSING + "\n--batch", True, None):
                with self.subTest(oid=oid), self.assertRaises(ValueError):
                    probe_local_object(self.repo, oid)
            for timeout in (True, 0, -1, 11, float("nan"), float("inf"), "1", 10**1000):
                with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                    probe_local_object(self.repo, _MISSING, timeout_seconds=timeout)
            spawn.assert_not_called()

    def test_missing_executable_or_failed_git_is_unknown(self):
        report = probe_local_object(self.repo, _MISSING, git_executable=str(self.root / "not-git"))
        self.assertEqual(report["status"], "unknown")
        self.assertEqual(report["reason"], "git_probe_unavailable")
        bad = self.executable("failed-git", "raise SystemExit(42)\n")
        self.assertEqual(probe_local_object(self.repo, _MISSING, git_executable=bad)["status"], "unknown")

    def test_oversized_or_invalid_output_is_unknown(self):
        cases = [
            (b"x" * 100000, "git_probe_output_limit"),
            (f"{_MISSING} blob 3\nextra\n".encode(), "git_probe_invalid_output"),
            (f"{'2'*40} blob 3\n".encode(), "git_probe_invalid_output"),
            (f"{_MISSING} blob 18446744073709551616\n".encode(), "git_probe_invalid_output"),
        ]
        for data, reason in cases:
            with self.subTest(reason=reason):
                fake = self.executable("bad-output-git", f"import os\nos.write(1, {data!r})\n")
                report = probe_local_object(self.repo, _MISSING, git_executable=fake)
                self.assertEqual(report["status"], "unknown")
                self.assertEqual(report["reason"], reason)

    def test_timeout_terminates_only_the_new_process_group_including_helper(self):
        marker = self.root / "owned-child.pid"
        helper = "import signal,time; signal.signal(signal.SIGTERM, signal.SIG_IGN); time.sleep(30)"
        fake = self.executable("slow-git", (
            "import subprocess,sys,time\nfrom pathlib import Path\n"
            f"child = subprocess.Popen([sys.executable, '-c', {helper!r}])\n"
            f"Path({str(marker)!r}).write_text(str(child.pid))\n"
            "time.sleep(30)\n"
        ))
        unrelated = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"],
                                     start_new_session=True)
        child_pid = None
        started = time.monotonic()
        try:
            report = probe_local_object(self.repo, _MISSING, timeout_seconds=0.5, git_executable=fake)
            self.assertEqual(report["reason"], "git_probe_timeout")
            self.assertLess(time.monotonic() - started, 3)
            self.assertTrue(marker.exists())
            child_pid = int(marker.read_text())
            # A terminated orphan may briefly remain a zombie until init reaps it.
            stat = Path(f"/proc/{child_pid}/stat")
            deadline = time.monotonic() + 1
            while stat.exists() and time.monotonic() < deadline:
                try:
                    raw = stat.read_text()
                except (FileNotFoundError, ProcessLookupError):
                    break
                if raw[raw.rfind(")") + 2:].split()[0] == "Z":
                    break
                time.sleep(0.01)
            if stat.exists():
                try:
                    raw = stat.read_text()
                except (FileNotFoundError, ProcessLookupError):
                    pass
                else:
                    self.assertEqual(raw[raw.rfind(")") + 2:].split()[0], "Z")
            self.assertIsNone(unrelated.poll(), "probe signaled an unrelated process")
        finally:
            unrelated.terminate()
            unrelated.wait(timeout=2)
            if child_pid is not None:
                try:
                    os.kill(child_pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass

    def test_cleanup_does_not_reap_group_leader_before_last_signal(self):
        events = []
        owned = Mock(pid=12345, returncode=None)
        owned.wait.side_effect = lambda **kwargs: events.append("reap")
        with patch("moana.fleet.offline_git.os.killpg", side_effect=lambda _pid, sig: events.append(sig)), \
                patch("moana.fleet.offline_git.time.sleep", side_effect=lambda _seconds: events.append("grace")):
            self.assertTrue(_terminate_owned_group(owned))
        self.assertEqual(events, [signal.SIGTERM, "grace", signal.SIGKILL, "reap"])
        owned.poll.assert_not_called()

    def test_already_reaped_leader_is_never_signaled(self):
        owned = Mock(pid=12345, returncode=0)
        with patch("moana.fleet.offline_git.os.killpg") as kill_group:
            self.assertFalse(_terminate_owned_group(owned))
        kill_group.assert_not_called()

    def test_cli_invalid_request_is_structured_and_nonzero(self):
        completed = subprocess.run(
            [sys.executable, "-B", "-m", "moana.fleet.offline_git",
             "--repository", str(self.repo), "--object-id", "HEAD"],
            capture_output=True, timeout=3, check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(json.loads(completed.stdout)["status"], "unknown")


if __name__ == "__main__":
    unittest.main()
