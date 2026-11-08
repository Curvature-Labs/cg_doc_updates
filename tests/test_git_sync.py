"""Exercise sync_to_git against real temporary git repositories."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import monitor


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, text=True
    ).stdout.strip()


class SyncToGitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.remote = root / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remote)], check=True)
        self.repo = self._clone("repo")
        (self.repo / "data").mkdir()
        (self.repo / "docs").mkdir()
        (self.repo / "monitor.py").write_text("code\n")
        (self.repo / "data" / "last_check.json").write_text("{}\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "init")
        git(self.repo, "push", "-q", "-u", "origin", "main")
        self.config = {"git_autocommit": True, "git_push": True, "git_timeout_seconds": 30}
        patcher = mock.patch.object(monitor, "send_alert_notification", return_value=True)
        self.alert = patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        self.tmp.cleanup()

    def _clone(self, name: str) -> Path:
        path = Path(self.tmp.name) / name
        subprocess.run(["git", "clone", "-q", str(self.remote), str(path)], check=True, capture_output=True)
        git(path, "config", "user.name", "Test")
        git(path, "config", "user.email", "test@example.com")
        return path

    def remote_head(self) -> str:
        return git(self.remote, "rev-parse", "main")

    def test_commits_only_output_dirs_and_pushes(self):
        (self.repo / "data" / "last_check.json").write_text(json.dumps({"n": 1}))
        (self.repo / "docs" / "2026-11-08_snapshot.md").write_text("snapshot\n")
        (self.repo / "monitor.py").write_text("local code edit\n")

        self.assertTrue(monitor.sync_to_git(self.config, "data: doc check", self.repo))

        self.assertEqual(self.remote_head(), git(self.repo, "rev-parse", "HEAD"))
        changed = git(self.repo, "show", "--name-only", "--format=", "HEAD").splitlines()
        self.assertEqual(sorted(changed), ["data/last_check.json", "docs/2026-11-08_snapshot.md"])
        self.assertIn("monitor.py", git(self.repo, "status", "--porcelain"))
        self.alert.assert_not_called()

    def test_no_changes_makes_no_commit(self):
        before = git(self.repo, "rev-parse", "HEAD")
        self.assertTrue(monitor.sync_to_git(self.config, "data: doc check", self.repo))
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), before)
        self.assertEqual(self.remote_head(), before)

    def test_retries_unpushed_commit_from_earlier_run(self):
        (self.repo / "data" / "last_check.json").write_text("unpushed\n")
        git(self.repo, "commit", "-q", "-am", "earlier run")
        self.assertTrue(monitor.sync_to_git(self.config, "data: doc check", self.repo))
        self.assertEqual(self.remote_head(), git(self.repo, "rev-parse", "HEAD"))

    def test_merges_when_upstream_moved(self):
        other = self._clone("other")
        (other / "monitor.py").write_text("merged code change\n")
        git(other, "commit", "-q", "-am", "code change")
        git(other, "push", "-q")

        (self.repo / "data" / "last_check.json").write_text("after upstream moved\n")
        self.assertTrue(monitor.sync_to_git(self.config, "data: doc check", self.repo))

        head = git(self.repo, "rev-parse", "HEAD")
        self.assertEqual(self.remote_head(), head)
        self.assertEqual((self.repo / "monitor.py").read_text(), "merged code change\n")
        self.alert.assert_not_called()

    def test_failure_alerts_and_returns_false(self):
        git(self.repo, "remote", "set-url", "origin", str(Path(self.tmp.name) / "missing.git"))
        (self.repo / "data" / "last_check.json").write_text("cannot push\n")
        self.assertFalse(monitor.sync_to_git(self.config, "data: doc check", self.repo))
        self.alert.assert_called_once()

    def test_disabled_is_noop(self):
        (self.repo / "data" / "last_check.json").write_text("ignored\n")
        self.assertTrue(monitor.sync_to_git({"git_autocommit": False}, "x", self.repo))
        self.assertIn("data/last_check.json", git(self.repo, "status", "--porcelain"))


if __name__ == "__main__":
    unittest.main()
