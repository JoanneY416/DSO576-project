"""R8.2: prove each published-result test rejects a wrong UI calculation call.

Runs the unchanged published-result tests against disposable copies. Never edits
the real app or its data. A successful command requires six baseline passes and
six assertion failures after the two threshold arguments are swapped.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "verification-evidence"


def run_case(parent: Path, name: str, source: str) -> subprocess.CompletedProcess:
    work = parent / name
    (work / "tests").mkdir(parents=True)
    (work / "app.py").write_text(source)
    # Real copies keep this check portable to Windows without symlink privileges.
    (work / "data").mkdir()
    for filename in ("podcastindex_decision_scope.db", "podcastindex_decision_scope.json"):
        shutil.copy2(ROOT / "data" / filename, work / "data" / filename)
    shutil.copy2(ROOT / "tests/test_published_results.py", work / "tests")
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-rA", "--tb=short",
         "tests/test_published_results.py"],
        cwd=work, env=env, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, timeout=180,
    )
    (EVIDENCE / f"{name}.txt").write_text(result.stdout)
    print(f"{name}: exit {result.returncode}")
    print(result.stdout)
    return result


def main() -> None:
    EVIDENCE.mkdir(exist_ok=True)
    source = (ROOT / "app.py").read_text()
    original = "    days_active,\n    min_episodes,\n    explicit_preference,\n    min_discovery_score,\n    snapshot,"
    changed = "    days_active,\n    min_discovery_score,\n    explicit_preference,\n    min_episodes,\n    snapshot,"
    if source.count(original) != 1:
        raise SystemExit("Expected one page-to-screening call; no files changed.")
    with tempfile.TemporaryDirectory(prefix="podcast-mutation-") as directory:
        parent = Path(directory)
        baseline = run_case(parent, "published-baseline", source)
        mutant = run_case(parent, "published-threshold-swap", source.replace(original, changed))
    if baseline.returncode != 0 or "6 passed" not in baseline.stdout:
        raise SystemExit("Baseline must pass all six published cases.")
    failures = [line for line in mutant.stdout.splitlines() if line.startswith("FAILED ")]
    if mutant.returncode != 1 or len(failures) != 6 or "AssertionError" not in mutant.stdout:
        raise SystemExit("Expected six calculation-assertion failures, not a harness error.")
    print("PASS: all six published-result tests reject the wrong threshold call.")
    print("This demonstrates sensitivity to this mutation, not every possible error.")


if __name__ == "__main__":
    main()
