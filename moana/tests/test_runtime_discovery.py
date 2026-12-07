"""Runtime presence, enrollment and authentication are different facts."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from moana.fleet.runtime_discovery import MAX_WRAPPER_BYTES, discover_runtime


class RuntimeDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / "account"
        self.bin = self.home / ".local/bin"
        self.bin.mkdir(parents=True)
        self.pin = "a" * 64
        self.release = self.home / ".local/lib/kukulu-fleet/releases" / self.pin
        self.release.mkdir(parents=True)
        self.entry = self.release / "fleet_client.py"
        self.entry.write_text("raise RuntimeError('must never run')\n")
        self.config = self.home / ".config/kukulu-fleet/worker.json"
        self.config.parent.mkdir(parents=True)
        self.wrapper = self.bin / "kukulu-moana-fleet"
        self.wrapper.write_text(
            f'#!/bin/sh\nexec /usr/bin/python3 -E -S -B "{self.entry}" '
            f'--config "{self.config}" "$@"\n'
        )
        self.wrapper.chmod(0o755)

    def report(self, **kwargs):
        return discover_runtime(home=self.home, bin_roots=[self.bin], **kwargs)

    def candidate(self, report=None, name="kukulu-moana-fleet"):
        report = self.report() if report is None else report
        return next(row for row in report["candidates"] if row["wrapper_name"] == name)

    def test_missing_historical_path_does_not_hide_installed_current_client(self):
        report = self.report(documented_paths=[self.home / "old/run.py"])
        self.assertTrue(report["client_installed"])
        self.assertEqual(report["historical_path_observations"][0]["status"], "missing")
        self.assertEqual(report["health"]["status"], "blocked")
        self.assertEqual(report["health"]["blocking_reasons"], ["installed_clients_missing_config"])
        self.assertEqual(self.candidate(report)["declared_release_pin"], self.pin)
        self.assertFalse(self.candidate(report)["release_pin_verified"])
        self.assertIsNone(report["authenticated_roster"])

    def test_present_config_is_never_read_or_treated_as_enrollment(self):
        secret = "not-json secret-identity-material-987654"
        self.config.write_text(secret)
        original = os.open

        def guarded_open(path, *args, **kwargs):
            if str(path).endswith("worker.json"):
                raise AssertionError("configuration content must not be opened")
            return original(path, *args, **kwargs)

        with patch("moana.fleet.runtime_discovery.os.open", side_effect=guarded_open):
            report = self.report()
        self.assertTrue(report["configured_client_file_present"])
        self.assertEqual(report["health"]["status"], "not_checked")
        self.assertFalse(report["authenticated_enrollment_verified"])
        self.assertFalse(report["dispatch_authorized"])
        self.assertNotIn(secret, json.dumps(report))

    def test_allowed_leaf_symlink_resolves_but_dangling_link_is_not_installed(self):
        target = self.bin / "moana-fleet"
        self.wrapper.rename(target)
        self.wrapper.symlink_to(target.name)
        self.assertTrue(self.candidate()["client_installed"])
        target.unlink()
        self.assertEqual(self.candidate()["status"], "dangling_symlink")
        self.assertFalse(self.report()["client_installed"])

    def test_symlink_cannot_redirect_wrapper_read_to_configuration(self):
        self.config.write_text("secret configuration")
        self.wrapper.unlink()
        self.wrapper.symlink_to(self.config)
        row = self.candidate()
        self.assertEqual(row["status"], "outside_explicit_roots")
        self.assertNotIn("secret configuration", json.dumps(row))

    def test_symlink_loops_and_long_chains_are_bounded(self):
        self.wrapper.unlink()
        self.wrapper.symlink_to("kukulu-moana-fleet")
        self.assertEqual(self.candidate()["status"], "symlink_loop")
        self.wrapper.unlink()
        for index in range(9):
            (self.bin / f"link{index}").symlink_to(f"link{index + 1}")
        self.wrapper.symlink_to("link0")
        self.assertEqual(self.candidate()["status"], "symlink_limit")

    def test_parent_directory_symlink_requires_explicit_real_root(self):
        alias = self.home / "bin-alias"
        alias.symlink_to(self.bin, target_is_directory=True)
        report = discover_runtime(home=self.home, bin_roots=[alias])
        self.assertFalse(report["client_installed"])
        self.assertTrue(self.report()["client_installed"])

    @unittest.skipUnless(hasattr(os, "O_PATH"), "Linux path descriptors required")
    def test_execute_only_parent_allows_known_file_inspection_without_listing(self):
        self.config.write_text("must remain unread")
        self.home.chmod(0o111)
        try:
            # Confirm this fixture really denies directory-read permission;
            # privileged test runners can otherwise mask the deployment bug.
            try:
                os.listdir(self.home)
            except PermissionError:
                pass
            else:
                self.skipTest("runner can read an execute-only directory")
            report = self.report()
            self.assertTrue(report["client_installed"])
            self.assertTrue(report["configured_client_file_present"])
            self.assertEqual(report["health"]["status"], "not_checked")
            self.assertFalse(report["authenticated_enrollment_verified"])
            self.assertFalse(report["dispatch_authorized"])
        finally:
            self.home.chmod(0o755)

    @unittest.skipUnless(hasattr(os, "O_PATH"), "Linux path descriptors required")
    def test_path_descriptors_do_not_bypass_missing_search_permission(self):
        self.home.chmod(0o400)
        try:
            try:
                os.stat(self.home / ".local")
            except PermissionError:
                pass
            else:
                self.skipTest("runner can search a non-executable directory")
            report = self.report()
            self.assertFalse(report["client_installed"])
            self.assertEqual(self.candidate(report)["status"],
                             "unreadable_or_unsupported_parent")
            self.assertFalse(report["dispatch_authorized"])
        finally:
            self.home.chmod(0o755)

    def test_release_symlink_cannot_silently_change_declared_pin(self):
        other = self.release.parent / ("b" * 64)
        other.mkdir()
        target = other / "fleet_client.py"
        target.write_text("# different release\n")
        self.entry.unlink()
        self.entry.symlink_to(target)
        row = self.candidate()
        self.assertTrue(row["entrypoint_pin_path_redirected"])
        self.assertFalse(row["client_installed"])
        self.assertFalse(row["release_pin_verified"])

    def test_fifo_and_oversized_wrapper_cannot_block_or_truncate_to_valid_prefix(self):
        self.wrapper.unlink()
        os.mkfifo(self.wrapper)
        self.assertEqual(self.candidate()["status"], "not_regular_file")
        self.wrapper.unlink()
        self.wrapper.write_bytes(b"x" * (MAX_WRAPPER_BYTES + 1))
        self.assertEqual(self.candidate()["status"], "wrapper_too_large")

    def test_additional_shell_commands_are_not_parsed_as_trusted_wrapper(self):
        marker = self.home / "must-not-be-created"
        with self.wrapper.open("a") as stream:
            stream.write(f"touch {marker}\n")
        row = self.candidate()
        self.assertEqual(row["wrapper_syntax"], "unrecognized_or_unavailable")
        self.assertFalse(row["client_installed"])
        self.assertFalse(marker.exists())

    def test_forwarding_requires_original_double_quoted_at_token(self):
        original = self.wrapper.read_text()
        self.assertTrue(self.report()["client_installed"])
        for ending in ("'$@'", "$@", r"\$@"):
            with self.subTest(ending=ending):
                self.wrapper.write_text(original.replace('"$@"', ending))
                self.assertFalse(self.report()["client_installed"])

    def test_nonexecutable_or_missing_release_is_incomplete_installation(self):
        self.wrapper.chmod(0o644)
        self.assertFalse(self.report()["client_installed"])
        self.wrapper.chmod(0o755)
        self.entry.unlink()
        self.assertFalse(self.report()["client_installed"])
        self.assertEqual(self.candidate()["entrypoint"]["status"], "missing")

    def test_short_regular_reads_do_not_hide_trailing_shell_commands(self):
        with self.wrapper.open("a") as stream:
            stream.write("echo forbidden-extra-command\n")
        original = os.read
        with patch("moana.fleet.runtime_discovery.os.read",
                   side_effect=lambda fd, count: original(fd, min(count, 7))):
            self.assertFalse(self.report()["client_installed"])

    def test_launcher_only_does_not_invent_client_or_authenticated_roster(self):
        self.wrapper.unlink()
        entry = self.release / "fleet.py"
        entry.write_text("# launcher\n")
        launcher = self.bin / "kukulu-fleet"
        launcher.write_text(f'#!/bin/sh\nexec /usr/bin/python3 -I -B {entry} '
                            f'--moana-client {self.wrapper} "$@"\n')
        launcher.chmod(0o755)
        report = self.report()
        self.assertEqual(self.candidate(report, "kukulu-fleet")["kind"], "launcher")
        self.assertFalse(report["client_installed"])
        self.assertIsNone(report["authenticated_roster"])
        self.assertFalse(report["authenticated_enrollment_verified"])

    def test_search_limits_and_explicit_absolute_roots(self):
        for roots in ([], ["relative"], [self.bin] * 9):
            with self.subTest(roots=roots), self.assertRaises(ValueError):
                discover_runtime(home=self.home, bin_roots=roots)
        with self.assertRaises(ValueError):
            self.report(documented_paths=[self.entry] * 17)


if __name__ == "__main__":
    unittest.main()
