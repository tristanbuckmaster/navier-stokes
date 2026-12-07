"""Offline hub integration tests using only private temporary repositories."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from moana.fleet.hub_repository_observation import observe_hub_commit
from moana.fleet.offline_git import offline_git_environment, probe_local_object

_MODULE = "moana.fleet.hub_repository_observation"
_PIN = "1" * 40


class HubObservationBoundaryTests(unittest.TestCase):
    def probe(self, **changes):
        report = {
            "schema_version": 1, "object_id": _PIN, "status": "available",
            "object_type": "commit", "size_bytes": 100,
            "reason": "object_available_locally", "git_protocols_allowed": [],
            "dispatch_permitted": False,
        }
        report.update(changes)
        return report

    def test_invalid_pins_never_launch_a_probe(self):
        with patch(_MODULE + ".probe_local_object") as probe:
            for value in (None, True, "HEAD", "0" * 40, "A" * 40, "a" * 39,
                          "a" * 64, _PIN + "\n"):
                with self.subTest(pin=value), self.assertRaises(ValueError):
                    observe_hub_commit("unused", value)
            probe.assert_not_called()

    def test_one_bounded_probe_and_no_authority_or_retry(self):
        cases = [self.probe(), self.probe(object_type="blob"),
                 self.probe(status="missing", object_type=None, size_bytes=None,
                            reason="object_not_available_locally"),
                 self.probe(status="unknown", object_type=None, size_bytes=None,
                            reason="git_probe_timeout")]
        for response in cases:
            with self.subTest(status=response["status"], kind=response["object_type"]), \
                    patch(_MODULE + ".probe_local_object", return_value=response) as probe:
                result = observe_hub_commit("pinned-repository", _PIN, timeout_seconds=0.25)
                probe.assert_called_once_with("pinned-repository", _PIN, timeout_seconds=0.25)
                self.assertIs(result["local_commit_available"], response["object_type"] == "commit")
                self.assertIs(result["dispatch_authorized"], False)
                self.assertEqual(result["publication_verification"], "not_assessed")
                self.assertEqual(result["scientific_verification"], "not_assessed")

    def test_malformed_probe_results_cannot_claim_commit_availability(self):
        mutations = [
            {"schema_version": True}, {"object_id": "2" * 40},
            {"status": []}, {"git_protocols_allowed": ["file"]},
            {"dispatch_permitted": 0}, {"size_bytes": True},
            {"size_bytes": -1}, {"size_bytes": 1 << 64}, {"object_type": []},
            {"reason": "raw error\n"}, {"status": "missing"}, {"extra": True},
        ]
        for changes in mutations:
            with self.subTest(changes=changes), \
                    patch(_MODULE + ".probe_local_object", return_value=self.probe(**changes)):
                result = observe_hub_commit("unused", _PIN)
                self.assertFalse(result["local_commit_available"])
                self.assertEqual(result["object_status"], "unknown")
        for malformed in (None, [], {}, {"schema_version": 1}):
            with self.subTest(result=malformed), \
                    patch(_MODULE + ".probe_local_object", return_value=malformed):
                self.assertFalse(observe_hub_commit("unused", _PIN)["local_commit_available"])

    def test_unavailable_repository_or_invalid_probe_request_stays_unknown(self):
        for failure in (FileNotFoundError(), ValueError("invalid timeout")):
            with patch(_MODULE + ".probe_local_object", side_effect=failure) as probe:
                result = observe_hub_commit("unused", _PIN)
                self.assertEqual(result["reason"], "offline_probe_request_failed")
                self.assertFalse(result["local_commit_available"])
                probe.assert_called_once()


@unittest.skipUnless(os.name == "posix" and shutil.which("git"), "requires POSIX and Git")
class HubObservationRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")

    def git(self, *args, data=None):
        return subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=Moana fixture",
             "-c", "user.email=fixture@example.invalid", *args],
            input=data, capture_output=True, timeout=3, check=True,
            env=offline_git_environment(),
        ).stdout.decode().strip()

    def test_real_commit_presence_does_not_require_checkout_or_fetch(self):
        tree = self.git("mktree", data=b"")
        commit = self.git("commit-tree", tree, data=b"local fixture\n")
        with patch(_MODULE + ".probe_local_object", wraps=probe_local_object) as probe:
            result = observe_hub_commit(self.repo, commit)
            probe.assert_called_once()
        self.assertTrue(result["local_commit_available"])
        self.assertEqual(result["object_type"], "commit")
        self.assertEqual(result["pinned_commit_sha"], commit)
        # commit-tree did not update HEAD: local presence makes no checkout claim.
        self.assertEqual(list((self.repo / ".git" / "refs" / "heads").iterdir()), [])

    def test_real_blob_tree_and_tag_do_not_satisfy_a_commit_pin(self):
        blob = self.git("hash-object", "-w", "--stdin", data=b"fixture")
        tree = self.git("mktree", data=b"")
        commit = self.git("commit-tree", tree, data=b"local fixture\n")
        tag_data = (f"object {commit}\ntype commit\ntag fixture\n"
                    "tagger Moana <fixture@example.invalid> 1 +0000\n\nfixture\n").encode()
        tag = self.git("mktag", data=tag_data)
        for oid, kind in ((blob, "blob"), (tree, "tree"), (tag, "tag")):
            with self.subTest(kind=kind):
                result = observe_hub_commit(self.repo, oid)
                self.assertEqual(result["object_type"], kind)
                self.assertFalse(result["local_commit_available"])
                self.assertEqual(result["reason"], "pinned_object_is_not_commit")
        missing = observe_hub_commit(self.repo, _PIN)
        self.assertEqual(missing["object_status"], "missing")
        self.assertFalse(missing["local_commit_available"])


if __name__ == "__main__":
    unittest.main()
