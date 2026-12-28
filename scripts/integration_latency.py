"""Report integration times for one repository and target branch, in hours.

python scripts/integration_latency.py --repo OWNER/REPO --base main --limit 30
python scripts/integration_latency.py --repo OWNER/REPO --raw > sample.json
python scripts/integration_latency.py --input sample.json

One read-only gh query samples the most recently opened PRs already merged
into the target branch. One observation per PR, including for batch merges.
Starts are the first listed commit's author time, opening, and the last
transition to ready for review (opening if never in draft). All end at merge.
Readiness for review can precede approval and CI. Rebases can change the
first commit. Open PRs, direct pushes and later integration into a different
repository are outside this sample. Use these signals for coordination only.
"""

import argparse
from datetime import datetime
import json
from pathlib import Path
from statistics import median
import subprocess


QUERY = """
query($owner: String!, $name: String!, $base: String!, $count: Int!) {
  repository(owner: $owner, name: $name) {
    nameWithOwner
    pullRequests(baseRefName: $base, states: [MERGED], first: $count,
                 orderBy: {field: CREATED_AT, direction: DESC}) {
      nodes {
        number baseRefName createdAt mergedAt
        commits(first: 1) { nodes { commit { authoredDate } } }
        timelineItems(last: 1, itemTypes: [READY_FOR_REVIEW_EVENT, CONVERT_TO_DRAFT_EVENT]) {
          nodes { __typename ... on ReadyForReviewEvent { createdAt } }
        }
      }
    }
  }
}
"""


def fetch(repo, base, limit):
    owner, name = repo.split("/")
    command = ["gh", "api", "graphql", "-f", "query=" + QUERY,
               "-f", "owner=" + owner, "-f", "name=" + name,
               "-f", "base=" + base, "-F", f"count={limit}"]
    return json.loads(subprocess.check_output(command))


def elapsed(start, end):
    if not start or not end:
        return None
    try:
        a, b = (datetime.fromisoformat(t.replace("Z", "+00:00")) for t in (start, end))
    except ValueError:
        return None
    if a.tzinfo and b.tzinfo and b >= a:
        return (b - a).total_seconds() / 3600
    return None


def summarize(samples):
    values = sorted(v for v in samples if v is not None)
    n = len(values)
    return {
        "n": n, "missing_or_invalid": len(samples) - n,
        "median_hours": round(median(values), 3) if n else None,
        "p90_hours": round(values[(9 * n - 1) // 10], 3) if n else None,  # nearest rank
    }


def report(result, base):
    if result.get("errors"):
        raise ValueError("GitHub returned errors, refusing partial data")
    repo = result["data"]["repository"]
    rows = repo["pullRequests"]["nodes"]
    metrics = {"first_commit_to_merge": [], "opened_to_merge": [], "ready_for_review_to_merge": []}
    for pr in rows:
        if pr["baseRefName"] != base:
            raise ValueError(f"PR #{pr['number']} targets a different branch")
        commits = pr["commits"]["nodes"]
        authored = commits[0]["commit"]["authoredDate"] if commits else None
        events = pr["timelineItems"]["nodes"]
        opened, merged = pr["createdAt"], pr["mergedAt"]
        ready = opened
        if events:
            last = events[-1]
            ready = last["createdAt"] if last["__typename"] == "ReadyForReviewEvent" else None
            if elapsed(opened, ready) is None:
                ready = None
        metrics["first_commit_to_merge"].append(elapsed(authored, merged))
        metrics["opened_to_merge"].append(elapsed(opened, merged))
        metrics["ready_for_review_to_merge"].append(elapsed(ready, merged))
    return {
        "repository": repo["nameWithOwner"], "base": base,
        "merged_prs_by_creation_desc": [pr["number"] for pr in rows],
        **{name: summarize(samples) for name, samples in metrics.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--repo", metavar="OWNER/REPO")
    source.add_argument("--input", type=Path, help="replay a saved --raw response")
    parser.add_argument("--base", default="main")
    parser.add_argument("--limit", type=int, default=30, help="PRs to fetch (1–100)")
    parser.add_argument("--raw", action="store_true", help="print the original GraphQL response")
    args = parser.parse_args()
    if args.repo is not None and (args.repo.count("/") != 1 or not all(args.repo.split("/"))):
        parser.error("expected OWNER/REPO")
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")
    try:
        data = (json.loads(args.input.read_bytes()) if args.input
                else fetch(args.repo, args.base, args.limit))
        summary = report(data, args.base)
    except (OSError, subprocess.CalledProcessError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(data if args.raw else summary, indent=2))


if __name__ == "__main__":
    main()
