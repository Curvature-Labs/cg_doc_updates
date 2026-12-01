"""Unit tests for CoinGlass documentation monitor resilience, staging, markdown, and sync."""

import io
import json
import tempfile
import unittest
from email.message import Message
from http.client import IncompleteRead, RemoteDisconnected
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError, URLError

import monitor


class _FakeHTTPResponse:
    def __init__(self, body: bytes, status: int = 200):
        self._body = body
        self.status = status

    def read(self) -> bytes:
        return self._body

    def getcode(self) -> int:
        return self.status

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def _make_http_error(
    url: str,
    code: int,
    reason: str = "Error",
    headers: dict | None = None,
    body: bytes = b"",
) -> HTTPError:
    msg = Message()
    for k, v in (headers or {}).items():
        msg[k] = str(v)
    return HTTPError(url, code, reason, msg, io.BytesIO(body))


class NetworkResilienceTest(unittest.TestCase):
    def setUp(self):
        self.base_config = {
            "discord_webhook": "https://discord.example/api/webhooks/1/token",
            "base_url": "https://docs.coinglass.com",
            "check_interval_hours": 2,
            "request_timeout_seconds": 5,
            "request_retries": 2,
            "request_retry_delay_seconds": 0.5,
            "request_backoff_factor": 2,
            "max_workers": 4,
        }

    def test_fetch_url_retries_socket_http_and_unicode_errors_then_succeeds(self):
        failures = [
            TimeoutError("timed out reading body"),
            RemoteDisconnected("Remote end closed connection without response"),
            IncompleteRead(b"partial"),
            _FakeHTTPResponse(b"\xff\xfeinvalid-utf8"),
        ]
        for exc_or_resp in failures:
            with self.subTest(failure=repr(exc_or_resp)):
                with (
                    mock.patch.object(monitor, "load_config", return_value=dict(self.base_config)),
                    mock.patch.object(monitor.time, "sleep") as sleep_mock,
                    mock.patch.object(
                        monitor,
                        "urlopen",
                        side_effect=[exc_or_resp, _FakeHTTPResponse(b"# Endpoint\nOK\n")],
                    ) as open_mock,
                ):
                    text = monitor.fetch_url("https://docs.coinglass.com/reference/test.md")
                    self.assertEqual(text, "# Endpoint\nOK\n")
                    self.assertEqual(open_mock.call_count, 2)
                    sleep_mock.assert_called_once_with(0.5)

    def test_fetch_url_returns_none_after_bounded_retries_on_corrupt_bytes(self):
        with (
            mock.patch.object(monitor, "load_config", return_value=dict(self.base_config)),
            mock.patch.object(monitor.time, "sleep") as sleep_mock,
            mock.patch.object(
                monitor,
                "urlopen",
                side_effect=[
                    _FakeHTTPResponse(b"\x80\x81"),
                    OSError("connection reset by peer"),
                    URLError("temporary dns failure"),
                ],
            ) as open_mock,
        ):
            text = monitor.fetch_url("https://docs.coinglass.com/reference/corrupt.md")
            self.assertIsNone(text)
            self.assertEqual(open_mock.call_count, 3)
            self.assertEqual([c.args[0] for c in sleep_mock.call_args_list], [0.5, 1.0])

    def test_fetch_url_honors_float_retry_after_header_on_429(self):
        err_429 = _make_http_error(
            "https://docs.coinglass.com/reference/rate.md",
            429,
            "Too Many Requests",
            headers={"Retry-After": "1.25"},
        )
        with (
            mock.patch.object(monitor, "load_config", return_value=dict(self.base_config)),
            mock.patch.object(monitor.time, "sleep") as sleep_mock,
            mock.patch.object(
                monitor,
                "urlopen",
                side_effect=[err_429, _FakeHTTPResponse(b"# Rate Limited\nRecovered\n")],
            ),
        ):
            text = monitor.fetch_url("https://docs.coinglass.com/reference/rate.md")
            self.assertEqual(text, "# Rate Limited\nRecovered\n")
            sleep_mock.assert_called_once_with(1.25)

    def test_single_corrupt_or_slow_page_does_not_crash_batch_crawl(self):
        urls = ["/reference/ok-1", "/reference/timeout", "/reference/bad-utf8", "/reference/ok-2"]

        def fake_urlopen(req, timeout=30):
            target = req.full_url
            if target.endswith("/ok-1.md"):
                return _FakeHTTPResponse(b"# One\nBody 1\n")
            if target.endswith("/ok-2.md"):
                return _FakeHTTPResponse(b"# Two\nBody 2\n")
            if target.endswith("/timeout.md"):
                raise TimeoutError("socket read timeout")
            if target.endswith("/bad-utf8.md"):
                return _FakeHTTPResponse(b"\xff\xfe\xfd")
            raise AssertionError(f"Unexpected URL {target}")

        cfg = dict(self.base_config, request_retries=1, request_retry_delay_seconds=0.01)
        with (
            mock.patch.object(monitor, "load_config", return_value=cfg),
            mock.patch.object(monitor.time, "sleep"),
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
        ):
            hashes, cache, failed = monitor.fetch_all_content_hashes(urls, cfg)

        self.assertEqual(list(hashes.keys()), ["/reference/ok-1", "/reference/ok-2"])
        self.assertEqual(list(cache.keys()), ["/reference/ok-1", "/reference/ok-2"])
        self.assertCountEqual(failed, ["/reference/timeout", "/reference/bad-utf8"])

    def test_discord_helpers_retry_429_json_body_and_survive_oserror(self):
        err_429 = _make_http_error(
            self.base_config["discord_webhook"],
            429,
            "Too Many Requests",
            body=json.dumps({"message": "You are being rate limited.", "retry_after": 0.75}).encode("utf-8"),
        )
        with (
            mock.patch.object(monitor.time, "sleep") as sleep_mock,
            mock.patch.object(
                monitor,
                "urlopen",
                side_effect=[err_429, _FakeHTTPResponse(b"", status=204)],
            ) as open_mock,
        ):
            sent = monitor.send_heartbeat_notification(188, self.base_config)
            self.assertTrue(sent)
            self.assertEqual(open_mock.call_count, 2)
            sleep_mock.assert_called_once_with(0.75)

        for exc in (TimeoutError("webhook timeout"), ConnectionResetError("reset"), IncompleteRead(b"x")):
            with self.subTest(exc=repr(exc)):
                cfg = dict(self.base_config, request_retries=1)
                with (
                    mock.patch.object(monitor.time, "sleep"),
                    mock.patch.object(monitor, "urlopen", side_effect=exc),
                ):
                    self.assertFalse(monitor.send_alert_notification("t", "d", [], cfg))
                    self.assertFalse(monitor.send_heartbeat_notification(188, cfg))
                    self.assertFalse(
                        monitor.send_discord_notification(
                            {"added": ["/reference/a"], "removed": [], "content_changed": []},
                            cfg,
                        )
                    )

    def test_browser_fallback_handles_missing_binary_without_raising(self):
        with (
            mock.patch.object(monitor, "load_config", return_value=dict(self.base_config)),
            mock.patch.object(monitor.subprocess, "run", side_effect=FileNotFoundError("agent-browser")),
        ):
            self.assertEqual(monitor.fetch_nav_urls_browser(), [])

    def test_run_watch_catches_unexpected_exception_alerts_and_sleeps_full_interval(self):
        with (
            mock.patch.object(
                monitor,
                "run_check",
                side_effect=[RuntimeError("unexpected parse crash"), None],
            ) as check_mock,
            mock.patch.object(monitor, "load_config", return_value=dict(self.base_config)),
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock,
            mock.patch.object(
                monitor.time,
                "sleep",
                side_effect=[None, KeyboardInterrupt()],
            ) as sleep_mock,
        ):
            monitor.run_watch(dry_run=False)

        self.assertEqual(check_mock.call_count, 2)
        alert_mock.assert_called_once()
        self.assertEqual([c.args[0] for c in sleep_mock.call_args_list], [7200, 7200])


if __name__ == "__main__":
    unittest.main()
