#!/usr/bin/env python3
"""Inventory refuted source items and existing repair evidence (Hub #4981).

Reproduces a historical snapshot from local clones at the revisions fixed in
REVISIONS. It does not follow the current Hub pin or fetch live Issues.
Repair evidence that no passage report names is read from the pinned records
in `source_corrections_evidence.json` and checked against the Book pin.

  python3 scripts/source_corrections.py --profile ../.github
  python3 scripts/source_corrections.py --profile ../.github --check

`--profile` is a clone of the organization `.github` repository. The Book and
the shared library default to the mounted `external/` checkouts. `--fetch`
downloads a recorded revision that a shallow clone lacks.

Every link between a ledger row, a passage report, a declaration and a
consumer is a textual candidate. A note, a name match or an unchanged file
grants no credit and classifies nothing. Each candidate needs inspection.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

from htt_ledger import ASSESSED, STATUSES
from lean_scan import IDENT as LEAN_NAME, lean_code

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "okf" / "generated" / "source-corrections.json"
OUT_MD = OUT_JSON.with_suffix(".md")
ORG = "higher-category-formalization"
BASE = f"https://github.com/{ORG}/"
HUB = BASE + "synthetic-and-analytic-higher-categories"

# Revisions checked. Update deliberately and rerun.
REVISIONS = {
    # external/higher-topos-theory as mounted at Hub main dc8810de.
    "book_pin": "3758c342b7a57b0163fe249608eb233c480373a1",
    # higher-topos-theory main on 2026-12-28 (UTC).
    "book_main": "3758c342b7a57b0163fe249608eb233c480373a1",
    # external/lean-formalizations as mounted at Hub main dc8810de.
    "shared": "fce34f26192e5876d556bd85dc94126464013ab6",
    # .github main on 2026-12-28 (UTC): passage reports and docs/corrections.js.
    "profile": "86504019cbb896f4d8b58cda075f644ea1c0445e",
}
EVIDENCE = Path(__file__).resolve().with_name("source_corrections_evidence.json")
EVIDENCE_ROLES = ("printed_statement", "refutation", "corrected_statement")

FIELDS = ["ref", "kind", "subsection", "pdf_page", "printed_page",
          "status", "lean_declarations", "notes"]
SHARED_STATUSES = ("proved", "reused", "refuted", "planned", "blocked")

# repo: book, shared or None. `ref` matches one numbered item of the ledger.
SOURCES = [
    {"id": "htt", "title": "Lurie, Higher Topos Theory",
     "repo": "book", "repo_name": "higher-topos-theory", "ledger": "docs/ledger.csv",
     "guide": "profile/finding/htt.md", "ref": r"[1-7A](?:\.\d+){3}"},
    {"id": "cisinski", "title": "Cisinski, Higher Categories and Homotopical Algebra",
     "repo": "shared", "repo_name": "lean-formalizations", "ledger": "docs/ledgers/cisinski.csv",
     "guide": "profile/finding/cisinski.md", "ref": r"\d+(?:\.\d+){2}"},
    {"id": "riehl-verity", "title": "Riehl and Verity, Elements of ∞-Category Theory",
     "repo": "shared", "repo_name": "lean-formalizations", "ledger": "docs/ledgers/rv.csv",
     "guide": "profile/finding/riehl-verity.md", "ref": r"(?:\d+|[A-F])\.\d+\.(?:\d+|[ivxl]+)"},
]
EXCLUSIONS = [
    ("profile/finding/lean-htt.md", "Implementation findings about the Lean Book, not about a printed source."),
    ("profile/finding/lean-shared.md", "Implementation findings about the shared Lean library."),
    ("profile/finding/lean-rzk-bridge.md", "Implementation findings about the Lean and Rzk bridge."),
    ("profile/finding/rzk-mrsk.md", "Implementation findings about Rzk libraries. Lane A is paused (#30)."),
    ("external/higher-algebra", "The catalog records statement reviews and verified proofs. "
                                "Passage reports are listed separately from these counts."),
    ("external/rzk-formalizations, external/rzk-shott", "Paused Rzk libraries (#30) carry no source ledger."),
    ("external/directed-type-theory, external/rzk-lean-core", "No printed-source ledger with item verdicts."),
]
# Categories already stated on the tracker. Everything else stays unclassified here.
RECORDED = {f"{HUB}/issues/4282": "proof-only erratum; statements unchanged (stated in #4978 and #4282)"}

LINK = re.compile(r"\[([^\]]*)\]\((https://[^)\s]+)\)")
ISSUE = re.compile(rf"{re.escape(BASE)}[\w.-]+/(?:issues|pull)/\d+")
NOTE_REF = re.compile(
    r"\b(?:(?P<book>Book(?: PR)?)|(?P<shared>Shared(?: PR)?)|(?P<hub>[Hh]ub(?: [Ii]ssue)?))\s*#(?P<n>\d+)")
NOTE_BARE = re.compile(r"(?<![\w/])#(\d+)\b")
LEAN_FILE = re.compile(r"(?<![\w/])(?:HigherToposTheory|Examples|tests)/(?:[\w-]+/)*[\w-]+\.lean\b")
IDENT = re.compile(r"[\w'!?\u0300-\u036f\u2070-\u209f]+")
# The Hub inventory pattern, extended to `public` declarations, instances and aliases.
DECL = re.compile(
    r"^[ \t]*(?:(?:@\[[^\]\n]*\]|public|private|protected|noncomputable|partial|unsafe|scoped|local|meta)[ \t]+)*"
    r"(?:def|theorem|lemma|structure|inductive|abbrev|class|opaque|instance|alias)\s+" + LEAN_NAME, re.M)


class Git:
    def __init__(self, path, fetch):
        self.path, self.fetch = Path(path), fetch

    def run(self, *args, data=None):
        return subprocess.run(["git", "-C", str(self.path), *args], input=data,
                              check=True, capture_output=True).stdout

    def need(self, sha):
        try:
            self.run("cat-file", "-e", sha + "^{commit}")
        except subprocess.CalledProcessError:
            if not self.fetch:
                sys.exit(f"{self.path}: revision {sha} is absent. Rerun with --fetch.")
            try:
                self.run("fetch", "--quiet", "--depth", "1", "origin", sha)
            except subprocess.CalledProcessError as error:
                sys.exit(f"{self.path}: cannot fetch {sha}: {error.stderr.decode().strip()}")
        return sha

    def text(self, sha, path):
        return self.run("cat-file", "blob", f"{sha}:{path}").decode("utf-8-sig")

    def date(self, sha):
        # Git versions differ on whether a zero offset is printed as Z or +00:00.
        stamp = self.run("log", "-1", "--format=%cI", sha).decode().strip()
        return stamp.removesuffix("+00:00") + "Z" if stamp.endswith("+00:00") else stamp

    def tree(self, sha, *paths):
        out = {}
        for entry in self.run("ls-tree", "-rz", sha, *paths).decode().split("\0")[:-1]:
            meta, path = entry.split("\t", 1)
            out[path] = meta.split()[2]
        return out

    def blobs(self, ids):
        """Yield the contents for object IDs in order."""
        data = self.run("cat-file", "--batch", data="".join(i + "\n" for i in ids).encode())
        pos = 0
        for _ in ids:
            end = data.index(b"\n", pos)
            size = int(data[pos:end].split()[2])
            yield data[end + 1:end + 1 + size].decode("utf-8", errors="replace")
            pos = end + 2 + size


def read_ledger(text, *, statuses=STATUSES):
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("Unexpected ledger columns")
    rows, line = {}, reader.line_num + 1
    for values in reader:
        row = dict(zip(FIELDS, values, strict=True))
        if row["ref"] in rows or row["status"] not in statuses:
            raise ValueError(f"Invalid or duplicate ledger entry at line {line}")
        rows[row["ref"]] = dict(row, line=line)
        line = reader.line_num + 1
    return rows


def plain(cell):
    return LINK.sub(r"\1", cell).strip()


def passages(location, ref, known):
    """Numbered items named in a passage title. Returns (matched, unknown).

    Expands `2.4.37–38` and `1.2.3.4, .6`. Skips equation labels in
    parentheses and items named only as a boundary (`before 1.2.3.4`).
    """
    title = plain(location.partition("<br>")[0])
    full = re.compile(rf"(?<![\w.(]){ref}(?!\w|\.\w)")
    end = re.compile(r"\s*[-–—]\s*\.?(\d+)(?!\w|\.\w)")
    more = re.compile(r"(?:\([a-z0-9,]+\))?\s*,\s*\.(\d+)(?!\w|\.\w)")
    found, unknown = [], []
    for match in full.finditer(title):
        if re.search(r"\b(?:before|after|between)\s+(?:\w+\.?\s+)?$", title[:match.start()], re.I):
            continue
        prefix, start = match[0].rsplit(".", 1)
        pos = match.end()
        while True:
            last = start
            bound = end.match(title, pos)
            if bound and start.isdigit() and 0 < int(bound[1]) - int(start) < 50:
                last, pos = bound[1], bound.end()
            numbers = range(int(start), int(last) + 1) if start.isdigit() else [start]
            for i in numbers:
                item = f"{prefix}.{i}"
                (found if item in known else unknown).append(item)
            suffix = more.match(title, pos)
            if not suffix:
                break
            start, pos = suffix[1], suffix.end()
    return sorted(set(found), key=found.index), sorted(set(unknown), key=unknown.index)


def report_only_guides(paths):
    """Follow the pinned profile's grouping for reports without item verdicts."""
    ha = "profile/finding/ha.md"
    if ha in paths:
        yield "ha", "Lurie, Higher Algebra", ha
        papers = "Papers and other books"
    else:
        papers = "Papers and other books (includes Higher Algebra passages)"
    yield "papers", papers, "profile/finding/papers.md"
    yield ("synthetic-category-theory", "Cisinski, Cnossen and Walde, Synthetic Category Theory",
           "profile/finding/synthetic-category-theory.md")


def read_guide(text, path, profile):
    """Rows of a generated reading guide: one preliminary report per Issue."""
    reports = []
    for line, raw in enumerate(text.splitlines(), 1):
        if not raw.startswith("| ["):
            continue
        cells = raw.strip().strip("|").split(" | ")
        if len(cells) != 5:
            raise ValueError(f"{path}:{line}: expected five cells")
        issue, location, summary, checks, credit = (c.strip() for c in cells)
        urls = ISSUE.findall(issue)
        if len(urls) != 1:
            raise ValueError(f"{path}:{line}: expected one Issue link")
        reports.append({
            "issue": urls[0], "automatic": "*Auto*" in issue,
            "guide": f"{BASE}.github/blob/{profile}/{path}?plain=1#L{line}",
            "passage": plain(location.partition("<br>")[0]),
            "edition": plain(location.partition("<br>")[2].replace("<br>", "; ")),
            "checks": plain(checks), "check_links": [u for _, u in LINK.findall(checks)],
            "checked_by": plain(credit),
            "linked_work": sorted(set(ISSUE.findall(summary))),
            "location": location,
        })
    declared = re.search(r"^(?:.*· )?(\d+) preliminary reports?\b", text, re.M)
    if not declared or int(declared[1]) != len(reports):
        raise ValueError(f"{path}: report count differs from its header")
    if len({r["issue"] for r in reports}) != len(reports):
        raise ValueError(f"{path}: duplicate Issue")
    return reports


def note_links(notes):
    """Issue and PR numbers a ledger note names. The repository is a guess for bare numbers."""
    out, seen = [], set()
    for m in NOTE_REF.finditer(notes):
        repo = ("higher-topos-theory/pull" if m["book"] else
                "lean-formalizations/pull" if m["shared"] else
                "synthetic-and-analytic-higher-categories/issues")
        seen.add(m.start("n") - 1)
        out.append(BASE + f"{repo}/{m['n']}")
    bare = sorted({int(m[1]) for m in NOTE_BARE.finditer(notes) if m.start() not in seen})
    return sorted(set(out), key=lambda u: (u.rsplit("/", 3)[1], int(u.rsplit("/", 1)[1]))), bare


def survey(profile_git, sha):
    """Anchors and baselines recorded by the organization site."""
    js = profile_git.text(sha, "docs/corrections.js")
    anchors = {ref: {"anchor": place, "blob": blob} for ref, place, blob in
               re.findall(r'^\s*"([^"]+)": \["([^"]+)", "([0-9a-f]{40})"\],?$', js, re.M)}
    audit = re.search(r'const audit = "([0-9a-f]{40})";', js)[1]
    chart = re.search(r'const baseline = "([0-9a-f]{40})";', profile_git.text(sha, "docs/ledger.js"))[1]
    reports = profile_git.text(sha, "scripts/source_reports.py")
    book = re.search(r'BOOK = "higher-topos-theory/([0-9a-f]{40})/docs"', reports)[1]
    shared = re.search(r'SHARED = "lean-formalizations/([0-9a-f]{40})/docs/ledgers"', reports)[1]
    return anchors, {"chart_baseline": chart, "report_coordinates": book, "correction_survey": audit}, shared


def read_evidence(text, rows, tree, decls):
    """Pinned repair records per item, checked against the ledger and the Book tree.

    Each record must name a refuted row, files present at the pin, and
    declarations that the row records and one of those files declares.
    """
    out = defaultdict(list)
    for record in json.loads(text)["records"]:
        ref = record["ref"]
        if record["source"] != "htt" or rows.get(ref, {}).get("status") != "refuted":
            raise ValueError(f"Evidence record {ref}: not a refuted HTT row at the pin")
        for key in ("work_unit", "erratum", "repair_pr", "integration_pr"):
            if not ISSUE.fullmatch(record[key]):
                raise ValueError(f"Evidence record {ref}: {key} is not an Issue or PR link")
        for key in ("repair_pr_head", "integration_commit"):
            if not re.fullmatch(r"[0-9a-f]{40}", record[key]):
                raise ValueError(f"Evidence record {ref}: {key} is not a full revision")
        missing = [p for p in record["files"] if p not in tree]
        if missing:
            raise ValueError(f"Evidence record {ref}: absent at the pin: {', '.join(missing)}")
        recorded = {n.strip() for n in rows[ref]["lean_declarations"].split("|")}
        entry = dict(record, declaration_files={})
        for role in EVIDENCE_ROLES:
            name = record[role]
            last = name.split(".")[-1]
            files = [p for p in record["files"] if any(n.split(".")[-1] == last for n in decls.get(p, ()))]
            if name not in recorded or len(files) != 1:
                raise ValueError(f"Evidence record {ref}: {name} is not on the row or not declared "
                                 "in exactly one listed file")
            entry["declaration_files"][name] = files[0]
        out[ref].append(entry)
    return out


def scan_book(book, sha):
    """Declarations per Lean file and identifier tokens per file at one revision."""
    tree = book.tree(sha, "HigherToposTheory", "Examples", "tests")
    paths = sorted(p for p in tree if p.endswith(".lean"))
    decls, tokens = {}, {}
    for path, text in zip(paths, book.blobs([tree[p] for p in paths])):
        code = lean_code(text)
        decls[path] = DECL.findall(code)
        tokens[path] = set(IDENT.findall(code))
    return tree, decls, tokens


def build(book, shared, profile, evidence_text=None):
    rev = REVISIONS
    if evidence_text is None:
        evidence_text = EVIDENCE.read_text(encoding="utf-8")
    for git, keys in ((book, ("book_pin", "book_main")), (shared, ("shared",)), (profile, ("profile",))):
        for key in keys:
            git.need(rev[key])
    anchors, baselines, shared_coordinates = survey(profile, rev["profile"])
    timeline = [*baselines.items(), ("book_pin", rev["book_pin"]), ("book_main", rev["book_main"])]
    gits = {"book": book, "shared": shared}
    result = {
        "generated_by": "scripts/source_corrections.py",
        "work_unit": f"{HUB}/issues/4981",
        "caveat": "Textual candidates only. No link here classifies a correction or grants credit.",
        "evidence_records": {"path": f"scripts/{EVIDENCE.name}",
                             "sha256": hashlib.sha256(evidence_text.encode()).hexdigest()},
        "revisions": {
            **{k: {"sha": v, "committed": gits["shared" if k == "shared" else "book"].date(v)
                   if k != "profile" else profile.date(v)} for k, v in rev.items()},
            **{k: {"sha": book.need(v), "committed": book.date(v)} for k, v in baselines.items()},
            "shared_report_coordinates": {"sha": shared_coordinates},
        },
        "sources": [], "exclusions": [{"path": p, "reason": r} for p, r in EXCLUSIONS],
    }

    # ---- HTT ledger history --------------------------------------------------
    ledgers = {name: read_ledger(book.text(sha, "docs/ledger.csv")) for name, sha in timeline}
    pin, main = ledgers["book_pin"], ledgers["book_main"]
    if any(l.keys() != pin.keys() for l in ledgers.values()):
        raise ValueError("HTT numbered population changed between revisions")
    history = []
    for i, (name, sha) in enumerate(timeline):
        refuted = {r for r, row in ledgers[name].items() if row["status"] == "refuted"}
        entry = {"revision": name, "sha": sha, "rows": len(ledgers[name]),
                 "counts": dict(sorted(Counter(r["status"] for r in ledgers[name].values()).items()))}
        if i:
            before = {r for r, row in ledgers[timeline[i - 1][0]].items() if row["status"] == "refuted"}
            entry["refuted_added"] = sorted(refuted - before, key=list(pin).index)
            entry["refuted_removed"] = {r: ledgers[name][r]["status"]
                                        for r in sorted(before - refuted, key=list(pin).index)}
        history.append(entry)

    tree, decls, tokens = scan_book(book, rev["book_pin"])
    homes = defaultdict(set)          # final name component -> declaring files
    for path, names in decls.items():
        for name in names:
            homes[name.split(".")[-1].strip("«»")].add(path)

    evidence = read_evidence(evidence_text, pin, tree, decls)

    refuted_ever = [r for r in pin if any(l[r]["status"] == "refuted" for l in ledgers.values())]
    cited_by = defaultdict(list)      # ref -> other rows whose notes cite it
    cite = re.compile(rf"(?<![\w.]){SOURCES[0]['ref']}(?!\w|\.\w)")
    shared_names = defaultdict(list)  # declaration -> rows recording it
    for ref, row in pin.items():
        for other in sorted(set(cite.findall(row["notes"])) - {ref}):
            cited_by[other].append(ref)
        for name in {n.strip() for n in row["lean_declarations"].split("|") if n.strip()}:
            shared_names[name].append(ref)

    def item(source, ref, row, sha, repo_name):
        names = list(dict.fromkeys(n.strip() for n in row["lean_declarations"].split("|") if n.strip()))
        links, bare = note_links(row["notes"])
        return {
            "source": source, "ref": ref, "kind": row["kind"], "subsection": row["subsection"],
            "printed_page": row["printed_page"], "status": row["status"],
            "ledger": f"{BASE}{repo_name}/blob/{sha}/{[s for s in SOURCES if s['id'] == source][0]['ledger']}"
                      f"?plain=1#L{row['line']}",
            "declarations": names,
            "notes_sha256": hashlib.sha256(row["notes"].encode()).hexdigest(),
            "note_links": links, "note_numbers_without_repository": bare,
            "reports": [],
        }

    htt_items = {}

    def htt_item(ref):
        if ref in htt_items:
            return htt_items[ref]
        row = pin[ref]
        entry = item("htt", ref, row, rev["book_pin"], "higher-topos-theory")
        entry["status_history"] = {name: ledgers[name][ref]["status"] for name, _ in timeline}
        entry["first_refuted_revision"] = next(
            (n for n, _ in timeline if ledgers[n][ref]["status"] == "refuted"), None)
        entry["source_identity_stable"] = all(
            l[ref][k] == row[k] for l in ledgers.values() for k in FIELDS[:5])
        audit = ledgers["correction_survey"][ref]
        entry["changed_since_correction_survey"] = [
            k for k in ("status", "lean_declarations", "notes") if audit[k] != row[k]]
        entry["changed_between_pin_and_main"] = [
            k for k in ("status", "lean_declarations", "notes") if main[ref][k] != row[k]]
        if not entry["first_refuted_revision"]:
            htt_items[ref] = entry
            return entry
        located, unlocated, ambiguous = {}, [], []
        for name in entry["declarations"]:
            files = sorted(homes.get(name.split(".")[-1].strip("«»"), ()))
            if len(files) == 1:
                located[name] = files[0]
            else:
                (ambiguous if files else unlocated).append(name)
        entry["declaration_files"] = located
        entry["declarations_not_found"] = unlocated
        entry["declarations_with_several_homes"] = ambiguous
        entry["note_files"] = {p: tree.get(p) for p in sorted(set(LEAN_FILE.findall(row["notes"])))}
        entry["recorded_evidence"] = evidence.get(ref, [])
        if ref in anchors:
            path = anchors[ref]["anchor"].split("#")[0]
            entry["correction_survey"] = dict(anchors[ref], state=(
                "absent" if path not in tree else
                "unchanged" if tree[path] == anchors[ref]["blob"] else "changed"))
        else:
            entry["correction_survey"] = None
        short = {n.split(".")[-1].strip("«»") for n in located}
        own = set(located.values())
        users = sorted(p for p, words in tokens.items() if p not in own and short & words)
        entry["consumers"] = {
            "ledger_rows_citing_item": cited_by.get(ref, []),
            "ledger_rows_sharing_declarations": sorted(
                {r for n in entry["declarations"] for r in shared_names[n]} - {ref}, key=list(pin).index),
            "lean_files_naming_declarations": users,
        }
        htt_items[ref] = entry
        return entry

    for ref in refuted_ever:
        htt_item(ref)

    # ---- Passage reports -----------------------------------------------------
    reports, by_source = [], {}
    for source in SOURCES:
        git = gits[source["repo"]]
        sha = rev["book_pin"] if source["repo"] == "book" else rev["shared"]
        rows = pin if source["id"] == "htt" else read_ledger(
            git.text(sha, source["ledger"]), statuses=SHARED_STATUSES)
        guide = read_guide(profile.text(rev["profile"], source["guide"]), source["guide"], rev["profile"])
        items = htt_items if source["id"] == "htt" else {}
        for report in guide:
            found, unknown = passages(report.pop("location"), source["ref"], rows)
            report.update(source=source["id"], refs=found, refs_not_in_ledger=unknown,
                          ledger_status={r: rows[r]["status"] for r in found})
            if report["issue"] in RECORDED:
                report["recorded_category"] = RECORDED[report["issue"]]
            for ref in found:
                entry = (htt_item(ref) if source["id"] == "htt" else items.setdefault(
                    ref, item(source["id"], ref, rows[ref], sha, source["repo_name"])))
                entry["reports"].append(report["issue"])
            reports.append(report)
        order = list(rows)
        by_source[source["id"]] = [items[r] for r in sorted(items, key=order.index)]
        result["sources"].append({
            "id": source["id"], "title": source["title"], "active": True,
            "ledger": f"{BASE}{source['repo_name']}/blob/{sha}/{source['ledger']}",
            "guide": f"{BASE}.github/blob/{rev['profile']}/{source['guide']}",
            "rows": len(rows),
            "counts": dict(sorted(Counter(r["status"] for r in rows.values()).items())),
            "reports": len(guide),
        })
    for slug, title, path in report_only_guides(profile.tree(rev["profile"], "profile/finding")):
        guide = read_guide(profile.text(rev["profile"], path), path, rev["profile"])
        for report in guide:
            report.pop("location")
            report.update(source=slug, refs=[], refs_not_in_ledger=[], ledger_status={})
            reports.append(report)
        result["sources"].append({"id": slug, "title": title, "active": True, "ledger": None,
                                  "guide": f"{BASE}.github/blob/{rev['profile']}/{path}",
                                  "rows": None, "counts": {}, "reports": len(guide)})

    # ---- Issues the organization lists outside the guides --------------------
    outside = []
    related = profile.text(rev["profile"], "profile/FINDINGS-ISSUES.md")
    for line, raw in enumerate(related.splitlines(), 1):
        cells = [c.strip() for c in raw.strip().strip("|").split(" | ")]
        if raw.startswith("## Source texts"):
            break
        if not raw.startswith("| [") or len(cells) != 5:
            continue
        refs, _ = passages(cells[2].strip("`"), SOURCES[0]["ref"], pin)
        outside.append({
            "issue": ISSUE.search(cells[0])[0], "topic": cells[1], "title": cells[2].strip("`"),
            "listing": f"{BASE}.github/blob/{rev['profile']}/profile/FINDINGS-ISSUES.md?plain=1#L{line}",
            "htt_refs_in_title": refs, "ledger_status": {r: pin[r]["status"] for r in refs},
        })

    htt = by_source["htt"]
    refuted = [e for e in htt if e["status"] == "refuted"]
    known_issue = {r["issue"] for r in reports} | {o["issue"] for o in outside}
    state = Counter((e["correction_survey"] or {}).get("state", "none") for e in refuted)
    result.update({
        "htt_ledger_history": history,
        "summary": {
            "htt_refuted_at_pin": len(refuted),
            "htt_refuted_at_main": sum(r["status"] == "refuted" for r in main.values()),
            "htt_refuted_with_report": sum(bool(e["reports"]) for e in refuted),
            "htt_refuted_with_recorded_evidence": sum(bool(e["recorded_evidence"]) for e in refuted),
            "htt_refuted_with_declarations": sum(bool(e["declarations"]) for e in refuted),
            "htt_refuted_changed_since_correction_survey": sum(
                bool(e["changed_since_correction_survey"]) for e in refuted),
            "htt_refuted_survey_anchor": dict(sorted(state.items())),
            "htt_reported_rows_not_refuted": dict(sorted(Counter(
                e["status"] for e in htt if e["status"] != "refuted" and e["reports"]).items())),
            "reports": dict(sorted(Counter(r["source"] for r in reports).items())),
            "reports_total": len(reports),
            "reports_checked": sum(r["checks"] != "—" for r in reports),
        },
        "unmatched": {
            "htt_refuted_without_report": [e["ref"] for e in refuted if not e["reports"]],
            "htt_refuted_without_report_or_recorded_evidence": [
                e["ref"] for e in refuted if not e["reports"] and not e["recorded_evidence"]],
            "htt_refuted_without_any_issue_link": [
                e["ref"] for e in refuted if not e["reports"] and not e["note_links"]],
            "htt_refuted_without_declarations": [e["ref"] for e in refuted if not e["declarations"]],
            "htt_refuted_without_survey_anchor": [e["ref"] for e in refuted if not e["correction_survey"]],
            "htt_survey_anchors_not_refuted": {
                r: pin[r]["status"] for r in anchors if r in pin and pin[r]["status"] != "refuted"},
            "htt_survey_anchors_unknown_ref": [r for r in anchors if r not in pin],
            "htt_formerly_refuted": {e["ref"]: e["status"] for e in htt if e["status"] != "refuted"
                                     and e["first_refuted_revision"]},
            "htt_declarations_not_found": {e["ref"]: e["declarations_not_found"] for e in refuted
                                           if e["declarations_not_found"]},
            "htt_note_links_without_report": {
                e["ref"]: [u for u in e["note_links"] if u not in known_issue and u not in e["reports"]]
                for e in refuted
                if any(u not in known_issue and u not in e["reports"] for u in e["note_links"])},
            "reports_without_ledger_item": [r["issue"] for r in reports
                                            if r["source"] in by_source and not r["refs"]],
            "reports_naming_items_absent_from_ledger": {
                r["issue"]: r["refs_not_in_ledger"] for r in reports if r["refs_not_in_ledger"]},
            "issues_outside_guides": dict(sorted(Counter(o["topic"] for o in outside).items())),
        },
        "multiple": {
            "items_with_several_reports": {f"{e['source']}:{e['ref']}": e["reports"]
                                           for es in by_source.values() for e in es if len(e["reports"]) > 1},
            "reports_covering_several_items": {r["issue"]: r["refs"] for r in reports if len(r["refs"]) > 1},
        },
        "items": by_source, "reports": reports, "issues_outside_guides": outside,
    })
    return result


def short(url):
    repo, kind, number = url.rsplit("/", 2)
    name = {"synthetic-and-analytic-higher-categories": "Hub", "higher-topos-theory": "Book",
            "lean-formalizations": "Shared"}.get(repo.rsplit("/", 1)[1], repo.rsplit("/", 1)[1])
    return f"[{name} #{number}]({url})"


def quantity(n, noun):
    return f"{n} {noun}" if n == 1 else f"{n} {noun}s"


def chapters(source, items):
    """The ledger lists items in source order, including lettered appendices."""
    title = {"htt": "HTT", "cisinski": "Cisinski", "riehl-verity": "Riehl–Verity"}[source]
    for key, group in groupby(items, key=lambda item: item["ref"].split(".", 1)[0]):
        section = "Chapter" if key.isdigit() else "Appendix"
        yield f"{title} · {section} {key}", list(group)


def markdown(data):
    rev, summary, unmatched = data["revisions"], data["summary"], data["unmatched"]
    names = {"book_pin": "Book at the Hub pin", "book_main": "Book main", "shared": "Shared library at the Hub pin",
             "profile": "Organization `.github` (passage reports, `corrections.js`)",
             "chart_baseline": "Book baseline of `.github` `docs/ledger.js`",
             "report_coordinates": "Book coordinates of `.github` `scripts/source_reports.py`",
             "correction_survey": "Book revision audited by `.github` `docs/corrections.js`",
             "shared_report_coordinates": "Shared coordinates of `.github` `scripts/source_reports.py`"}
    repos = {"shared": "lean-formalizations", "shared_report_coordinates": "lean-formalizations", "profile": ".github"}
    out = [
        "---", "type: generated-index", "title: Source correction inventory",
        "description: Refuted source items, passage reports and existing repair evidence at fixed revisions; "
        "candidates for classification under Hub #4978.",
        "tags:", "  - generated", "  - source-corrections", "---", "",
        "# Source correction inventory", "",
        "[Revisions](#revisions-checked) · [Sources](#sources) · [History](#changed-counts-in-the-htt-ledger) · "
        "[Refutations](#htt-rows-refuted-at-the-pin) · [Repairs](#recorded-repair-evidence) · "
        "[Other reports](#reported-items-outside-the-refuted-rows) · [Unmatched](#unmatched-records) · "
        "[Limits](#limits)", "",
        "Do **not** edit this page or [`source-corrections.json`](source-corrections.json) by hand. "
        "Regenerate both with a clone of the organization `.github` repository:", "",
        "```sh", "python3 scripts/source_corrections.py --profile ../.github --fetch", "```", "",
        f"Work unit [#4981]({HUB}/issues/4981), part of [#4978]({HUB}/issues/4978). "
        "The script reads committed files at the revisions below and no live Issue state. "
        f"Repair evidence that no passage report names comes from the pinned records in "
        f"[`{data['evidence_records']['path']}`](../../{data['evidence_records']['path']}). "
        "**Every link is a textual candidate.** A ledger note, a matching name or an unchanged file "
        "classifies nothing and grants no credit. The JSON file holds the full records, "
        "including declaration files, note links and candidate consumers.", "",
        "## Revisions checked", "",
    ]
    for key, label in names.items():
        sha = rev[key]["sha"]
        url = f"{BASE}{repos.get(key, 'higher-topos-theory')}/tree/{sha}"
        out.append(f"- {label} · [`{sha[:8]}`]({url}) · {rev[key].get('committed', '—')}")
    out += ["", "## Sources", ""]
    for s in data["sources"]:
        ledger = "no ledger"
        if s["ledger"]:
            ledger = f"[{s['rows']:,} ledger rows]({s['ledger']}) · {s['counts'].get('refuted', 0)} refuted"
        out.append(f"- [{s['title']}]({s['guide']}) · {ledger} · {quantity(s['reports'], 'passage report')}")
    out += ["", f"{summary['reports_total']} passage reports in total, {summary['reports_checked']} with a recorded check. "
            "Reports on sources without a ledger are listed in the JSON file and matched to nothing.", "",
            "### Exclusions", ""]
    out += [f"- `{e['path']}`: {e['reason']}" for e in data["exclusions"]]

    out += ["", "## Changed counts in the HTT ledger", ""]
    for h in data["htt_ledger_history"]:
        c = h["counts"]
        gone = ", ".join(f"{r} ({s})" for r, s in h.get("refuted_removed", {}).items()) or "—"
        counts = " · ".join(f"{c.get(status, 0)} {status}" for status in STATUSES
                            if status in ASSESSED or status == "planned" or c.get(status))
        out += [f"**{names[h['revision']]}** · `{h['sha'][:8]}`", "",
                f"- {counts}",
                f"- Newly refuted · {', '.join(h.get('refuted_added', [])) or '—'}",
                f"- No longer refuted · {gone}", ""]
    anchor = summary["htt_refuted_survey_anchor"]
    out += [f"At the pin {summary['htt_refuted_at_pin']} rows are refuted and at Book main "
            f"{summary['htt_refuted_at_main']}. {summary['htt_refuted_with_report']} have a passage report, "
            f"{summary['htt_refuted_with_recorded_evidence']} have recorded repair evidence, "
            f"{summary['htt_refuted_with_declarations']} record declarations and "
            f"{summary['htt_refuted_changed_since_correction_survey']} changed status, declarations or notes "
            "since the correction survey. Of the survey's proposed repair anchors for these rows, "
            f"{anchor.get('unchanged', 0)} cite an unchanged file, {anchor.get('changed', 0)} a changed file and "
            f"{anchor.get('absent', 0)} an absent file. {anchor.get('none', 0)} rows have no anchor.", "",
            "## HTT rows refuted at the pin", "",
            "Each item gives the earliest checked revision listing it as refuted. "
            "Declaration counts show the total recorded and the number found in exactly one Lean file. "
            "The survey checks the file cited by `corrections.js`. Consumer counts include other ledger rows "
            "citing the item or sharing a declaration and Lean files naming a located declaration."]
    since = {"chart_baseline": "by the baseline", "report_coordinates": "at the report coordinates",
             "correction_survey": "at the survey", "book_pin": "at the pin", "book_main": "on Book main"}
    refuted = (e for e in data["items"]["htt"] if e["status"] == "refuted")
    for chapter, items in chapters("htt", refuted):
        out += ["", "<details>", f"<summary>{chapter} · {len(items)} refuted</summary>", ""]
        for e in items:
            rows = (set(e["consumers"]["ledger_rows_citing_item"])
                    | set(e["consumers"]["ledger_rows_sharing_declarations"]))
            extra = [u for u in e["note_links"] if u not in e["reports"]]
            out += [
                f"**[{e['kind']} {e['ref']}]({e['ledger']})** · p. {e['printed_page']}"
                f" · Refuted {since[e['first_refuted_revision']]}", "",
                f"- Reports · {', '.join(short(u) for u in e['reports']) or '—'}",
                f"- Links in notes · {', '.join(short(u) for u in extra) or '—'}",
                f"- Declarations · {len(e['declarations'])} ({len(e['declaration_files'])} uniquely located)"
                f" · Survey · {(e['correction_survey'] or {}).get('state', '—')}",
                f"- Consumers · {quantity(len(rows), 'ledger row')} "
                f"· {quantity(len(e['consumers']['lean_files_naming_declarations']), 'Lean file')}",
                "",
            ]
        out.append("</details>")

    out += ["", "## Recorded repair evidence", "",
            "Refuted rows that no passage report names, with the repair recorded by hand in "
            f"`{data['evidence_records']['path']}`. Each file exists at the pin, and each declaration is "
            "recorded on the ledger row and declared in the linked file. The pull request heads and the "
            "integration commit are included for reference. The script does not verify them."]
    blob = f"{BASE}higher-topos-theory/blob/{rev['book_pin']['sha']}/"
    for e in data["items"]["htt"]:
        for r in e.get("recorded_evidence", ()):
            out += ["", f"**[HTT {e['ref']}]({e['ledger']})** · Work unit {short(r['work_unit'])}"
                    f" · Erratum {short(r['erratum'])}", "",
                    f"- Repair · {short(r['repair_pr'])} at `{r['repair_pr_head'][:8]}`",
                    f"- Integration · {short(r['integration_pr'])}, merged as `{r['integration_commit'][:8]}`"]
            for role in EVIDENCE_ROLES:
                label = role.replace("_", " ").capitalize()
                name = r[role].split(".", 1)[1]
                out.append(f"- **{label}** · [`{name}`]({blob}{r['declaration_files'][r[role]]})")

    out += ["", "## Reported items outside the refuted rows", "",
            "A passage report on a row with another status is a candidate for the proof-only or clarification "
            "categories of #4978. The printed verdict stays as recorded."]
    for source, items in data["items"].items():
        other = (e for e in items if e["status"] != "refuted")
        for chapter, group in chapters(source, other):
            out += ["", "<details>", f"<summary>{chapter} · {quantity(len(group), 'item')}</summary>", ""]
            for e in group:
                reports = ", ".join(short(u) for u in e["reports"]) or "— (formerly refuted)"
                out.append(f"- [{e['ref']}]({e['ledger']}) · {e['status']} · {reports}")
            out += ["", "</details>"]

    recorded = [r for r in data["reports"] if "recorded_category" in r]
    if recorded:
        out += ["", "### Categories already recorded on the tracker", ""]
        out += [f"- {short(r['issue'])} ({r['source']} {', '.join(r['refs'])}): {r['recorded_category']}."
                for r in recorded]

    def refs(values):
        return ", ".join(values) or "none"

    out += ["", "## Unmatched records", "",
            f"- Refuted HTT rows without a passage report: {refs(unmatched['htt_refuted_without_report'])}.",
            "- Refuted HTT rows with neither a passage report nor recorded repair evidence: "
            f"{refs(unmatched['htt_refuted_without_report_or_recorded_evidence'])}.",
            "- Refuted HTT rows with neither a report nor an Issue or PR link in the notes: "
            f"{refs(unmatched['htt_refuted_without_any_issue_link'])}.",
            f"- Refuted HTT rows without declarations: {refs(unmatched['htt_refuted_without_declarations'])}.",
            "- Refuted HTT rows without a survey anchor: "
            f"{refs(unmatched['htt_refuted_without_survey_anchor'])}.",
            "- Survey anchors on rows not refuted at the pin: "
            f"{refs([f'{r} ({s})' for r, s in unmatched['htt_survey_anchors_not_refuted'].items()])}.",
            "- Rows refuted at an earlier revision and not at the pin: "
            f"{refs([f'{r} ({s})' for r, s in unmatched['htt_formerly_refuted'].items()])}.",
            "- Refuted HTT rows recording a declaration name found in no Lean file at the pin: "
            f"{refs([f'{r} ({len(v)})' for r, v in unmatched['htt_declarations_not_found'].items()])}.",
            "- Refuted HTT rows whose notes link an Issue or PR absent from every guide: "
            f"{refs([f'{r} ({len(v)})' for r, v in unmatched['htt_note_links_without_report'].items()])}.",
            "- Reports on a ledger source that name no ledger item: "
            f"{refs([short(u) for u in unmatched['reports_without_ledger_item']])}.",
            "- Reports naming an item number absent from the ledger: "
            + refs([f"{short(u)} ({', '.join(v)})"
                    for u, v in unmatched["reports_naming_items_absent_from_ledger"].items()]) + ".",
            "- Issues that `.github` lists outside its guides: "
            + refs([f"{n} under {t}" for t, n in unmatched["issues_outside_guides"].items()])
            + " (see `issues_outside_guides` in the JSON file).",
            f"- Items with several reports: {len(data['multiple']['items_with_several_reports'])}. "
            f"Reports covering several items: {len(data['multiple']['reports_covering_several_items'])}.",
            "", "## Limits", "",
            "- Issue and PR state, labels and comments are not read. Follow the links for the live record.",
            "- A declaration is located by its final name component when exactly one Lean file declares it. "
            "A consumer file is one that contains that component as an identifier. Neither is a Lean check.",
            "- An unchanged survey file shows only that the cited text has not moved.",
            "- Passage matching reads the item numbers in a report title. Clause-level scope is left to #4982.", ""]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profile", required=True, type=Path, help="clone of the organization .github repository")
    parser.add_argument("--book", type=Path, default=ROOT / "external" / "higher-topos-theory")
    parser.add_argument("--shared", type=Path, default=ROOT / "external" / "lean-formalizations")
    parser.add_argument("--fetch", action="store_true", help="fetch recorded revisions missing from a clone")
    parser.add_argument("--check", action="store_true", help="fail if the committed output differs")
    args = parser.parse_args()
    data = build(Git(args.book, args.fetch), Git(args.shared, args.fetch), Git(args.profile, args.fetch))
    outputs = {OUT_JSON: json.dumps(data, indent=1, ensure_ascii=False) + "\n", OUT_MD: markdown(data)}
    if args.check:
        stale = [p.name for p, text in outputs.items()
                 if not p.is_file() or p.read_text(encoding="utf-8") != text]
        if stale:
            sys.exit("Stale: " + ", ".join(stale))
        pin = data["revisions"]["book_pin"]
        print(f"Source correction inventory matches the snapshot at Book {pin['sha'][:8]} ({pin['committed']}).")
        return
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
    s = data["summary"]
    print(f"{s['htt_refuted_at_pin']} refuted HTT rows, {s['reports_total']} passage reports "
          f"-> {OUT_JSON.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
