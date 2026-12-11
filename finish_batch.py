"""Wait for the active MCC batches, retry unfinished exports, and package the result."""

import argparse
from pathlib import Path
import subprocess
import sys
import time

from package_mcc import coverage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--analysis-timeout", type=int, default=1800, metavar="SECONDS")
    parser.add_argument("--resume-now", action="store_true",
                        help="Start retries immediately after checking that projects are unlocked.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    projects = args.work.resolve() / "projects"
    unlocked_polls = 0
    deadline = time.monotonic() + 8 * 60 * 60
    if not args.resume_now:
        print("Waiting for active Ghidra projects to close.", flush=True)
    while not args.resume_now and time.monotonic() < deadline:
        status = list(coverage(root))
        active = any(projects.rglob("*.lock"))
        running = any(row["ghidra_status"] == "Running" for row in status)
        queued = any(row["ghidra_status"] == "Queued" for row in status)
        if not active and not running and not queued:
            break
        unlocked_polls = 0 if active else unlocked_polls + 1
        if unlocked_polls == 10:
            break
        time.sleep(30)
    if any(projects.rglob("*.lock")):
        print("Ghidra projects are still locked. Run this batch again when the active jobs have closed.", flush=True)
        return 1
    if any(not row["ghidra_status"].startswith("Complete") for row in coverage(root)):
        print("Retrying pending Ghidra passes with the faster analysis profile.", flush=True)
        subprocess.run(
            [sys.executable, str(root / "run_mcc.py"), "--work", str(args.work.resolve()),
             "--workers", str(args.workers), "--cpus", "2", "--heap", "4G", "--fast-analysis",
             "--analysis-timeout", str(args.analysis_timeout)],
            check=False,
        )
    states = list(coverage(root))
    complete = all(row["ghidra_status"].startswith("Complete") for row in states)
    package = subprocess.run(
        [sys.executable, str(root / "package_mcc.py"), "--projects", str(projects),
         "--archive", str(args.archive.resolve())],
        check=False,
    )
    return int(not complete or package.returncode != 0)


if __name__ == "__main__":
    raise SystemExit(main())
