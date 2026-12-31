"""Higher Algebra statement and proof reviews at pinned first-parent revisions."""
import csv
import io
import json
import subprocess
import tarfile
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import NamedTuple

from htt_chart import JST, render, resolution_percent
from shared_books import progress_line

BOOK = Path(__file__).resolve().parents[1] / "external/higher-algebra"
REPO = "https://github.com/higher-category-formalization/higher-algebra"
CATALOG = "catalog/items.csv"
ALT = "Higher Algebra statement reviews and verified Lean proofs over time"


class Counts(NamedTuple):
    verified: int
    reviewed: int
    total: int


class Revision(NamedTuple):
    instant: datetime
    sha: str
    chapters: dict[str, Counts]

    @property
    def totals(self):
        return Counts(*map(sum, zip(*self.chapters.values())))


def chapter_counts(catalog, records):
    refs = [row["ref"] for row in csv.DictReader(catalog)]
    remaining = set(refs)
    if not refs or not all(refs) or len(remaining) != len(refs):
        raise ValueError("Empty or duplicate HA catalog references")
    # Use catalog order and keep items without metadata in every denominator.
    totals = Counter(ref.split(".", 1)[0] for ref in refs)
    reviewed, verified = Counter(), Counter()
    for record in records:
        ref, state = record["ref"], record["state"]
        if ref not in remaining or state not in ("unstarted", "draft", "reviewed", "linked", "verified"):
            raise ValueError(f"Unknown or duplicate HA reference or invalid state: {ref} ({state})")
        remaining.remove(ref)
        chapter = ref.split(".", 1)[0]
        reviewed[chapter] += state in ("reviewed", "linked", "verified")
        verified[chapter] += state == "verified"
    return {key: Counts(verified[key], reviewed[key], n) for key, n in totals.items()}


def history(pin):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(BOOK), *args])

    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        raise SystemExit("Fetch full higher-algebra history before generating progress")
    log = git("log", "--first-parent", "--format=%ct %H", pin, "--", CATALOG, "metadata/*.json")
    rows = []
    for line in reversed(log.decode().splitlines()):
        stamp, sha = line.split()
        data = git("archive", sha, CATALOG, "metadata")
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
            catalog = archive.extractfile(CATALOG).read().decode().splitlines(True)
            records = (json.load(archive.extractfile(item)) for item in archive
                       if item.isfile() and item.name.endswith(".json"))
            rows.append(Revision(datetime.fromtimestamp(int(stamp), JST), sha, chapter_counts(catalog, records)))
    if not rows:
        raise SystemExit("No HA catalog history found")
    return rows


def chapter_row(key, counts):
    label = f"Chapter {key}" if key.isdigit() else f"Appendix {key}"
    if key == "0":
        label = "Introduction"
    verified, reviewed, total = counts
    return (
        f"| {label} | **{resolution_percent(reviewed, total)} reviewed** · {reviewed:,} / {total:,}"
        f"<br>**{resolution_percent(verified, total)} verified** · {verified:,} / {total:,} |"
    )


def dashboard(pin):
    revisions = history(pin)
    rows = [(rev.instant, *rev.totals) for rev in revisions]
    _, verified, reviewed, total = rows[-1]
    peak = max(r / n for _, _, r, n in rows)
    ceiling = next(cap for cap in (.15, .25, .5, 1) if peak <= cap)
    chart = render(rows, title="Higher Algebra in Lean", ceiling=ceiling, highlight_lower=True,
                   labels=("Verified", "Reviewed"), denominator="catalog items",
                   caption="Catalog and item metadata revisions by commit time")
    catalog = f"{REPO}/blob/{pin}/{CATALOG}"
    heading = ("HA statement review", reviewed, total, "items reviewed")
    proof = f"**{resolution_percent(verified, total)}** · {verified:,} / {total:,} verified"
    table_row = f"| [Higher Algebra]({catalog}) | {proof} |"
    lines = [
        "## Higher Algebra in Lean", "",
        progress_line(*heading, bar=True), "",
        f"**Lean proof coverage** — {proof}", "",
        f"![{ALT}](ha.svg)", "",
        f"[HA catalog at `{pin[:7]}`]({catalog}) · [Item metadata]({REPO}/tree/{pin}/metadata) · "
        f"[Review criteria]({REPO}/blob/{pin}/docs/reviews.md)", "",
        "Reviewed includes `reviewed`, `linked` and `verified`. Only `verified` counts toward proof coverage. "
        "Both percentages use the full catalog, including remarks and entries without metadata.", "",
    ]
    if len(revisions) > 1:
        previous = revisions[-2]
        old = previous.totals
        changes = [(reviewed - old.reviewed, "reviewed"), (verified - old.verified, "verified"),
                   (total - old.total, "catalog items")]
        delta = " · ".join(f"{diff:+,} {label}" for diff, label in changes if diff)
        lines += [
            f"[Change since the previous catalog or metadata revision `{previous.sha[:7]}`]"
            f"({REPO}/compare/{previous.sha}...{pin}) — {delta or 'counts unchanged'}", "",
        ]
    lines += [
        '<a id="ha-by-chapter"></a>', "",
        "<details>", "<summary>HA progress by chapter and appendix</summary>", "",
        "| Scope | Progress |", "| --- | --- |",
        *(chapter_row(key, counts) for key, counts in revisions[-1].chapters.items()),
        "", "</details>", "",
    ]
    return lines, chart, progress_line(*heading), table_row
