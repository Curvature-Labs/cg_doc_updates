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

    def test_push_unpushed_commits_pushes_backlog_without_staging_dirty_worktree(self):
        (self.repo / "data" / "last_check.json").write_text('{"n": 1}\n')
        git(self.repo, "commit", "-q", "-am", "backlog doc commit")
        backlog_sha = git(self.repo, "rev-parse", "HEAD")
        before_count = int(git(self.repo, "rev-list", "--count", "HEAD"))

        # Simulate runtime metadata modified on an unchanged check plus local code edits.
        (self.repo / "data" / "last_check.json").write_text('{"n": 2, "changes_detected": false}\n')
        (self.repo / "monitor.py").write_text("uncommitted code edit\n")

        self.assertTrue(monitor.push_unpushed_commits(self.config, self.repo))

        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), backlog_sha)
        self.assertEqual(self.remote_head(), backlog_sha)
        self.assertEqual(int(git(self.repo, "rev-list", "--count", "HEAD")), before_count)
        status = git(self.repo, "status", "--porcelain")
        self.assertIn("data/last_check.json", status)
        self.assertIn("monitor.py", status)
        self.alert.assert_not_called()

    def test_pushes_backlog_when_upstream_tracking_not_configured_or_empty_remote(self):
        empty_remote = Path(self.tmp.name) / "empty_remote.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(empty_remote)], check=True)
        untracked_repo = Path(self.tmp.name) / "untracked_repo"
        subprocess.run(["git", "init", "-q", "-b", "main", str(untracked_repo)], check=True)
        git(untracked_repo, "config", "user.name", "Anon")
        git(untracked_repo, "config", "user.email", "b@curvlabs.xyz")
        git(untracked_repo, "remote", "add", "origin", str(empty_remote))
        (untracked_repo / "data").mkdir()
        (untracked_repo / "docs").mkdir()
        (untracked_repo / "docs" / "coinglass_api_v4_docs.md").write_text("# Initial\n")
        git(untracked_repo, "add", "-A")
        git(untracked_repo, "commit", "-q", "-m", "initial without -u")
        local_sha = git(untracked_repo, "rev-parse", "HEAD")

        # Verify @{upstream} does not exist yet
        up_check = subprocess.run(
            ["git", "rev-parse", "@{upstream}"], cwd=untracked_repo, capture_output=True, text=True
        )
        self.assertNotEqual(up_check.returncode, 0)

        self.assertTrue(monitor.push_unpushed_commits(self.config, untracked_repo))
        self.assertEqual(git(empty_remote, "rev-parse", "main"), local_sha)
        self.assertEqual(git(untracked_repo, "rev-parse", "--abbrev-ref", "@{upstream}"), "origin/main")

        # Second call with no new commits is a clean no-op
        self.assertTrue(monitor.push_unpushed_commits(self.config, untracked_repo))
        self.assertEqual(git(empty_remote, "rev-parse", "main"), local_sha)
        self.alert.assert_not_called()

    def test_supports_explicit_git_remote_and_git_branch(self):
        archive_remote = Path(self.tmp.name) / "archive.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(archive_remote)], check=True)
        git(self.repo, "remote", "add", "archive", str(archive_remote))
        origin_before = self.remote_head()

        (self.repo / "docs" / "coinglass_api_v4_docs.md").write_text("# Snapshot\n")
        git(self.repo, "add", "docs/coinglass_api_v4_docs.md")
        git(self.repo, "commit", "-q", "-m", "doc snapshot")
        head_sha = git(self.repo, "rev-parse", "HEAD")

        custom_cfg = dict(self.config, git_remote="archive", git_branch="docs-feed")
        self.assertTrue(monitor.push_unpushed_commits(custom_cfg, self.repo))

        self.assertEqual(git(archive_remote, "rev-parse", "docs-feed"), head_sha)
        self.assertEqual(self.remote_head(), origin_before)
        self.assertEqual(git(self.repo, "rev-parse", "--abbrev-ref", "@{upstream}"), "origin/main")

    def test_push_unpushed_commits_honors_git_push_false_and_git_autocommit_false(self):
        before_remote = self.remote_head()
        (self.repo / "docs" / "coinglass_api_v4_docs.md").write_text("# Local only\n")
        git(self.repo, "add", "docs/coinglass_api_v4_docs.md")
        git(self.repo, "commit", "-q", "-m", "local only")

        self.assertTrue(
            monitor.push_unpushed_commits({"git_autocommit": True, "git_push": False}, self.repo)
        )
        self.assertEqual(self.remote_head(), before_remote)

        self.assertTrue(
            monitor.push_unpushed_commits({"git_autocommit": False, "git_push": True}, self.repo)
        )
        self.assertEqual(self.remote_head(), before_remote)
        self.alert.assert_not_called()


if __name__ == "__main__":
    unittest.main()
