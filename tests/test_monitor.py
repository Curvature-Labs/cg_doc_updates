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


class AtomicDocStagingTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.data_dir = self.root / "data"
        self.docs_dir = self.root / "docs"
        self.data_dir.mkdir(parents=True)
        self.docs_dir.mkdir(parents=True)

        self.nav_file = self.data_dir / "nav_structure.json"
        self.hashes_file = self.data_dir / "content_hashes.json"
        self.last_check_file = self.data_dir / "last_check.json"
        self.full_docs_file = self.docs_dir / "coinglass_api_v4_docs.md"
        self.llms_file = self.data_dir / "llms.txt"

        self.urls = [f"/reference/ep-{i}" for i in range(3)]
        self.nav_file.write_text(
            json.dumps({"last_updated": "2026-11-10T00:00:00+00:00", "urls": self.urls}),
            encoding="utf-8",
        )
        self.hashes_file.write_text(
            json.dumps(
                {
                    "last_updated": "2026-11-10T00:00:00+00:00",
                    "hashes": {u: {"md5": "oldhash", "last_checked": "2026-11-10T00:00:00+00:00"} for u in self.urls},
                }
            ),
            encoding="utf-8",
        )
        self.full_docs_file.write_text("# Old Docs\nBaseline\n", encoding="utf-8")

        self.config = {
            "discord_webhook": "https://discord.example/api/webhooks/1/token",
            "base_url": "https://docs.coinglass.com",
            "min_endpoint_count": 2,
            "min_endpoint_ratio": 0.5,
            "max_endpoint_growth_ratio": 2.0,
            "max_structure_change_ratio": 0.5,
            "max_content_failure_count": 0,
            "max_content_failure_ratio": 0.0,
            "attach_full_docs_on_change": True,
            "max_attachment_bytes": 10 * 1024 * 1024,
            "request_retries": 0,
            "git_autocommit": False,
        }

        self.patches = [
            mock.patch.object(monitor, "BASE_DIR", self.root),
            mock.patch.object(monitor, "DATA_DIR", self.data_dir),
            mock.patch.object(monitor, "DOCS_DIR", self.docs_dir),
            mock.patch.object(monitor, "NAV_STRUCTURE_FILE", self.nav_file),
            mock.patch.object(monitor, "CONTENT_HASHES_FILE", self.hashes_file),
            mock.patch.object(monitor, "LAST_CHECK_FILE", self.last_check_file),
            mock.patch.object(monitor, "FULL_DOCS_FILE", self.full_docs_file),
            mock.patch.object(monitor, "LLMS_SNAPSHOT_FILE", self.llms_file),
        ]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def _fake_hashes_and_cache(self, changed_href: str = "/reference/ep-0"):
        hashes = {}
        cache = {}
        for u in self.urls:
            md5 = "newhash" if u == changed_href else "oldhash"
            content = f"# Title {u}\nUpdated body\n" if u == changed_href else f"# Title {u}\nSame\n"
            hashes[u] = {"md5": md5, "last_checked": "2026-12-02T00:00:00+00:00"}
            cache[u] = {"md5": md5, "content": content}
        return hashes, cache, []

    def test_failed_discord_webhook_leaves_zero_dirty_or_untracked_docs(self):
        seen_attachments: list[tuple[str, bool, Path]] = []

        def fake_notify(changes, config, attachment_path=None):
            self.assertIsNotNone(attachment_path)
            seen_attachments.append(
                (attachment_path.name, attachment_path.exists(), attachment_path.parent)
            )
            # While notification is in flight, docs/ must still be completely untouched!
            self.assertEqual(self.full_docs_file.read_text(encoding="utf-8"), "# Old Docs\nBaseline\n")
            self.assertEqual(list(self.docs_dir.glob("*_coinglass_api_v4_docs.md")), [])
            return False

        with (
            mock.patch.object(monitor, "load_config", return_value=dict(self.config)),
            mock.patch.object(monitor, "fetch_nav_urls", return_value=list(self.urls)),
            mock.patch.object(
                monitor, "fetch_all_content_hashes", return_value=self._fake_hashes_and_cache()
            ),
            mock.patch.object(monitor, "send_discord_notification", side_effect=fake_notify),
        ):
            monitor.run_check()

        self.assertEqual(len(seen_attachments), 1)
        staged_name, existed_during_call, staged_parent = seen_attachments[0]
        self.assertTrue(staged_name.endswith("_coinglass_api_v4_docs.md"))
        self.assertTrue(existed_during_call)
        self.assertNotEqual(staged_parent, self.docs_dir)
        self.assertFalse((staged_parent / staged_name).exists())

        self.assertEqual(self.full_docs_file.read_text(encoding="utf-8"), "# Old Docs\nBaseline\n")
        self.assertEqual(sorted(p.name for p in self.docs_dir.iterdir()), ["coinglass_api_v4_docs.md"])
        self.assertFalse(self.last_check_file.exists())

    def test_successful_discord_webhook_atomically_writes_docs_and_baseline(self):
        with (
            mock.patch.object(monitor, "load_config", return_value=dict(self.config)),
            mock.patch.object(monitor, "fetch_nav_urls", return_value=list(self.urls)),
            mock.patch.object(
                monitor, "fetch_all_content_hashes", return_value=self._fake_hashes_and_cache()
            ),
            mock.patch.object(monitor, "send_discord_notification", return_value=True),
        ):
            monitor.run_check()

        self.assertIn("Updated body", self.full_docs_file.read_text(encoding="utf-8"))
        dated_files = list(self.docs_dir.glob("*_coinglass_api_v4_docs.md"))
        self.assertEqual(len(dated_files), 1)
        self.assertEqual(
            dated_files[0].read_text(encoding="utf-8"),
            self.full_docs_file.read_text(encoding="utf-8"),
        )
        saved_hashes = json.loads(self.hashes_file.read_text(encoding="utf-8"))
        self.assertEqual(saved_hashes["hashes"]["/reference/ep-0"]["md5"], "newhash")

    def test_commit_baseline_and_docs_rolls_back_on_partial_disk_error(self):
        dated_path = self.docs_dir / "2026-12-02_000000_UTC_coinglass_api_v4_docs.md"
        real_save_json = monitor.save_json

        def fail_on_hashes(filepath: Path, data: dict):
            if filepath == self.hashes_file:
                raise OSError("disk full")
            return real_save_json(filepath, data)

        with mock.patch.object(monitor, "save_json", side_effect=fail_on_hashes):
            with self.assertRaises(OSError):
                monitor._commit_baseline_and_docs(
                    "# New Docs\n",
                    dated_path,
                    {"last_updated": "new", "urls": self.urls},
                    {"last_updated": "new", "hashes": {}},
                )

        self.assertEqual(self.full_docs_file.read_text(encoding="utf-8"), "# Old Docs\nBaseline\n")
        self.assertFalse(dated_path.exists())
        self.assertEqual(
            json.loads(self.nav_file.read_text(encoding="utf-8"))["last_updated"],
            "2026-11-10T00:00:00+00:00",
        )


class FencedCodeHeadingAdjustmentTest(unittest.TestCase):
    def test_preserves_python_shell_and_yaml_comments_in_backtick_and_tilde_fences(self):
        doc = "\n".join(
            [
                "# Aggregated Open Interest OHLC History",
                "",
                "## Example",
                "",
                "```python Python",
                "import requests",
                "",
                "# Bitcoin market-wide open interest for the last 7 days",
                "## Nested comment marker",
                "resp = requests.get('https://open-api-v4.coinglass.com')",
                "```",
                "",
                "~~~yaml",
                "# YAML configuration comment",
                "interval: 4h",
                "~~~",
                "",
                "## Response Fields",
            ]
        )

        adjusted = monitor.adjust_heading_level(doc, base_level=4)
        expected = "\n".join(
            [
                "#### Aggregated Open Interest OHLC History",
                "",
                "###### Example",
                "",
                "```python Python",
                "import requests",
                "",
                "# Bitcoin market-wide open interest for the last 7 days",
                "## Nested comment marker",
                "resp = requests.get('https://open-api-v4.coinglass.com')",
                "```",
                "",
                "~~~yaml",
                "# YAML configuration comment",
                "interval: 4h",
                "~~~",
                "",
                "###### Response Fields",
            ]
        )
        self.assertEqual(adjusted, expected)

    def test_handles_indented_fences_nested_longer_fences_and_inline_backtick_spans(self):
        doc = "\n".join(
            [
                "   ```shell Read from the command line",
                "# Leading code comment before real H1",
                "curl https://docs.coinglass.com/llms.txt",
                "  ```",
                "",
                "```inline `# not a fence` span```",
                "",
                "# Real Page Title",
                "",
                "````markdown",
                "```python",
                "# Comment inside nested 3-backtick fence",
                "```",
                "# Sample markdown heading inside 4-backtick showcase",
                "```not-a-closing-fence-with-info",
                "`````",
                "",
                "    ```python",
                "# Heading after 4-space indented literal line (not a fence opener)",
            ]
        )

        self.assertEqual(monitor.extract_title(doc), "Real Page Title")
        adjusted = monitor.adjust_heading_level(doc, base_level=4)
        lines = adjusted.split("\n")

        self.assertIn("# Leading code comment before real H1", lines)
        # First real H1 outside fences becomes level 4 (####), not level 5!
        self.assertIn("#### Real Page Title", lines)
        self.assertIn("# Comment inside nested 3-backtick fence", lines)
        self.assertIn("# Sample markdown heading inside 4-backtick showcase", lines)
        # After ````` closes the 4-backtick block and 4-space indented ``` is ignored as non-fence:
        self.assertEqual(
            lines[-1],
            "##### Heading after 4-space indented literal line (not a fence opener)",
        )


if __name__ == "__main__":
    unittest.main()
