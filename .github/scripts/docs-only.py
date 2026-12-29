# dev-workflow docs-only hook v1
"""Exit 0 only for verified prose-only pre-push records. All other cases need the original hook."""
import os
import re
import subprocess
import sys


def passive(path):
    if path == "README.md":
        return True
    if path in {"CONTRIBUTING.md", "MIGRATE.md", "runbook.md"}:
        return True
    if not re.fullmatch(r"docs/[\w][\w .-]*\.md", path):
        return False
    name = path.split("/")[1].lower()
    return not (
        name in {"agents.md", "claude.md", "gemini.md", "rules.md", "skill.md", "deploy-mac-mini.md"}
        or name.startswith(("bootstrap", "fixture", "generated", "snapshot", "method-v4"))
        or re.match(r"\d{4}-\d\d-\d\d", name)
    )


def check_fences(text, name):
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"[ \t]*", line):
                fence = None
        else:
            start = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if start:
                fence = start.group(1)
    if fence:
        raise SystemExit(f"{name}: unclosed Markdown fence")


def git(*args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args], stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"}, timeout=10,
    )


def ordinary_blob(oid):
    if int(git("cat-file", "-s", oid)) > 4 * 1024 * 1024:
        return False
    text = git("cat-file", "blob", oid).decode("utf-8")
    if not text.strip() or "\0" in text or re.search(r"^(?:<<<<<<< |>>>>>>> )", text, re.M):
        return False
    if re.search(r"<!--\s*(?:bootstrap:begin|doctest|generated)|^ *[`~]{3,}(?:doctest|pycon)\b", text, re.I | re.M):
        return False
    check_fences(text, "pushed document")
    return True


def docs_diff(base, tip, seen):
    git("merge-base", "--is-ancestor", base, tip)
    fields = git("diff", "--raw", "--no-abbrev", "--no-renames", "--ignore-submodules=none",
                 "-z", base, tip, "--").split(b"\0")
    if len(fields) < 3 or len(fields) % 2 != 1 or fields[-1]:
        return False
    for meta, name in zip(fields[::2], fields[1::2]):
        old, new, before, after, status = meta.split()
        if (old, new, status) not in {(b":100644", b"100644", b"M"), (b":000000", b"100644", b"A")}:
            return False
        if not passive(name.decode("utf-8")):
            return False
        for oid in ((before, after) if status == b"M" else (after,)):
            if oid not in seen:
                if not ordinary_blob(oid.decode("ascii")):
                    return False
                seen.add(oid)
    return True


def docs_only(records, remote, default):
    if remote != "origin" or default not in ("main", "master"):
        return False
    ref = "refs/remotes/origin/" + default
    pointed = git("for-each-ref", "--format=%(symref)", "refs/remotes/origin/HEAD").decode().strip()
    if pointed and pointed != ref:
        return False
    base = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    seen = set()
    for line in records:
        local, tip, target, old = line.decode().split()
        if local != "HEAD" and not local.startswith("refs/heads/"):
            return False
        if not target.startswith("refs/heads/"):
            return False
        if not all(re.fullmatch("[0-9a-f]{40}", sha) for sha in (tip, old, base)):
            return False
        if tip == "0" * 40 or git("cat-file", "-t", tip).strip() != b"commit":
            return False
        # A new ref has no remote parent. An existing ref also needs the complete
        # default-to-tip comparison, even if its latest edit only touched README.
        if target == "refs/heads/" + default and old != base:
            return False
        if not docs_diff(base, tip, seen):
            return False
        if old not in ("0" * 40, base) and not docs_diff(old, tip, seen):
            return False
    return bool(seen)


if __name__ == "__main__":
    try:
        ok = len(sys.argv) == 3 and docs_only(sys.stdin.buffer, *sys.argv[1:])
    except (OSError, ValueError, subprocess.SubprocessError, SystemExit):
        ok = False
    if ok:
        print("pre-push: verified documentation only", file=sys.stderr)
    sys.exit(0 if ok else 1)
# end dev-workflow docs-only hook
