"""Shared Lean coverage before and after introduction of the two ledgers."""
from datetime import datetime, timedelta
from pathlib import Path
import subprocess

from htt_chart import (
    JST, ResolutionPoint, render, render_resolution, resolution_percent, revision_counts, time_window,
)

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/higher-category-formalization/lean-formalizations"
BASE = "05b4a782f43c75a47ae8a27453577f41edb3960a"
INITIAL_LEDGERS = "397b8f85c52b2d047381093ccf0756bb42b52f7b"
# The first nine days predate the ledgers. Each pair is (proved, including reuse).
# Use the latest first appearance of the needed declarations on first-parent
# history, or the Mathlib pin date for existing Mathlib results. See Lean PR 807.
START = datetime(2026, 12, 10, 12, tzinfo=JST)
BASELINE = {
    "rv": ("Riehl–Verity", 1097, [(0, 27), (5, 44), (28, 78), (38, 89), (66, 117),
                                (66, 117), (72, 124), (72, 124), (72, 124)]),
    "cisinski": ("Cisinski", 848, [(0, 22), (0, 34), (0, 35), (0, 35), (0, 35),
                                 (0, 35), (1, 36), (2, 42), (2, 44)]),
}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT / "external/lean-formalizations"), *args],
                                   encoding="utf-8")


def history(book, pin):
    title, total, pairs = BASELINE[book]
    rows = [ResolutionPoint(START + timedelta(days=i), p, c, total, 0, 0)
            for i, (p, c) in enumerate(pairs)]
    ledger = f"docs/ledgers/{book}.csv"
    if not git("ls-tree", pin, "--", ledger).strip():
        # During rollout, never attribute the reconstruction to a later pin.
        if git("log", "-1", "--format=%H", pin, "--", ledger).strip():
            raise SystemExit(f"Missing shared ledger at {pin}: {ledger}")
        if git("merge-base", BASE, pin).strip() != BASE:
            raise SystemExit("Shared Lean pin predates the reconstructed coverage baseline")
        return title, rows, None
    actual = revision_counts(git, pin, ledger)
    return title, [row for row in rows if row[0].date() < actual[0][0].date()] + actual, ledger


def coverage_row(title, url, row):
    _, proved, covered, total = row[:4]
    return (f"| [{title}]({url}) | **{covered/total:.1%}** · {covered:,} / {total:,} covered"
            f"<br>{proved:,} proved in Lean · {covered-proved:,} reused |")


def progress_line(label, count, total, unit, *, bar=False):
    amount = f"**{resolution_percent(count, total)}** · {count:,} / {total:,} {unit}"
    if not bar:
        return f"**{label}** — {amount}"
    filled, remainder = divmod(160 * count // total, 8)
    partial = "▏▎▍▌▋▊▉"[remainder - 1] if remainder else ""
    meter = "█" * filled + partial + "░" * (20 - filled - len(partial))
    return f"**{label}** `{meter}` {amount}"


def resolution_line(row, *, label="Ledger resolution", bar=False):
    return progress_line(label, row.resolved, row.total, "items resolved", bar=bar)


def dashboard(pin, htt_history):
    table = []
    charts = {}
    books = [history(key, pin) for key in BASELINE]
    window = time_window(htt_history, *(rows for _, rows, _ in books))
    # Keep the two proof charts comparable as coverage grows.
    peak = max(row.covered / row.total for _, rows, _ in books for row in rows)
    ceiling = next(cap for cap in (.15, .25, .5, 1) if peak <= cap)
    caption = "Ledger revisions by commit time · Reconstructed days shown at noon JST"
    lines = ["## Riehl–Verity and Cisinski in Lean", "",
             "Each numbered item counts once per book. Partial results are excluded. "
             "The initial search may have missed reusable results.", ""]
    for key, (title, rows, ledger) in zip(BASELINE, books):
        latest = rows[-1]
        proved, covered, total = latest.proved, latest.covered, latest.total
        url = f"{REPO}/blob/{pin if ledger else INITIAL_LEDGERS}/docs/ledgers/{key}.csv"
        table.append(coverage_row(title, url, latest))
        name = f"{key}.svg"
        if any(row.refuted or row.excluded for row in rows):
            lines += [f"### {title}", "", resolution_line(latest, bar=True), "",
                      f"**Lean proof coverage** — **{covered/total:.1%}** ({covered:,} / {total:,})", "",
                      f"![{title} ledger resolution over time]({name})", ""]
            charts[name] = render_resolution(rows, title=f"{title} ledger resolution", window=window, caption=caption)
        else:
            lines += [f"![{title} source coverage in Lean]({name})", ""]
            charts[name] = render(rows, title=f"{title} in Lean", window=window, ceiling=ceiling, caption=caption)
        lines.append(f"[{title}]({url}) — {proved:,} proved · {covered-proved:,} reused / "
                     f"{total:,} ({covered/total:.2%})")
        lines.append("")
    lines += [f"[Baseline at `{BASE[:7]}`]({REPO}/tree/{BASE}) · "
              "[Ledger methodology and initial review](https://github.com/higher-category-formalization/lean-formalizations/pull/807)", "",
              "The December 10–18, 2026 baseline estimates when the required declarations became available. "
              "Mathlib reuse starts at the dependency pin. Reconstructed days are plotted at noon JST. "
              "Commit times replace these estimates "
              "from the first recorded ledger revision onward.", ""]
    return lines, charts, table, window
