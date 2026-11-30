"""Upload all demo jobs on normal builds and one job on a PR comment build."""

import json
import os
import subprocess
import sys


COMMAND = "/ci-cuda"
JOBS = {
    "first-job": "echo 'first-job ran'",
    "second-job": "echo 'second-job ran'",
}


def selected_jobs() -> list[str]:
    if os.environ.get("BUILDKITE_GITHUB_EVENT") != "issue_comment":
        return list(JOBS)
    if not os.environ.get("BUILDKITE_PULL_REQUEST", "").isdigit():
        raise ValueError("Expected a pull request conversation comment")

    webhook = subprocess.check_output(
        ["buildkite-agent", "meta-data", "get", "buildkite:webhook"],
        encoding="utf-8",
    )
    payload = json.loads(webhook)
    comment = payload["comment"]["body"].strip()
    parts = comment.split()
    if payload.get("action") != "created" or len(comment.splitlines()) != 1:
        raise ValueError(f"Expected a new, one-line comment: {COMMAND} <job-key>")
    if len(parts) != 2 or parts[0] != COMMAND or parts[1] not in JOBS:
        names = ", ".join(JOBS)
        raise ValueError(f"Expected {COMMAND} <job-key>. Available jobs: {names}")
    return [parts[1]]


def main() -> int:
    try:
        jobs = selected_jobs()
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"Could not select demo jobs: {exc}", file=sys.stderr)
        return 1

    print(f"Selected demo jobs: {', '.join(jobs)}", flush=True)
    pipeline = {"steps": [{"key": key, "label": key, "command": JOBS[key]} for key in jobs]}
    subprocess.run(
        ["buildkite-agent", "pipeline", "upload"],
        input=json.dumps(pipeline),
        encoding="utf-8",
        check=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
