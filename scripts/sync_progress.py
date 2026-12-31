#!/usr/bin/env python3
"""Render the Hub dashboard from project priorities and the mounted book revisions."""

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import ha_chart
import htt_chart
import shared_books
import issue_progress
from htt_ledger import OPEN_STATUSES, RESOLVED, STATUSES
from rzk_progress import rzk_evidence


ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "external" / "higher-topos-theory"
LEDGER = "docs/ledger.csv"
SCOPE = "docs/scope-decisions.csv"
OUT = ROOT / "okf" / "generated" / "progress.md"
SNAPSHOT = OUT.with_name("issue-progress.json")
README = ROOT / "README.md"
README_START = "<!-- formalization-progress:start -->"
README_END = "<!-- formalization-progress:end -->"

TRACKS = (
    "00-foundations-and-models",
    "01-infty-categories-basics",
    "02-fibrations-and-straightening",
    "03-presentability-and-htt",
    "04-higher-algebra",
    "05-rzk-core-and-cctt-semantics",
)

ACTIVE_PRIORITIES = """\
## Active priorities

See the [current project goals](../../README.md#current-project-goals). Machine-checked Lean results cover the stated scope. [Conditional comparisons](../blueprint/index.md#source-applicability) depend on extra premises or unresolved source matches. Paper-only claims await formalization.

**[Synthetic mathematics](../blueprint/synthetic-proof-transfer.md)**

- **Evidence** — State the construction, hypotheses and scope of each result
- **Next steps** — Select work by its independent mathematical purpose

**[Higher Algebra in Lean](#higher-algebra-in-lean)** (#29)

- **Evidence** — [Pinned HA catalog](https://github.com/higher-category-formalization/higher-algebra/tree/{ha}/catalog) · [Track 04 blueprint](../blueprint/04-higher-algebra.md)
- **Next steps** — Check [live ready units](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Atrack%3A04-ha+label%3Alane%3Alean+label%3Akind%3Awork-unit+label%3Astatus%3Aready), prerequisites and ownership before claiming.

**[Higher Topos Theory in Lean](#higher-topos-theory-in-lean)** (#580)

- **Evidence** — Book ledger, {ledger}
- **Next steps** — Reuse the foundational quasicategory and CSS library in [`lean-formalizations`](https://github.com/higher-category-formalization/lean-formalizations/tree/{lean})"""

DTT = "https://github.com/higher-category-formalization/directed-type-theory/tree"

PAUSED_TRACKS = """\
## Paused tracks

**Lane A · Synthetic Rzk** (`rzk-formalizations`, `rzk-shott`, #30) stays paused until a maintainer explicitly lifts or narrows the pause. Read-only audits (#1387) and minimal mRsk compiler examples remain in scope. Lean HTT (#580) continues.

See [current Track 05 goals](../blueprint/synthetic-proof-transfer.md) for scope. Earlier compatibility and implementation plans have expired. The [narrow pilot]({issues}/30#issuecomment-7747821431) for #1088 was retracted.

**Paper-level dependencies** vary by result. The [`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) draft at `e22dd61e` needs audit (#1834). Related work covers the erratum (#1833), non-tiny direct classifier (#1835), cubical `rar` comparison (#709) and archived powered locks (#1836). These carry no Lean completion credit and impose no blanket prerequisite for restarting Lane A."""

PAPER_TRACKS = """\
## Paper-level research tracks

These drafts are paper-only. Lean verification of their full claims remains open.

**[Phase III C1]({dtt}/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3)** · Revision `d63a8df` · Specification `8c97f8ab716bc372`

- Tracker #1587

**[`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny)** · Revision `e22dd61` · Specification `23b28d8e6b81d5cc`

- Audit #1834 → #1833, #1835, #709

**[`okf/algorithms/`]({dtt}/e29d3a2445c8544dc0c0e83cde4cfe0422611ade/okf/algorithms)** · Revision `e29d3a2` · Specification `6b5ad07df004fc34`

- Audit #1883 → #1740, #1741, #1751

**[`okf/transfer/`]({dtt}/7a0ae24627fe0f15a52fc45ab6db8d088fce571f/okf/transfer)** · Revision `7a0ae24` · Specification `416eeb2270439cfe`

- Audit #1883 → #1885, #1887, #1886, #1752, #1387

**[`okf/cat-universe/`]({dtt}/1aad1b5e5a3e143eae257990fb7673c70acecc49/okf/cat-universe)** · Revision `1aad1b5` · Specification `d0a4379b7c9c3d7f`

- Audit #1884 → #1888, #1889, #1890"""


# Each book view follows the stages in its Hub proposal. Evidence links for
# partial stages point to the pinned work summarized in the Blueprint.
BOOK_ROADMAPS = {
    "Cisinski — Higher Categories and Homotopical Algebra": (9, (
        ("CIS-1", "Ch. 3 · Joyal model structure, equivalences, joins and slices", "Partial", 1),
        ("CIS-2", "Ch. 4–5 · Finality, limits, fibrations and Yoneda", "Partial", 2),
        ("CIS-3", "Ch. 6 · Pointwise Kan extensions and limits", "Open", None),
        ("CIS-4", "Ch. 7 · Localization and calculus of fractions", "Partial", 1),
    )),
    "Riehl–Verity — Elements of ∞-Category Theory": (8, (
        ("RV-1", "∞-Cosmoi and homotopy 2-categories", "Partial", 0),
        ("RV-2", "Adjunctions, limits and comma constructions", "Partial", 0),
        ("RV-3", "Cartesian fibrations and model-independent Yoneda", "Open", None),
        ("RV-4", "Cosmological functors and the CSS–quasicategory comparison", "Partial", 0),
    )),
    "Lurie — Higher Algebra": (6, (
        ("HA-1", "Pointed and stable ∞-categories", "Partial", 4),
        ("HA-2", "∞-Operads and symmetric monoidal ∞-categories", "Partial", 4),
        ("HA-3", "Algebras, modules and monadicity", "Partial", 4),
        ("HA-4", "Presentable tensor products and Eₖ-algebras", "Partial", 4),
    )),
    "Clausen–Scholze — Condensed Mathematics": (7, (
        ("CM-1", "Condensed sets, anima and abelian groups", "Open", None),
        ("CM-2", "Solid modules", "Open", None),
        ("CM-3", "Analytic rings and gaseous modules", "Open", None),
    )),
    "Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories": (10, (
        ("MW-1", "Internal fibrations and straightening", "Partial", 2),
        ("MW-2", "Internal Yoneda, adjunctions and Kan extensions", "Partial", 3),
        ("MW-3", "Internal presentability and localizations", "Open", None),
        ("MW-4", "Interpretation in an ambient ∞-topos", "Open", None),
    )),
}


def book_roadmaps():
    lines = [
        "",
        "## Book and source roadmaps",
        "",
        "Partial stages have checked components or prerequisites. Stage counts are separate from "
        "[HA catalog progress](#higher-algebra-in-lean) and [HTT ledger progress](#higher-topos-theory-in-lean).",
        "",
    ]
    for title, (issue, stages) in BOOK_ROADMAPS.items():
        counts = Counter(status for _, _, status, _ in stages)
        lines.append(
            f"- [{title}]({issue_progress.URL}/{issue}) · {counts['Complete']}/{len(stages)} complete"
            f" · {counts['Partial']} partial"
        )

    lines += ["", "<details>", "<summary>Stage targets and Blueprint evidence</summary>"]
    for title, (_, stages) in BOOK_ROADMAPS.items():
        lines += ["", f"### {title}", ""]
        for stage, target, status, track in stages:
            evidence = f" · [Track {track:02}](../blueprint/{TRACKS[track]}.md)" if track is not None else ""
            lines.append(f"- **{stage}** · {target} · **{status}**{evidence}")
    return lines + ["", "</details>"]


def git_book(*args):
    return subprocess.check_output(["git", "-C", str(BOOK), *args], encoding="utf-8")


def hub_pins():
    tree = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "HEAD", "external/"], encoding="utf-8")
    pins = {}
    for entry in tree.splitlines():
        mode, _, sha, path = entry.split(maxsplit=3)
        if mode == "160000":
            pins[Path(path).name] = sha
    return pins


def resolved_count(counts):
    return sum(counts[status] for status in RESOLVED)


def scope_breakdown(rows, decisions):
    """Count open items once and count decisions on their clauses separately."""
    unresolved = {row["ref"] for row in rows if row["status"] in OPEN_STATUSES}
    scoped = set()
    kinds = Counter()
    for row in decisions:
        if row["edition"] == "April 2017" and row["ref"] in unresolved:
            scoped.add(row["ref"])
            kinds[row["decision"]] += 1
    return len(scoped), kinds


def scope_summary(counts, scoped, kinds, url):
    register = f"The [scope register]({url})"
    if not scoped:
        return register + " records decisions on individual clauses."
    remaining = sum(counts.values()) - resolved_count(counts)
    span = f"all {remaining:,}" if scoped == remaining else f"{scoped:,} of the {remaining:,}"
    return (
        f"{register} lists {sum(kinds.values()):,} clause decisions for {span} open items "
        f"({kinds['excluded']:,} clause exclusions · {kinds['deferred']:,} deferrals "
        f"· {kinds['external']:,} external inputs). Each decision applies to its specified clause."
    )


def chapter_row(key, counts):
    label = f"Chapter {key}" if key.isdigit() else f"Appendix {key}"
    done = counts["proved"] + counts["reused"]
    total = sum(counts.values())
    resolved = resolved_count(counts)
    return (
        f"| {label} | **{htt_chart.resolution_percent(resolved, total)} resolved** · {resolved:,} / {total:,}"
        f"<br>**{done / total:.1%} Lean proof coverage** · {done:,} / {total:,} |"
    )


def book_coverage(pin):
    if not (BOOK / ".git").exists():
        raise SystemExit("Initialize external/higher-topos-theory before generating progress.")
    revision = git_book("rev-parse", "HEAD").strip()
    if revision != pin:
        raise SystemExit("HTT checkout differs from Hub HEAD. Update the submodule before generating progress.")
    rows = list(csv.DictReader(git_book("show", f"{revision}:{LEDGER}").splitlines(keepends=True)))
    decisions = csv.DictReader(git_book("show", f"{revision}:{SCOPE}").splitlines(keepends=True))
    chapters = defaultdict(Counter)
    for row in rows:
        if row["status"] not in STATUSES:
            raise SystemExit(f"Unknown HTT ledger status at {row['ref']}: {row['status']!r}")
        chapters[row["ref"].split(".", 1)[0]][row["status"]] += 1
    if not chapters:
        raise SystemExit("The HTT source ledger has no entries.")
    return revision, chapters, *scope_breakdown(rows, decisions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-issues", action="store_true",
                        help="Refresh Hub work queues via gh api before rendering")
    args = parser.parse_args()
    pins = hub_pins()
    revision, chapters, scoped, kinds = book_coverage(pins.get("higher-topos-theory"))
    # Finish collecting and validating before touching the last verified output.
    snapshot = (issue_progress.collect() if args.refresh_issues else
                json.loads(SNAPSHOT.read_text(encoding="utf-8")))
    readme = README.read_bytes()
    start, end = README_START.encode(), README_END.encode()
    if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(end) < readme.index(start):
        raise SystemExit("README.md must contain one ordered pair of formalization progress markers.")
    before = readme[:readme.index(start) + len(start)]
    after = readme[readme.index(end):]
    newline = b"\r\n" if b"\r\n" in readme else b"\n"
    book_total = sum(chapters.values(), Counter())
    ledger_url = (
        "https://github.com/higher-category-formalization/higher-topos-theory/"
        f"blob/{revision}/{LEDGER}"
    )
    total = sum(book_total.values())
    covered = book_total["proved"] + book_total["reused"]
    history = htt_chart.revision_counts(git_book, revision, LEDGER)
    latest = history[-1]
    if latest[1:] != (book_total["proved"], covered, total, book_total["refuted"], book_total["excluded"]):
        raise SystemExit("Latest HTT history point differs from pinned ledger.")
    shared_lines, shared_charts, shared_rows, window = shared_books.dashboard(
        pins["lean-formalizations"], history)
    ha_lines, shared_charts["ha.svg"], ha_headline, ha_row = ha_chart.dashboard(pins["higher-algebra"])
    chart = htt_chart.render_resolution(history, window=window)
    pin = f"at [`{revision[:7]}`]({ledger_url})"
    page = "okf/generated/progress.md"
    counts = f"{latest.resolved:,} / {total:,} resolved · {covered:,} covered in Lean"
    headline = shared_books.resolution_line(latest, label="HTT ledger resolution")
    remaining = total - latest.resolved
    outcomes = f"**HTT items still open** — {remaining:,}"
    if book_total["planned"] < remaining:
        outcomes += " · " + " · ".join(f"{book_total[k]:,} {k}" for k in OPEN_STATUSES if book_total[k])
    notes = [
        "<details>", "<summary>How ledger resolution is counted</summary>", "",
        "Ledger resolution counts proved, reused, refuted and excluded items. "
        "An item is excluded when scope decisions cover all remaining work. "
        "Lean proof coverage counts proofs and reuse.", "",
    ]
    if latest.excluded:
        notes += [f"Out of scope — {latest.excluded:,} items.", ""]
    notes += [scope_summary(book_total, scoped, kinds, ledger_url.removesuffix(LEDGER) + SCOPE),
              "", "</details>", ""]
    chart_alt = "HTT ledger resolution over time with separate bands for Lean proof coverage and other resolved items"
    summary = [
        "",
        "",
        ha_headline,
        "",
        headline,
        "",
        "| Book | Lean proof coverage |",
        "| --- | --- |",
        ha_row,
        shared_books.coverage_row("Higher Topos Theory", ledger_url, latest),
        *shared_rows,
        "",
        f"[![{ha_chart.ALT}](okf/generated/ha.svg)]({page}#higher-algebra-in-lean)",
        "",
        f"[![{chart_alt}](okf/generated/htt.svg)]({page}#higher-topos-theory-in-lean)",
        "",
        outcomes,
        "",
        *notes,
        f"[HA by chapter]({page}#ha-by-chapter) · [HTT by chapter]({page}#htt-by-chapter) · "
        f"[Riehl–Verity and Cisinski]({page}#riehlverity-and-cisinski-in-lean)",
        "",
        "<details>",
        "<summary>Priorities and work queues</summary>",
        "",
        f"- [Active priorities]({page}#active-priorities) track machine-checked Lean results, "
        "conditional comparisons and paper-level drafts separately.",
        f"- [Higher Algebra in Lean]({page}#higher-algebra-in-lean) ({issue_progress.link(29)}) is active. "
        f"[New Rzk library work remains paused]({page}#paused-tracks) ({issue_progress.link(30)}).",
        f"- [Work queues]({page}#work-queues) · [Paper tracks]({page}#paper-level-research-tracks) · "
        f"[Rzk evidence]({page}#rzk-verification-evidence) · [Book roadmaps]({page}#book-and-source-roadmaps)",
        "",
        "</details>",
        "",
    ]
    lines = [
        "---",
        "type: progress-dashboard",
        "title: Formalization Progress",
        "description: Statement reviews, book ledger resolution, Lean proof coverage, project queues and verification evidence.",
        "---",
        "",
        "# Formalization Progress",
        "",
        "[Active priorities](#active-priorities) · [Paused tracks](#paused-tracks) · "
        "[Paper tracks](#paper-level-research-tracks) · [HA progress](#higher-algebra-in-lean) · "
        "[HTT progress](#higher-topos-theory-in-lean) · "
        "[Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · "
        "[Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)",
        "",
        issue_progress.linked(ACTIVE_PRIORITIES.format(
            ledger=f"{counts} {pin}", ha=pins["higher-algebra"], lean=pins["lean-formalizations"])),
        "",
        issue_progress.linked(PAUSED_TRACKS.format(issues=issue_progress.URL, dtt=DTT)),
        "",
        issue_progress.linked(PAPER_TRACKS.format(dtt=DTT)),
        "",
        *ha_lines,
        "## Higher Topos Theory in Lean",
        "",
        shared_books.resolution_line(latest, label="HTT ledger resolution", bar=True),
        "",
        # The published reader parses this proof-coverage fraction and the pinned ledger tally below.
        f"**Lean proof coverage** — **{covered / total:.1%}** ({covered:,} / {total:,})",
        "",
        f"![{chart_alt}](htt.svg)",
        "",
        outcomes,
        "",
        f"{book_total['proved']:,} proved · {book_total['reused']:,} reused · {book_total['refuted']:,} refuted"
        f" · [HTT ledger at `{revision[:7]}`]({ledger_url})",
        "",
        *notes,
        '<a id="htt-by-chapter"></a>',
        "",
        "<details>",
        "<summary>HTT progress by chapter and appendix</summary>",
        "",
        "Refuted items have a counterexample to at least one printed claim. "
        "Track work on corrected statements or remaining clauses in the corresponding Issues.",
        "",
        "| Scope | Progress |",
        "| --- | --- |",
        *(chapter_row(key, counts) for key, counts in chapters.items()),
    ]
    lines += ["", "</details>", ""]
    lines += shared_lines
    lines += issue_progress.render(snapshot)
    lines += rzk_evidence(pins)
    lines += book_roadmaps()
    lines += ["", "Regenerate offline with `python scripts/sync_progress.py`. "
              "Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.", ""]
    if args.refresh_issues:
        SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT.with_name("htt.svg").write_bytes(chart.encode("utf-8"))
    for filename, svg in shared_charts.items():
        OUT.with_name(filename).write_bytes(svg.encode("utf-8"))
    OUT.write_text("\n".join(lines), encoding="utf-8")
    README.write_bytes(before + newline.join(line.encode("utf-8") for line in summary) + after)


if __name__ == "__main__":
    main()
