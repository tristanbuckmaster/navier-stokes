"""Offline regressions for the read-only preflight's IMDS transport boundary."""
from __future__ import annotations

import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest import mock
import urllib.error
import urllib.request


SPEC = importlib.util.spec_from_file_location(
    "moana_x24_preflight_v2", Path(__file__).with_name(
        "moana_x24_readonly_mount_cgroup_preflight_v2.py"
    )
)
PREFLIGHT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREFLIGHT)


class Response(io.BytesIO):
    def __init__(self, body: bytes, url: str):
        super().__init__(body)
        self.url = url
        self.requested_read_sizes: list[int] = []

    def geturl(self):
        return self.url

    def read(self, size=-1):
        self.requested_read_sizes.append(size)
        return super().read(size)


class IMDSTransportTests(unittest.TestCase):
    def setUp(self):
        self.metadata_path = "meta-data/network/interfaces/macs/"
        self.metadata_url = PREFLIGHT._IMDS_ROOT + self.metadata_path

    def test_default_opener_does_not_consult_environment_proxies(self):
        with mock.patch.dict("os.environ", {"HTTP_PROXY": "http://proxy.invalid:3128"}), \
                mock.patch.object(urllib.request, "getproxies", side_effect=AssertionError("proxy discovery")):
            opener = PREFLIGHT._build_imds_opener()
        proxies = [handler for handler in opener.handlers if isinstance(handler, urllib.request.ProxyHandler)]
        self.assertTrue(all(not handler.proxies for handler in proxies))
        self.assertTrue(any(isinstance(handler, PREFLIGHT._NoIMDSRedirect) for handler in opener.handlers))

    def test_redirect_handler_refuses_all_redirect_targets(self):
        handler = PREFLIGHT._NoIMDSRedirect()
        req = urllib.request.Request(self.metadata_url)
        for code in (301, 302, 303, 307, 308):
            for target in ("http://example.invalid/", PREFLIGHT._IMDS_ROOT + "meta-data/iam/"):
                with self.subTest(code=code, target=target):
                    self.assertIsNone(handler.redirect_request(req, None, code, "redirect", {}, target))

    def test_changed_response_url_is_rejected_and_closed(self):
        response = Response(b"do not trust this", "http://example.invalid/")
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open", return_value=response):
            self.assertIsNone(PREFLIGHT.imds_get(self.metadata_path, "in-memory-token"))
        self.assertTrue(response.closed)
        self.assertEqual(response.requested_read_sizes, [])

    def test_response_size_is_bounded(self):
        response = Response(b"a" * (PREFLIGHT._IMDS_MAX_RESPONSE_BYTES + 1), self.metadata_url)
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open", return_value=response):
            self.assertIsNone(PREFLIGHT.imds_get(self.metadata_path, "in-memory-token"))
        self.assertEqual(response.requested_read_sizes, [PREFLIGHT._IMDS_MAX_RESPONSE_BYTES + 1])
        self.assertTrue(response.closed)

    def test_exact_size_valid_metadata_is_accepted(self):
        body = b"a" * PREFLIGHT._IMDS_MAX_RESPONSE_BYTES
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open", return_value=Response(body, self.metadata_url)):
            self.assertEqual(PREFLIGHT.imds_get(self.metadata_path, "in-memory-token"), body.decode())

    def test_unapproved_metadata_paths_do_not_open_network(self):
        forbidden = (
            "meta-data/iam/security-credentials/", "user-data", "/" + self.metadata_path,
            "http://example.invalid/", self.metadata_path + "../../iam/",
            self.metadata_path + "00:11:22:33:44:55/vpc-id?next=iam",
            self.metadata_path + "00:11:22:33:44:55/../iam/",
        )
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open") as opened:
            for path in forbidden:
                with self.subTest(path=path):
                    self.assertIsNone(PREFLIGHT.imds_get(path, "in-memory-token"))
            opened.assert_not_called()

    def test_low_level_reader_rejects_wrong_endpoint_or_method(self):
        requests = (
            urllib.request.Request("http://example.invalid/latest/api/token", method="PUT"),
            urllib.request.Request(PREFLIGHT._IMDS_ROOT + "api/token", method="GET"),
            urllib.request.Request(self.metadata_url, method="PUT"),
            urllib.request.Request(PREFLIGHT._IMDS_ROOT + "meta-data/iam/security-credentials/"),
        )
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open") as opened:
            for request in requests:
                self.assertIsNone(PREFLIGHT._imds_read(request))
            opened.assert_not_called()

    def test_invalid_tokens_do_not_open_network(self):
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open") as opened:
            for token in (None, "", "a\nb", "a\rb", "a b", "é", "x" * (PREFLIGHT._IMDS_MAX_RESPONSE_BYTES + 1)):
                with self.subTest(token_length=len(token) if isinstance(token, str) else None):
                    self.assertIsNone(PREFLIGHT.imds_get(self.metadata_path, token))
            opened.assert_not_called()

    def test_network_snapshot_uses_only_allowlisted_metadata_and_hides_token(self):
        token = "only-in-memory-example-token"
        mac = "00:11:22:33:44:55"
        payloads = {
            "api/token": token, self.metadata_path: mac + "/\n",
            self.metadata_path + mac + "/vpc-id": "vpc-01234567",
            self.metadata_path + mac + "/subnet-id": "subnet-01234567",
            self.metadata_path + mac + "/subnet-ipv4-cidr-block": "10.0.0.0/24",
            self.metadata_path + mac + "/local-ipv4s": "10.0.0.10",
            self.metadata_path + mac + "/interface-id": "eni-01234567",
        }
        calls = []

        def open_request(request, timeout):
            path = request.full_url.removeprefix(PREFLIGHT._IMDS_ROOT)
            self.assertTrue(request.full_url.startswith(PREFLIGHT._IMDS_ROOT))
            self.assertEqual(timeout, PREFLIGHT._IMDS_TIMEOUT_SECONDS)
            if path == "api/token":
                self.assertEqual(request.get_method(), "PUT")
                self.assertEqual(request.get_header("X-aws-ec2-metadata-token-ttl-seconds"), "60")
                self.assertIsNone(request.get_header("X-aws-ec2-metadata-token"))
            else:
                self.assertEqual(request.get_method(), "GET")
                self.assertEqual(request.get_header("X-aws-ec2-metadata-token"), token)
            calls.append(path)
            return Response(payloads[path].encode(), request.full_url)

        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open", side_effect=open_request), \
                mock.patch.object(PREFLIGHT.subprocess, "run") as launched:
            snapshot = PREFLIGHT.network_snapshot(peer_vpc_id="vpc-01234567")
        self.assertEqual(calls, list(payloads))
        self.assertTrue(snapshot["metadata_available"])
        self.assertEqual(snapshot["peer_vpc_relation"], "same_vpc")
        self.assertFalse(snapshot["route_attestation_signed"])
        self.assertNotIn(token, json.dumps(snapshot))
        launched.assert_not_called()

    def test_bad_mac_does_not_expand_metadata_allowlist(self):
        with mock.patch.object(PREFLIGHT, "_imds_token", return_value="in-memory-token"), \
                mock.patch.object(PREFLIGHT, "imds_get", return_value="../../iam/") as get:
            snapshot = PREFLIGHT.network_snapshot()
        self.assertFalse(snapshot["metadata_available"])
        self.assertEqual(get.call_count, 1)

    def test_transport_failure_is_sanitized(self):
        token = "must-not-appear-in-output"
        with mock.patch.object(PREFLIGHT._IMDS_OPENER, "open", side_effect=urllib.error.URLError(token)):
            snapshot = PREFLIGHT.network_snapshot()
        self.assertEqual(snapshot, {"metadata_available": False, "route_attestation_signed": False})
        self.assertNotIn(token, json.dumps(snapshot))

    def test_invalid_utf8_and_empty_body_are_rejected(self):
        for body in (b"\xff", b"", b" \n"):
            with self.subTest(body=body), mock.patch.object(
                PREFLIGHT._IMDS_OPENER, "open", return_value=Response(body, self.metadata_url)
            ):
                self.assertIsNone(PREFLIGHT.imds_get(self.metadata_path, "in-memory-token"))


if __name__ == "__main__":
    unittest.main()
