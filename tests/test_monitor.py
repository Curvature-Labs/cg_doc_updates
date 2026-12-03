"""Unit tests for CoinGlass documentation monitor resilience, staging, markdown, and sync."""

import hashlib
import io
import json
import logging
import subprocess
import tempfile
import unittest
from email.message import Message
from http.client import IncompleteRead, RemoteDisconnected
from logging.handlers import RotatingFileHandler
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


class HashNormalizationNotifyConfigAndLoggingTest(unittest.TestCase):
    def test_fetch_content_md5_normalizes_crlf_and_trailing_spaces(self):
        cfg = {"discord_webhook": "https://discord.example/hook", "base_url": "https://docs.coinglass.com"}
        variants = [
            b"# Quickstart\nLine one\nLine two\n",
            b"# Quickstart   \r\nLine one\t \r\nLine two  \r\n",
            b"# Quickstart\rLine one   \rLine two\r",
        ]
        digests = []
        for payload in variants:
            with mock.patch.object(monitor, "urlopen", return_value=_FakeHTTPResponse(payload)):
                res = monitor.fetch_content_md5("/reference/quickstart", config=cfg)
                self.assertIsNotNone(res)
                digests.append(res[0])
        self.assertEqual(len(set(digests)), 1)

    def test_compare_content_hashes_is_backward_compatible_with_legacy_raw_md5_baseline(self):
        raw_crlf = "# Endpoint A  \r\n```python\n# comment\n```\r\nBody text   \r\n"
        clean_lf = "# Endpoint A\n```python\n# comment\n```\nBody text\n"
        legacy_raw_md5 = hashlib.md5(raw_crlf.encode("utf-8")).hexdigest()
        norm_md5 = monitor.compute_content_md5(raw_crlf)
        self.assertNotEqual(legacy_raw_md5, norm_md5)

        old_hashes = {
            "/reference/unchanged-crlf": {"md5": legacy_raw_md5},
            "/reference/stripped-upstream": {"md5": legacy_raw_md5},
            "/reference/real-edit": {"md5": legacy_raw_md5},
        }
        # Previous full docs generated by legacy adjust_heading_level before fence fix
        legacy_rendered = monitor._legacy_adjust_heading_level(
            monitor.strip_trailing_whitespace(raw_crlf), base_level=4
        )
        previous_full_docs = f"# CoinGlass API V4 Complete Documentation\n\n---\n\n{legacy_rendered}\n\n---\n\n"

        edited_text = "# Endpoint A\n```python\n# comment\n```\nBody text WITH REAL CHANGE\n"
        new_hashes = {
            "/reference/unchanged-crlf": {
                "md5": norm_md5,
                "raw_md5": legacy_raw_md5,
                "normalized": True,
            },
            "/reference/stripped-upstream": {
                "md5": monitor.compute_content_md5(clean_lf),
                "raw_md5": hashlib.md5(clean_lf.encode("utf-8")).hexdigest(),
                "normalized": True,
            },
            "/reference/real-edit": {
                "md5": monitor.compute_content_md5(edited_text),
                "raw_md5": hashlib.md5(edited_text.encode("utf-8")).hexdigest(),
                "normalized": True,
            },
        }
        content_cache = {
            "/reference/unchanged-crlf": {"content": raw_crlf},
            "/reference/stripped-upstream": {"content": clean_lf},
            "/reference/real-edit": {"content": edited_text},
        }

        changed = monitor.compare_content_hashes(
            old_hashes,
            new_hashes,
            content_cache=content_cache,
            previous_full_docs=previous_full_docs,
        )
        self.assertEqual(changed, ["/reference/real-edit"])

    def test_filter_changes_for_notification_honors_notify_on(self):
        changes = {
            "added": ["/reference/new"],
            "removed": ["/reference/old"],
            "content_changed": ["/reference/mod"],
        }
        only_added = monitor.filter_changes_for_notification(
            changes, {"notify_on": ["new_endpoint"]}
        )
        self.assertEqual(
            only_added,
            {"added": ["/reference/new"], "removed": [], "content_changed": []},
        )
        muted_all = monitor.filter_changes_for_notification(changes, {"notify_on": []})
        self.assertFalse(any(muted_all.values()))

    def test_load_config_caches_disk_reads_and_invalidates_on_file_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "config.json"
            cfg_path.write_text(
                json.dumps(
                    {
                        "discord_webhook": "https://discord.example/hook",
                        "base_url": "https://docs.coinglass.com",
                        "max_workers": 4,
                    }
                ),
                encoding="utf-8",
            )
            with mock.patch.object(monitor, "CONFIG_FILE", cfg_path):
                monitor.clear_config_cache()
                real_json_load = monitor.json.load
                with mock.patch.object(monitor.json, "load", wraps=real_json_load) as load_spy:
                    c1 = monitor.load_config()
                    c1["notify_on"].append("mutated")
                    c2 = monitor.load_config()
                    self.assertEqual(load_spy.call_count, 1)
                    self.assertNotIn("mutated", c2["notify_on"])

                    # Updating config.json size/mtime invalidates cache automatically
                    cfg_path.write_text(
                        json.dumps(
                            {
                                "discord_webhook": "https://discord.example/hook",
                                "base_url": "https://docs.coinglass.com",
                                "max_workers": 12,
                            }
                        ),
                        encoding="utf-8",
                    )
                    c3 = monitor.load_config()
                    self.assertEqual(load_spy.call_count, 2)
                    self.assertEqual(c3["max_workers"], 12)
                monitor.clear_config_cache()

    def test_rotating_file_handler_configured_and_rotates_bounded_backups(self):
        self.assertIsInstance(monitor.LOG_FILE_HANDLER, RotatingFileHandler)
        self.assertEqual(monitor.LOG_FILE_HANDLER.maxBytes, 10 * 1024 * 1024)
        self.assertEqual(monitor.LOG_FILE_HANDLER.backupCount, 5)
        self.assertEqual(monitor.LOG_FILE_HANDLER.encoding, "utf-8")

        target_path = str((monitor.LOGS_DIR / "monitor.log").resolve())
        plain_handlers = [
            h
            for h in logging.getLogger().handlers
            if isinstance(h, logging.FileHandler)
            and not isinstance(h, RotatingFileHandler)
            and getattr(h, "baseFilename", None) == target_path
        ]
        self.assertEqual(plain_handlers, [])

        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "monitor.log"
            handler = monitor.create_log_file_handler(log_path, max_bytes=180, backup_count=2)
            test_logger = logging.getLogger("cg_doc_updates.rotation_test")
            test_logger.setLevel(logging.INFO)
            test_logger.propagate = False
            test_logger.addHandler(handler)
            try:
                for i in range(20):
                    test_logger.info(f"log line {i:02d} " + ("x" * 40))
            finally:
                test_logger.removeHandler(handler)
                handler.close()

            self.assertTrue(log_path.exists())
            self.assertTrue((Path(tmp) / "monitor.log.1").exists())
            self.assertTrue((Path(tmp) / "monitor.log.2").exists())
            self.assertFalse((Path(tmp) / "monitor.log.3").exists())


class NoChangesSkipGitCommitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.remote = root / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remote)], check=True)
        self.repo = root / "repo"
        subprocess.run(["git", "clone", "-q", str(self.remote), str(self.repo)], check=True)
        subprocess.run(["git", "config", "user.name", "Anon"], cwd=self.repo, check=True)
        subprocess.run(["git", "config", "user.email", "b@curvlabs.xyz"], cwd=self.repo, check=True)

        self.data_dir = self.repo / "data"
        self.docs_dir = self.repo / "docs"
        self.data_dir.mkdir()
        self.docs_dir.mkdir()

        self.urls = ["/reference/ep-1", "/reference/ep-2"]
        self.body_1 = "# Endpoint 1\nBody 1\n"
        self.body_2 = "# Endpoint 2\nBody 2\n"
        self.md5_1 = monitor.compute_content_md5(self.body_1)
        self.md5_2 = monitor.compute_content_md5(self.body_2)

        (self.data_dir / "nav_structure.json").write_text(
            json.dumps({"last_updated": "2026-11-10T00:00:00+00:00", "urls": self.urls}),
            encoding="utf-8",
        )
        (self.data_dir / "content_hashes.json").write_text(
            json.dumps(
                {
                    "last_updated": "2026-11-10T00:00:00+00:00",
                    "hashes": {
                        "/reference/ep-1": {"md5": self.md5_1, "normalized": True},
                        "/reference/ep-2": {"md5": self.md5_2, "normalized": True},
                    },
                }
            ),
            encoding="utf-8",
        )
        (self.data_dir / "last_check.json").write_text('{"timestamp": "old"}\n', encoding="utf-8")
        (self.docs_dir / "coinglass_api_v4_docs.md").write_text("# Docs\n", encoding="utf-8")
        self.cfg_file = self.repo / "config.json"

        subprocess.run(["git", "add", "-A"], cwd=self.repo, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "baseline"], cwd=self.repo, check=True)
        subprocess.run(["git", "push", "-q", "-u", "origin", "main"], cwd=self.repo, check=True)

        # Write gitignored config.json
        (self.repo / ".gitignore").write_text("config.json\n", encoding="utf-8")
        subprocess.run(["git", "add", ".gitignore"], cwd=self.repo, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "gitignore"], cwd=self.repo, check=True)
        subprocess.run(["git", "push", "-q"], cwd=self.repo, check=True)

        self.cfg_data = {
            "discord_webhook": "https://discord.example/hook",
            "base_url": "https://docs.coinglass.com",
            "min_endpoint_count": 2,
            "min_endpoint_ratio": 0.5,
            "max_endpoint_growth_ratio": 2.0,
            "max_structure_change_ratio": 0.5,
            "max_content_failure_count": 0,
            "max_content_failure_ratio": 0.0,
            "notify_on": ["new_endpoint", "removed_endpoint", "content_change"],
            "git_autocommit": True,
            "git_push": True,
        }
        self.cfg_file.write_text(json.dumps(self.cfg_data), encoding="utf-8")
        monitor.clear_config_cache()

        self.patches = [
            mock.patch.object(monitor, "BASE_DIR", self.repo),
            mock.patch.object(monitor, "CONFIG_FILE", self.cfg_file),
            mock.patch.object(monitor, "DATA_DIR", self.data_dir),
            mock.patch.object(monitor, "DOCS_DIR", self.docs_dir),
            mock.patch.object(monitor, "NAV_STRUCTURE_FILE", self.data_dir / "nav_structure.json"),
            mock.patch.object(monitor, "CONTENT_HASHES_FILE", self.data_dir / "content_hashes.json"),
            mock.patch.object(monitor, "LAST_CHECK_FILE", self.data_dir / "last_check.json"),
            mock.patch.object(monitor, "FULL_DOCS_FILE", self.docs_dir / "coinglass_api_v4_docs.md"),
            mock.patch.object(monitor, "LLMS_SNAPSHOT_FILE", self.data_dir / "llms.txt"),
        ]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(monitor.clear_config_cache)
        self.addCleanup(self.tmp.cleanup)

    def _head_sha(self, repo: Path, rev: str = "HEAD") -> str:
        return subprocess.run(
            ["git", "rev-parse", rev], cwd=repo, check=True, capture_output=True, text=True
        ).stdout.strip()

    def _commit_count(self, repo: Path, rev: str = "HEAD") -> int:
        return int(
            subprocess.run(
                ["git", "rev-list", "--count", rev],
                cwd=repo,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        )

    def _remote_file_text(self, rel_path: str, branch: str = "main") -> str:
        return subprocess.run(
            ["git", "show", f"{branch}:{rel_path}"],
            cwd=self.remote,
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    def test_no_changes_updates_local_last_check_and_heartbeat_without_git_commit(self):
        before_sha = self._head_sha(self.repo)
        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")

        def fake_urlopen(req, timeout=30):
            url = req.full_url
            if url.endswith("/llms.txt"):
                return _FakeHTTPResponse(llms_body)
            if url.endswith("/ep-1.md"):
                return _FakeHTTPResponse(self.body_1.encode("utf-8"))
            if url.endswith("/ep-2.md"):
                return _FakeHTTPResponse(self.body_2.encode("utf-8"))
            raise AssertionError(f"Unexpected URL {url}")

        real_json_load = monitor.json.load
        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True) as hb_mock,
            mock.patch.object(monitor, "sync_to_git") as git_mock,
            mock.patch.object(monitor.json, "load", wraps=real_json_load) as json_load_spy,
        ):
            monitor.run_check()

        # Heartbeat sent and local last_check.json updated
        hb_mock.assert_called_once_with(2, mock.ANY)
        last_check = json.loads((self.data_dir / "last_check.json").read_text(encoding="utf-8"))
        self.assertFalse(last_check["changes_detected"])
        self.assertEqual(last_check["total_endpoints"], 2)

        # No git commit or sync_to_git call on "no changes"
        git_mock.assert_not_called()
        self.assertEqual(self._head_sha(self.repo), before_sha)
        self.assertEqual(self._head_sha(self.remote), before_sha)
        # Config + 2 baseline JSONs = 3 json.load calls total (config.json read once, not per page!)
        self.assertEqual(json_load_spy.call_count, 3)

    def test_notify_on_suppresses_muted_change_alert_while_updating_baseline_and_git(self):
        muted_cfg = dict(self.cfg_data, notify_on=["new_endpoint"])
        self.cfg_file.write_text(json.dumps(muted_cfg), encoding="utf-8")
        monitor.clear_config_cache()

        before_sha = self._head_sha(self.repo)
        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")

        def fake_urlopen(req, timeout=30):
            url = req.full_url
            if url.endswith("/llms.txt"):
                return _FakeHTTPResponse(llms_body)
            if url.endswith("/ep-1.md"):
                return _FakeHTTPResponse(b"# Endpoint 1\nModified content!\n")
            if url.endswith("/ep-2.md"):
                return _FakeHTTPResponse(self.body_2.encode("utf-8"))
            raise AssertionError(f"Unexpected URL {url}")

        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_discord_notification") as notify_mock,
        ):
            monitor.run_check()

        # Content change was muted by notify_on=["new_endpoint"], so Discord alert is skipped
        notify_mock.assert_not_called()
        # Baseline and git repo ARE updated because real doc changes occurred
        after_sha = self._head_sha(self.repo)
        self.assertNotEqual(after_sha, before_sha)
        self.assertEqual(self._head_sha(self.remote), after_sha)

    def test_failed_discord_leaves_no_orphaned_docs_for_subsequent_git_sync(self):
        before_sha = self._head_sha(self.repo)
        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")

        def fake_urlopen(req, timeout=30):
            url = req.full_url
            if url.endswith("/llms.txt"):
                return _FakeHTTPResponse(llms_body)
            if url.endswith("/ep-1.md"):
                return _FakeHTTPResponse(b"# Endpoint 1\nChanged while Discord is down\n")
            if url.endswith("/ep-2.md"):
                return _FakeHTTPResponse(self.body_2.encode("utf-8"))
            raise AssertionError(f"Unexpected URL {url}")

        # Keep existing llms.txt clean first so docs/ isolation is directly tested
        with (
            mock.patch.object(monitor, "fetch_nav_urls", return_value=list(self.urls)),
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_discord_notification", return_value=False),
        ):
            monitor.run_check()

        # Running sync_to_git afterward must NOT find any orphaned dated or updated docs/*.md!
        self.assertTrue(monitor.sync_to_git(self.cfg_data, "data: subsequent sync", self.repo))
        self.assertEqual(self._head_sha(self.repo), before_sha)
        self.assertEqual(
            sorted(p.name for p in self.docs_dir.iterdir()),
            ["coinglass_api_v4_docs.md"],
        )
        self.assertEqual((self.docs_dir / "coinglass_api_v4_docs.md").read_text(encoding="utf-8"), "# Docs\n")

    def test_rejected_push_is_retried_on_next_unchanged_check_without_extra_commits(self):
        baseline_sha = self._head_sha(self.repo)
        baseline_count = self._commit_count(self.repo)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)

        # Install pre-receive hook on bare remote to reject Round 1 git push
        hook_path = self.remote / "hooks" / "pre-receive"
        hook_path.parent.mkdir(parents=True, exist_ok=True)
        hook_path.write_text("#!/bin/sh\necho 'simulated remote push rejection' >&2\nexit 1\n", encoding="utf-8")
        hook_path.chmod(0o755)

        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")
        updated_ep1 = b"# Endpoint 1\nBody 1 updated in round 1\n"

        def fake_urlopen(req, timeout=30):
            url = req.full_url
            if url.endswith("/llms.txt"):
                return _FakeHTTPResponse(llms_body)
            if url.endswith("/ep-1.md"):
                return _FakeHTTPResponse(updated_ep1)
            if url.endswith("/ep-2.md"):
                return _FakeHTTPResponse(self.body_2.encode("utf-8"))
            raise AssertionError(f"Unexpected URL {url}")

        # Round 1: Doc changes detected -> local commit succeeds, push rejected by pre-receive hook
        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_discord_notification", return_value=True) as change_mock,
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock,
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True) as hb_mock,
        ):
            monitor.run_check()

        change_mock.assert_called_once()
        alert_mock.assert_called_once()
        hb_mock.assert_not_called()

        round1_local_sha = self._head_sha(self.repo)
        self.assertNotEqual(round1_local_sha, baseline_sha)
        self.assertEqual(self._commit_count(self.repo), baseline_count + 1)
        # Bare remote still has old commit and old docs content
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)
        self.assertEqual(self._remote_file_text("docs/coinglass_api_v4_docs.md"), "# Docs\n")

        # Restore remote by removing the rejecting pre-receive hook
        hook_path.unlink()

        # Round 2: Content is unchanged relative to Round 1's local baseline -> pushes backlog commit
        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_discord_notification", return_value=True) as change_mock_r2,
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock_r2,
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True) as hb_mock_r2,
        ):
            monitor.run_check()

        change_mock_r2.assert_not_called()
        alert_mock_r2.assert_not_called()
        hb_mock_r2.assert_called_once_with(2, mock.ANY)

        last_check = json.loads((self.data_dir / "last_check.json").read_text(encoding="utf-8"))
        self.assertFalse(last_check["changes_detected"])

        # Bare remote now has Round 1's commit and updated documentation, with ZERO extra heartbeat/last_check commits
        self.assertEqual(self._head_sha(self.repo), round1_local_sha)
        self.assertEqual(self._head_sha(self.remote, "main"), round1_local_sha)
        self.assertEqual(self._commit_count(self.repo), baseline_count + 1)
        self.assertEqual(self._commit_count(self.remote, "main"), baseline_count + 1)
        self.assertIn(
            "Body 1 updated in round 1",
            self._remote_file_text("docs/coinglass_api_v4_docs.md"),
        )

        # Round 3: Still unchanged -> ahead is 0, no commits and no push errors
        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True),
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock_r3,
        ):
            monitor.run_check()

        alert_mock_r3.assert_not_called()
        self.assertEqual(self._head_sha(self.repo), round1_local_sha)
        self.assertEqual(self._head_sha(self.remote, "main"), round1_local_sha)
        self.assertEqual(self._commit_count(self.repo), baseline_count + 1)

    def test_unchanged_check_preserves_git_push_false_git_autocommit_false_and_dry_run_boundaries(self):
        baseline_sha = self._head_sha(self.repo)
        baseline_count = self._commit_count(self.repo)
        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")

        def make_urlopen(ep1_text: str):
            def _fake(req, timeout=30):
                url = req.full_url
                if url.endswith("/llms.txt"):
                    return _FakeHTTPResponse(llms_body)
                if url.endswith("/ep-1.md"):
                    return _FakeHTTPResponse(ep1_text.encode("utf-8"))
                if url.endswith("/ep-2.md"):
                    return _FakeHTTPResponse(self.body_2.encode("utf-8"))
                raise AssertionError(f"Unexpected URL {url}")
            return _fake

        # 1) git_autocommit=True, git_push=False: commits locally on change, never pushes on change or unchanged
        no_push_cfg = dict(self.cfg_data, git_autocommit=True, git_push=False)
        self.cfg_file.write_text(json.dumps(no_push_cfg), encoding="utf-8")
        monitor.clear_config_cache()

        with (
            mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nLocal commit only\n")),
            mock.patch.object(monitor, "send_discord_notification", return_value=True),
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock,
        ):
            monitor.run_check()

        local_commit_sha = self._head_sha(self.repo)
        self.assertNotEqual(local_commit_sha, baseline_sha)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)
        alert_mock.assert_not_called()

        with (
            mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nLocal commit only\n")),
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True),
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock,
        ):
            monitor.run_check()

        self.assertEqual(self._head_sha(self.repo), local_commit_sha)
        self.assertEqual(self._commit_count(self.repo), baseline_count + 1)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)
        alert_mock.assert_not_called()

        # 2) dry_run=True with git_autocommit=True, git_push=True: never pushes backlog commit or creates new commit
        self.cfg_file.write_text(json.dumps(self.cfg_data), encoding="utf-8")
        monitor.clear_config_cache()
        last_check_before_dry = (self.data_dir / "last_check.json").read_text(encoding="utf-8")

        with mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nLocal commit only\n")):
            monitor.run_check(dry_run=True)
        with mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nDry run new edit\n")):
            monitor.run_check(dry_run=True)

        self.assertEqual(self._head_sha(self.repo), local_commit_sha)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)
        self.assertEqual((self.data_dir / "last_check.json").read_text(encoding="utf-8"), last_check_before_dry)

        # 3) git_autocommit=False, git_push=True: never creates commit on change and never pushes existing backlog
        no_autocommit_cfg = dict(self.cfg_data, git_autocommit=False, git_push=True)
        self.cfg_file.write_text(json.dumps(no_autocommit_cfg), encoding="utf-8")
        monitor.clear_config_cache()

        with (
            mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nLocal commit only\n")),
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True),
        ):
            monitor.run_check()

        self.assertEqual(self._head_sha(self.repo), local_commit_sha)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)

        with (
            mock.patch.object(monitor, "urlopen", side_effect=make_urlopen("# Endpoint 1\nDisk only update\n")),
            mock.patch.object(monitor, "send_discord_notification", return_value=True),
        ):
            monitor.run_check()

        self.assertIn("Disk only update", (self.docs_dir / "coinglass_api_v4_docs.md").read_text(encoding="utf-8"))
        self.assertEqual(self._head_sha(self.repo), local_commit_sha)
        self.assertEqual(self._commit_count(self.repo), baseline_count + 1)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)

    def test_unchanged_check_pushes_backlog_without_upstream_tracking_ref(self):
        baseline_sha = self._head_sha(self.repo)
        llms_body = (
            "https://docs.coinglass.com/reference/ep-1.md\n"
            "https://docs.coinglass.com/reference/ep-2.md\n"
        ).encode("utf-8")

        def fake_urlopen(req, timeout=30):
            url = req.full_url
            if url.endswith("/llms.txt"):
                return _FakeHTTPResponse(llms_body)
            if url.endswith("/ep-1.md"):
                return _FakeHTTPResponse(self.body_1.encode("utf-8"))
            if url.endswith("/ep-2.md"):
                return _FakeHTTPResponse(self.body_2.encode("utf-8"))
            raise AssertionError(f"Unexpected URL {url}")

        # Create a committed doc change locally, then remove upstream tracking & remote-tracking ref
        (self.docs_dir / "coinglass_api_v4_docs.md").write_text("# Updated Docs Backlog\n", encoding="utf-8")
        subprocess.run(["git", "add", "docs/coinglass_api_v4_docs.md"], cwd=self.repo, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "data: backlog doc update"], cwd=self.repo, check=True)
        backlog_sha = self._head_sha(self.repo)
        backlog_count = self._commit_count(self.repo)
        subprocess.run(["git", "branch", "--unset-upstream", "main"], cwd=self.repo, check=True)
        subprocess.run(["git", "update-ref", "-d", "refs/remotes/origin/main"], cwd=self.repo, check=True)
        self.assertEqual(self._head_sha(self.remote, "main"), baseline_sha)

        with (
            mock.patch.object(monitor, "urlopen", side_effect=fake_urlopen),
            mock.patch.object(monitor, "send_heartbeat_notification", return_value=True),
            mock.patch.object(monitor, "send_alert_notification", return_value=True) as alert_mock,
        ):
            monitor.run_check()

        alert_mock.assert_not_called()
        self.assertEqual(self._head_sha(self.remote, "main"), backlog_sha)
        self.assertEqual(self._commit_count(self.repo), backlog_count)
        self.assertEqual(self._remote_file_text("docs/coinglass_api_v4_docs.md"), "# Updated Docs Backlog\n")


class SafetyGuardsAndNavigationParsingTest(unittest.TestCase):
    def test_llms_navigation_extracts_deduped_reference_urls(self):
        cfg = {"discord_webhook": "https://discord.example/hook", "base_url": "https://docs.coinglass.com"}
        llms_sample = (
            "# CoinGlass Docs\n"
            "- [Auth](https://docs.coinglass.com/reference/authentication.md)\n"
            "- [Auth dup](https://docs.coinglass.com/reference/authentication.md#header)\n"
            "- [OI](/reference/oi-ohlc-history.md?foo=1)\n"
        ).encode("utf-8")
        with mock.patch.object(monitor, "urlopen", return_value=_FakeHTTPResponse(llms_sample)):
            urls = monitor.fetch_nav_urls_llms(save_snapshot=False, config=cfg)
        self.assertEqual(urls, ["/reference/authentication", "/reference/oi-ohlc-history"])

    def test_safety_guards_reject_anomalous_counts_and_failures(self):
        cfg = {
            "min_endpoint_count": 100,
            "min_endpoint_ratio": 0.6,
            "max_endpoint_growth_ratio": 1.6,
            "max_structure_change_ratio": 0.5,
            "max_content_failure_count": 0,
            "max_content_failure_ratio": 0.0,
        }
        old_nav = {"urls": [f"/reference/u-{i}" for i in range(180)]}
        self.assertIsNotNone(monitor.low_endpoint_count_reason(50, old_nav, cfg))
        self.assertIsNotNone(monitor.low_endpoint_count_reason(300, old_nav, cfg))
        self.assertIsNone(monitor.low_endpoint_count_reason(188, old_nav, cfg))
        self.assertIsNotNone(monitor.content_failure_reason(["/reference/u-1"], 188, cfg))
        self.assertIsNone(monitor.content_failure_reason([], 188, cfg))


if __name__ == "__main__":
    unittest.main()
