"""Ledger revisions from the Hub pin's first-parent history."""
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone
from typing import NamedTuple
from xml.sax.saxutils import escape

JST = timezone(timedelta(hours=9))


class ResolutionPoint(NamedTuple):
    instant: datetime
    proved: int
    covered: int
    total: int
    refuted: int
    excluded: int

    @property
    def resolved(self):
        return self.covered + self.refuted + self.excluded


def resolution_percent(resolved, total):
    if resolved == total:
        return "100%"
    # Keep partial results below 100% even when they round up at one decimal place.
    return f"{min(resolved / total, 0.999):.1%}"


def revision_counts(git, revision, ledger):
    """Read item outcomes from each ledger revision in first-parent order."""
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit(f"Fetch full submodule history for {ledger} with git fetch --unshallow")
    log = git("log", "--first-parent", "--format=%ct %H", revision, "--", ledger)
    rows = []
    # Keep first-parent order for commits sharing a timestamp.
    for line in reversed(log.splitlines()):
        stamp, sha = line.split()
        instant = datetime.fromtimestamp(int(stamp), JST)
        data = git("show", f"{sha}:{ledger}")
        counts = Counter(row["status"] for row in csv.DictReader(data.splitlines(True)))
        total = sum(counts.values())
        if not total:
            raise SystemExit(f"Empty {ledger} at {sha}")
        rows.append(ResolutionPoint(instant, counts["proved"], counts["proved"] + counts["reused"],
                                    total, counts["refuted"], counts["excluded"]))
    if not rows:
        raise SystemExit(f"No history found for {ledger}")
    return rows


def time_window(*histories):
    dates = [row[0].date() for history in histories for row in history]
    start = datetime.combine(min(dates), datetime.min.time(), JST)
    return start, (max(dates) - min(dates)).days + 1


def chart_frame(rows, window, title, ceiling, denominator, caption):
    first, span = window or time_window(rows)
    last = first + timedelta(days=span - 1)
    def x(day):
        return 70 + 740 * (day - first) / timedelta(days=span)

    def y(value):
        return 336 - 220 * value / ceiling

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 410" role="img">',
        f'<title>{escape(title)} — share of {escape(denominator)}</title>',
        '<rect width="900" height="410" fill="white"/>',
        '<g font-family="sans-serif" font-size="15" fill="#52657a">',
        f'<text x="32" y="40" font-size="24" font-weight="bold" fill="#172943">{escape(title)}</text>',
        f'<text x="32" y="72">{first:%Y-%m-%d} – {last:%Y-%m-%d} · JST</text>',
        f'<text x="32" y="397">{escape(caption)}</text>',
    ]
    for i in range(6):
        level = y(i * ceiling / 5)
        svg.append(f'<path d="M70 {level} H810" stroke="#dfe6ef"/>')
        svg.append(f'<text x="60" y="{level+5}" text-anchor="end">{i*ceiling/5:.0%}</text>')
    # Thin labels by a whole-day stride as the history grows.
    stride = (span + 13) // 14
    grid_stride = 1 if span <= 90 else stride
    for i in range(0, span, grid_stride):
        boundary = first + timedelta(days=i)
        svg.append(f'<path d="M{x(boundary):.1f} 116 V336" stroke="#e6ebf1"/>')
    for i in range(0, span, stride):
        day = first + timedelta(days=i)
        center = day + timedelta(hours=12)
        svg.append(f'<text x="{x(center):.1f}" y="363" text-anchor="middle">{day:%m-%d}</text>')
    svg.append('<path d="M810 116 V336" stroke="#e6ebf1"/>')
    return svg, x, y


def render_resolution(rows, *, title="Higher Topos Theory ledger resolution", window=None, caption=None):
    # Keep the first real outcome and any subsequent revisions, including reversals.
    start = next((i for i, row in enumerate(rows) if row.resolved), None)
    plotted = sorted(rows[start or 0:], key=lambda row: row.instant)
    if caption is None:
        caption = ("Ledger revisions by commit time · Starts at the first resolved item"
                   if start is not None else "Ledger revisions by commit time")
    svg, x, y = chart_frame(plotted, window, title, 1, "ledger entries", caption)
    latest = rows[-1]
    blue, orange, gray = "#155bc4", "#a34410", "#52525b"
    dates = [x(row.instant) for row in plotted]

    def boundary(values):
        levels = [y(value) for value in values]
        points = [f"{dates[0]:.1f},{levels[0]:.1f}"]
        for idx in range(1, len(dates)):
            points.extend((f"{dates[idx]:.1f},{levels[idx - 1]:.1f}",
                           f"{dates[idx]:.1f},{levels[idx]:.1f}"))
        return points

    zero = boundary(0 for _ in plotted)
    refuted = boundary(row.refuted / row.total for row in plotted)
    outside = boundary((row.refuted + row.excluded) / row.total for row in plotted)
    resolved = boundary(row.resolved / row.total for row in plotted)
    svg.append(
        "<desc>The upper line shows the share of ledger entries marked proved, reused, refuted or excluded. "
        "Refutations and out-of-scope items form the bottom bands. "
        "The blue band shows Lean proof coverage. The space above the line shows open items.</desc>"
    )
    for lower, upper, fill in (
        (zero, refuted, "#ffdab7"),
        (refuted, outside, "#e4e4e7"),
        (outside, resolved, "#e8f1fd"),
    ):
        if lower != upper:
            svg.append(f'<polygon points="{" ".join(upper + lower[::-1])}" fill="{fill}"/>')
    has_exclusions = any(row.excluded for row in plotted)
    has_refutations = any(row.refuted for row in plotted)
    if has_exclusions:
        svg.append(f'<polyline points="{" ".join(outside)}" stroke="{gray}" stroke-width="1.5" fill="none"/>')
    if has_refutations:
        svg.append(f'<polyline points="{" ".join(refuted)}" stroke="{orange}" stroke-width="1.5" fill="none"/>')
    svg.append(f'<polyline points="{" ".join(resolved)}" stroke="{blue}" stroke-width="2" fill="none"/>')
    for row in plotted:
        svg.append(
            f'<circle cx="{x(row.instant):.1f}" cy="{y(row.resolved / row.total):.1f}" r="1.9" fill="{blue}"/>'
        )
    if has_refutations:
        svg.append(f'<text x="32" y="99" fill="{orange}">Refuted {latest.refuted / latest.total:.1%}</text>')
    if has_exclusions:
        svg.append(f'<text x="220" y="99" fill="{gray}">Out of scope {latest.excluded / latest.total:.1%}</text>')
    svg += [
        f'<path d="M490 66 h36" stroke="{blue}" stroke-width="2"/>',
        f'<text x="534" y="72" fill="{blue}">Ledger resolution</text>',
        f'<text x="490" y="99" fill="{blue}">Lean proof coverage {latest.covered / latest.total:.1%}</text>',
        f'<text x="822" y="{y(latest.resolved / latest.total) + 5:.1f}" fill="{blue}" font-weight="bold">'
        f'{resolution_percent(latest.resolved, latest.total)}</text>',
    ]
    return "\n".join(svg + ["</g></svg>", ""])


def render(rows, *, window=None, title="Higher Topos Theory in Lean", ceiling=1,
           labels=("Proved", "Proved + reused"), denominator="ledger entries", highlight_lower=False,
           caption="Each point marks a ledger revision at its commit time."):
    # Sort for plotting only. The last ledger revision determines the totals.
    latest = rows[-1]
    rows = sorted(rows, key=lambda row: row[0])
    shares = [(r[0], r[1] / r[3], r[2] / r[3]) for r in rows]
    blue, green = "#155bc4", "#08796f"
    svg, x, y = chart_frame(rows, window, title, ceiling, denominator, caption)
    upper = [f"{x(d):.1f},{y(t):.1f}" for d, _, t in shares]
    lower = [f"{x(d):.1f},{y(p):.1f}" for d, p, _ in shares]
    if highlight_lower:
        area = [f"{x(rows[0][0]):.1f},336", *lower, f"{x(rows[-1][0]):.1f},336"]
        fill = "#cce2ff"
        upper_style, lower_style = ("#737373", "2 5"), (blue, "none")
    else:
        area = upper + lower[::-1]
        fill = "#e8f1fd"
        upper_style, lower_style = (blue, "none"), (green, "8 5")
    svg.append(f'<polygon points="{" ".join(area)}" fill="{fill}"/>')
    for index, points, label, left, (color, dash) in [
        (2, upper, labels[1], 490, upper_style),
        (1, lower, labels[0], 716, lower_style),
    ]:
        svg.append(f'<g stroke="{color}" stroke-width="2" stroke-dasharray="{dash}" fill="none">')
        svg.append(f'<path d="M{left} 66 h36"/>')
        svg.append(f'<polyline points="{" ".join(points)}"/></g>')
        svg.append(f'<text x="{left+44}" y="72" fill="{color}">{escape(label)}</text>')
        for row in shares:
            svg.append(f'<circle cx="{x(row[0]):.1f}" cy="{y(row[index]):.1f}" r="1.9" fill="{color}"/>')
        value = latest[index] / latest[3]
        upper_label = min(y(latest[2] / latest[3]), 314)
        level = upper_label if index == 2 else max(y(value), upper_label + 20)
        percent = resolution_percent(latest[index], latest[3]) if highlight_lower else f"{value:.1%}"
        svg.append(f'<text x="822" y="{level+5:.1f}" fill="{color}" font-weight="bold">{percent}</text>')
    return "\n".join(svg + ["</g></svg>", ""])
