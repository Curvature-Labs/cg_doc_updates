#!/usr/bin/env bash
# The CI steps, shared by .github/workflows/ci.yml and .githooks/pre-push.
#   scripts/ci.sh [setup|check|test]...    no argument runs all of them
set -euo pipefail
cd "$(dirname "$0")/.."
VENV=${CI_VENV:-${RUNNER_TEMP:-${TMPDIR:-/tmp}}/cg-doc-updates-ci-venv}

step_setup() {
  uv venv --quiet --clear "$VENV"
  uv pip install --quiet --python "$VENV" pytest
}

step_check() {
  uvx ruff@0.17.8 check .
  local f
  while IFS= read -r f; do bash -n "$f"; done < <(git ls-files '*.sh')
}

step_test() {
  "$VENV/bin/python" monitor.py --help >/dev/null
  # The unittest run is the documented one, on the standard library alone.
  "$VENV/bin/python" -m unittest discover -s tests -v
  "$VENV/bin/pytest" -v
}

[ $# -gt 0 ] || set -- setup check test
for step in "$@"; do
  case $step in
    setup|check|test) "step_$step" ;;
    *) echo "unknown step: $step" >&2; exit 2 ;;
  esac
done
