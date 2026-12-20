#!/usr/bin/env python3
# Copyright 2026 Chris Baldwin and contributors
#
# This file is part of the OHDSI Change Leaders Toolkit
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The build report of a region map: every step of the build, its status, and what is left to do.

Usage:
    python3 regional-map/tools/build_report.py REGION start
    python3 regional-map/tools/build_report.py REGION log STEP STATUS [--note TEXT] [--minutes N] [--todo TEXT]
                                                                       [--artifact URL]
    python3 regional-map/tools/build_report.py REGION [--out FILE] [--links]

`start` records when the build began (run it first). `log` records a step in REGION/research/build-log.json as the build goes (the steps of NEW-REGION-PROMPT.md:
A1 ... E18). STATUS is one of: complete, issues, needs-you, skipped, not-started. --note says what was done or
why it was skipped, --minutes how long it took, --todo adds an item to the to-do list (repeatable), --artifact
records the published map's link. Each entry gets the time it was logged.

The report gives two times: the wall-clock time, from `start` (or, without it, from the first logged step
minus its minutes) to the last logged step, and the time logged, the sum of every step's minutes. The time
logged is larger when agents ran in parallel; the wall-clock time is the real duration of the build.

Without `log`, it writes the report (default REGION/research/BUILD-REPORT.md) and prints a summary. For each step
it combines what the builder logged with what the files show: the region files, the publication searches and
loading report, the scorer, checks.py, the audit (audit.py) and the comparison with the full example
(parity.py). When the files contradict the log (logged complete, but the audit fails), the report says so and
the step gets "issues". The report ends with everything still to do, split into issues to fix, things that need
the map's owner, and skipped steps. The report and the log stay in the region folder, with the node's own files.
Python 3.8+ standard library only.
"""
import argparse
import datetime as dt
import io
import json
import contextlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

STATUSES = {"complete": "Complete", "issues": "Issues to fix", "needs-you": "Needs you",
            "skipped": "Skipped", "not-started": "Not started"}
ORDER = ["issues", "needs-you", "not-started", "skipped", "complete"]
# The steps of regional-map/NEW-REGION-PROMPT.md, in order.
STEPS = [
    ("A1", "A. Set up", "Region folder from the full example"),
    ("A2", "A. Set up", "region.json, sectors, menu and research.json"),
    ("A3", "A. Set up", "Logo in the centre"),
    ("B4", "B. Research", "Source equivalents (SOURCE-EQUIVALENTS.md)"),
    ("B5", "B. Research", "Research briefs: networks, organisations, databases, contacts, open to join"),
    ("B6", "B. Research", "Status rule applied"),
    ("B7", "B. Research", "Umbrella bodies and memberships"),
    ("C8", "C. Publications", "Collect publication leads"),
    ("C9", "C. Publications", "Check papers and load them"),
    ("C10", "C. Publications", "Confidence scores and Sources section"),
    ("D11", "D. Texts, checks, audit", "Key findings, suggestions and checks.py"),
    ("D12", "D. Texts, checks, audit", "Build"),
    ("D13", "D. Texts, checks, audit", "Feedback sheet built and linked"),
    ("D14", "D. Texts, checks, audit", "Audit and browser check"),
    ("D15", "D. Texts, checks, audit", "Comparison with the full example"),
    ("E16", "E. Hand over", "Published as a private artifact"),
    ("E17", "E. Hand over", "Hand-over: sharing and open questions"),
    ("E18", "E. Hand over", "Build report (this file)"),
]
STEP_IDS = [s[0] for s in STEPS]


def jload(p, default=None):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def log_path(region):
    return Path(region) / "research" / "build-log.json"


def now():
    return dt.datetime.now().astimezone().replace(microsecond=0)


def new_log():
    return {"started": dt.date.today().isoformat(), "steps": {}, "todo": []}


def cmd_start(region):
    p = log_path(region)
    p.parent.mkdir(parents=True, exist_ok=True)
    log = jload(p, new_log())
    log["startedAt"] = now().isoformat()
    p.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Build started {log['startedAt']}")


def wall_clock(log):
    """(start, end) of the build from the log's times, or None when the log has none."""
    ats = [(dt.datetime.fromisoformat(e["at"]), e.get("minutes", 0)) for e in log.get("steps", {}).values() if e.get("at")]
    if not ats:
        return None
    end = max(a for a, _ in ats)
    if log.get("startedAt"):
        start = dt.datetime.fromisoformat(log["startedAt"])
    else:
        first, m = min(ats)
        start = first - dt.timedelta(minutes=m)
    return start, end


def hm(minutes):
    return f"{minutes // 60} h {minutes % 60} min" if minutes >= 60 else f"{minutes} min"


def cmd_log(region, step, status, note, minutes, todos, artifact):
    step = step.upper()
    if step not in STEP_IDS:
        sys.exit(f"unknown step {step!r}; use one of {', '.join(STEP_IDS)}")
    if status not in STATUSES:
        sys.exit(f"unknown status {status!r}; use one of {', '.join(STATUSES)}")
    p = log_path(region)
    p.parent.mkdir(parents=True, exist_ok=True)
    log = jload(p, new_log())
    e = log["steps"].setdefault(step, {})
    e.update({"status": status, "date": dt.date.today().isoformat(), "at": now().isoformat()})
    if note:
        e["note"] = note
    if minutes is not None:
        e["minutes"] = minutes
    for t in todos or []:
        if t not in log["todo"]:
            log["todo"].append(t)
    if artifact:
        log["artifact"] = artifact
    p.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{step} {STATUSES[status].lower()}" + (f": {note}" if note else ""))


class Step:
    def __init__(self, sid, part, title, logged):
        self.id, self.part, self.title = sid, part, title
        self.logged = logged or {}
        self.status = self.logged.get("status")
        self.found = []        # what the files show
        self.fix = []          # issues to fix
        self.you = []          # needs the map's owner
        self.later = []        # reminders for later (sharing), not to-dos for a first draft

    def auto(self, status, text=None):
        """Status from the files. An issue the files show always wins; otherwise the builder's log wins."""
        if text:
            self.found.append(text)
        if status == "issues":
            if self.logged.get("status") == "complete" and self.status != "issues":
                self.found.append("Logged as complete, but the files show issues.")
            self.status = "issues"
        elif self.status is None or (self.status == "not-started" and status != "not-started"):
            self.status = status


def quiet(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a, **k)


def evaluate(region, links):
    import audit
    import parity
    r = Path(region)
    log = jload(log_path(r), {"steps": {}, "todo": []})
    S = {sid: Step(sid, part, title, log["steps"].get(sid)) for sid, part, title in STEPS}
    cfg = jload(r / "region.json", {})
    data = jload(r / "data.json", {})
    research = jload(r / "research.json")
    orgs, inits, dbs = data.get("orgs", []), data.get("initiatives", []), data.get("databases", [])
    is_example = r.resolve() == (HERE.parent / "regions" / "_full-example").resolve()

    # A1: region folder
    missing = [f for f in ("region.json", "data.json", "sections.html", "intro.html", "footer.html", "undermap.html") if not (r / f).exists()]
    leftovers = [] if is_example else [f.name for f in r.glob("*.html") if re.search(r"Exampleland|invented data", f.read_text(encoding="utf-8"))]
    leftovers += [] if is_example else (["region.json"] if re.search(r"Exampleland|invented", json.dumps(cfg)) else [])
    if missing:
        S["A1"].auto("issues"); S["A1"].fix.append(f"Region files missing: {', '.join(missing)}.")
    elif leftovers:
        S["A1"].auto("issues"); S["A1"].fix.append(f"Example text still in {', '.join(sorted(set(leftovers)))}: replace it.")
    else:
        S["A1"].auto("complete", "All region files present.")
    # A2: settings
    a2 = S["A2"]
    if not research or not research.get("country"):
        a2.auto("issues"); a2.fix.append("research.json is missing or has no country: the publication search needs it.")
    for k in ("sectors", "nav", "changelog", "feedback"):
        if not cfg.get(k):
            a2.auto("issues"); a2.fix.append(f"region.json has no `{k}`.")
    a2.found.append(f"Set: {', '.join(k for k in ('title', 'byline', 'hub', 'sectors', 'nav', 'changelog', 'feedback') if cfg.get(k)) or 'nothing'}"
                    + ("; research.json present." if research else "."))
    if not a2.fix:
        a2.found.pop()
        a2.auto("complete", f"Title, byline, sectors ({len(set((cfg.get('sectors') or {}).get('map', {}).values()))}), "
                            f"menu ({len(cfg.get('nav', []))} entries), change log and research.json set.")
    # A3: logo
    hub = cfg.get("hub", {})
    if hub.get("logo"):
        S["A3"].auto("complete", f"Logo shown ({hub.get('logo')}), box {hub.get('logoBox')}, "
                                 f"opacity {hub.get('logoOpacity', 'default')}.")
        S["A3"].later.append("The logo owner's OK (not needed while the map is a private first draft).")
    else:
        S["A3"].auto("skipped", "No logo in the centre.")
    # B4: source equivalents
    se = r / "research" / "SOURCE-EQUIVALENTS.md"
    if se.exists():
        rows = [l for l in se.read_text(encoding="utf-8").splitlines() if l.startswith("|") and not re.match(r"\|\s*[-#:]", l)]
        empty = [l for l in rows[1:] if len(l.split("|")) > 5 and not l.split("|")[5].strip()]
        if empty:
            S["B4"].auto("issues", f"{len(rows) - 1 - len(empty)} of {len(rows) - 1} kinds of source have a national equivalent.")
            S["B4"].fix.append(f"{len(empty)} kinds of source have no national equivalent yet: fill them, or turn each into an open question.")
        else:
            S["B4"].auto("complete", f"{len(rows) - 1} kinds of source, each with a national equivalent.")
    else:
        S["B4"].auto("not-started" if not is_example else "skipped",
                     "No research/SOURCE-EQUIVALENTS.md." if not is_example else "Not needed for the example region.")
    # B5: research coverage
    b5 = S["B5"]
    if orgs:
        no_contact = [o["id"] for o in orgs if not o.get("contact")] + [i["id"] for i in inits if not i.get("contact")]
        no_open = [i["id"] for i in inits if not i.get("openTo")]
        unknown = sum(1 for i in inits if (i.get("openTo") or {}).get("v") == "unknown")
        no_src = sum(1 for o in orgs for g in o.get("factGrades", "") if g == "?")
        thin_db = [d["id"] for d in dbs if not all(d.get(k) for k in ("size", "cdm", "networks", "studies", "access"))]
        b5.auto("complete", f"{len(orgs)} organisations, {len(inits)} initiatives, {len(dbs)} databases; "
                            f"{unknown} initiative(s) with open-to-join unknown; {no_src} fact(s) without a source.")
        if no_contact:
            b5.auto("issues"); b5.fix.append(f"No public contact page for {len(no_contact)} item(s): {', '.join(no_contact[:8])}.")
        if no_open:
            b5.auto("issues"); b5.fix.append(f"No open-to-join status for {len(no_open)} initiative(s): {', '.join(no_open[:8])}.")
        if thin_db:
            b5.auto("issues"); b5.fix.append(f"Database details missing (size, CDM, networks, studies, access; write "
                                             f"\"Not found in public sources\" when not found): {', '.join(thin_db)}.")
    else:
        b5.auto("not-started", "No organisations yet.")
    # B6, B7 and later steps lean on the audit.
    rep, page = quiet(audit.run, str(r), None, links, None)
    by = {}
    for level, area, msg in rep.rows:
        by.setdefault(area, []).append((level, msg))
    status_rows = [m for lv, m in by.get("status", []) if lv != "ok"]
    if any(lv == "FAIL" for lv, _ in by.get("status", [])):
        S["B6"].auto("issues")
        S["B6"].fix += [m for lv, m in by["status"] if lv == "FAIL"]
    if status_rows and not S["B6"].fix:
        S["B6"].auto("complete", f"{len(status_rows)} status warning(s) left for early feedback (fine on a first draft).")
        S["B6"].found += [f"Warning: {m}" for m in status_rows[:10]]
    elif not status_rows:
        S["B6"].auto("complete", "Every organisation follows the status rule.")
    umb = [o for o in orgs if o.get("memberList") or any(o["id"] in [m.get("id") for m in x.get("memberOf", [])] for x in orgs)]
    if umb:
        S["B7"].auto("complete", f"{len(umb)} umbrella bod(ies) with {sum(len(o.get('memberOf', [])) for o in orgs)} sourced membership(s).")
        S["B7"].found += [f"Warning: {m}" for lv, m in by.get("data", []) if lv == "WARN" and "member" in m]
    else:
        S["B7"].auto("skipped", "No umbrella bodies on the map.")
    # C8: publication leads
    cands = sorted((r / "research").glob("PUBLICATIONS-CANDIDATES-*.json"))
    if cands:
        c = jload(cands[-1])
        if not isinstance(c, dict):   # older files: a plain list of candidates, no source status
            c = {"candidates": c, "sources": {}, "date": cands[-1].stem.rsplit("-", 3)[-3:] and "-".join(cands[-1].stem.split("-")[-3:])}
        failed = {k: v.get("error", "failed") for k, v in c.get("sources", {}).items() if not v.get("ok")}
        S["C8"].auto("issues" if failed else "complete",
                     f"{len(c.get('candidates', []))} leads on {c.get('date')}"
                     + ((" from " + ", ".join(f"{k} {v.get('count', 0)}" for k, v in c["sources"].items() if v.get("ok") and "count" in v))
                        if c.get("sources") else " (older file: which sources answered is not recorded)") + ".")
        for k, e in failed.items():
            S["C8"].fix.append(f"Source `{k}` failed ({e}): rerun collect_publications.py; 0 from it does not mean no papers.")
    else:
        S["C8"].auto("not-started", "No research/PUBLICATIONS-CANDIDATES-*.json.")
    # C9: checked and loaded
    pubs = (jload(r / "publications.json") or {}).get("papers", [])
    lr = r / "research" / "pubcheck" / "LOAD-REPORT.md"
    if pubs:
        S["C9"].auto("complete", f"{len(pubs)} papers in publications.json, {sum(1 for p in pubs if (p.get('links') or {}).get('dbs'))} with the region's data.")
        abstract = [p for p in pubs if p.get("read") == "abstract only"]
        if abstract:
            S["C9"].auto("issues"); S["C9"].fix.append(f"{len(abstract)} paper(s) read in the abstract only: recheck in the full text "
                                                       "(they can miss a national database).")
        if lr.exists():
            t = lr.read_text(encoding="utf-8")
            off = re.findall(r"^\| ([^|]+?) \| network or European database", t, flags=re.M) + re.findall(r"^\| ([^|]+?) \| national", t, flags=re.M)
            if off:
                S["C9"].you.append(f"Add as a database node, or note why not: {', '.join(off)} (used by included papers, not on the map).")
            unmatched = re.findall(r"^- (.+?) \(c\d+\)$", t.split("matched nothing", 1)[1], flags=re.M) if "matched nothing" in t else []
            if unmatched:
                S["C9"].found.append(f"Organisation names that matched nothing on the map: {', '.join(unmatched[:6])}.")
    elif cands:
        S["C9"].auto("not-started", "Leads collected, no publications.json yet.")
    else:
        S["C9"].auto("skipped" if S["C8"].status == "skipped" else "not-started", "No papers checked yet.")
    # C10: scores
    if (r / "sources-trust.json").exists():
        sc = subprocess.run([sys.executable, str(HERE / "score_items.py"), str(r), "--check"], capture_output=True, text=True)
        unscored = [i["id"] for i in inits if "score" not in (i.get("verify") or {})]
        if sc.returncode or unscored:
            S["C10"].auto("issues"); S["C10"].fix.append("Scores are out of date: run score_items.py, then rebuild.")
        else:
            S["C10"].auto("complete", f"Scores current; {sum(1 for i in inits if 'approved' in i.get('verify', {}))} of {len(inits)} "
                                      "initiatives at High confidence.")
    else:
        S["C10"].auto("not-started", "No sources-trust.json, so no scores.")
    # D11, D12: texts and build
    nums = by.get("numbers", [])
    if not (r / "checks.py").exists():
        S["D11"].auto("issues"); S["D11"].fix.append("No checks.py: the numbers in the texts are not checked against the data.")
    elif any(lv == "FAIL" for lv, _ in nums):
        S["D11"].auto("issues"); S["D11"].fix += [m for lv, m in nums if lv == "FAIL"]
    else:
        S["D11"].auto("complete", "Every number in the texts matches the data (checks.py).")
    if page:
        S["D12"].auto("complete", "The map builds.")
    else:
        S["D12"].auto("issues"); S["D12"].fix += [m for lv, m in by.get("data", []) if lv == "FAIL"] or ["The build stops."]
    # D13: feedback sheet
    fb = [m for lv, m in by.get("feedback", []) if lv != "ok"]
    if fb:
        no_link = sum(1 for m in fb if "no verify.sheet" in m)
        S["D13"].auto("issues" if any(lv == "FAIL" for lv, _ in by["feedback"]) or no_link else "complete")
        if no_link:
            S["D13"].fix.append(f"{no_link} item(s) have no row link: build and upload the sheet, then run feedback_sheet.py link.")
        S["D13"].fix += [m for lv, m in by["feedback"] if lv == "FAIL"]
        S["D13"].found += [m for lv, m in by["feedback"] if lv == "WARN" and "no verify.sheet" not in m]
    else:
        S["D13"].auto("complete", "Every organisation and initiative links to its own row; every tab linked.")
    # D14: audit
    fails = [f"{a}: {m}" for lv, a, m in rep.rows if lv == "FAIL"]
    warns = [f"{a}: {m}" for lv, a, m in rep.rows if lv == "WARN"]
    S["D14"].auto("issues" if fails else "complete",
                  f"Audit: {len(fails)} to fix, {len(warns)} to look at" + ("" if links else " (links not checked: run with --links)") + ".")
    S["D14"].fix += [f for f in fails if f not in sum((s.fix for s in S.values()), [])]
    if "browser" not in (S["D14"].logged.get("note") or "").lower():
        S["D14"].you.append("Browser check not logged: console errors, every view and Quick view, light and dark mode, "
                            "national letters from a local server.")
    # D15: parity
    ref = HERE.parent / "regions" / "_full-example"
    if not is_example:
        lines = parity.compare(str(r), str(ref))
        groups = {}
        for g, x in lines:
            if not x.startswith("on some items only"):
                groups.setdefault(g, []).append(x.replace("missing: ", ""))
        n = sum(len(v) for v in groups.values())
        S["D15"].auto("complete" if not n else "issues", f"{n} feature(s) of the full example missing.")
        for g, xs in groups.items():
            S["D15"].fix.append(f"Missing {g.lower()}: {', '.join(xs)}. Add them, or say why not in \"What this draft "
                                "does not show yet\".")
    else:
        S["D15"].auto("skipped", "This is the reference region.")
    # E16-E18 come from the log only.
    if log.get("artifact"):
        S["E16"].auto("complete", f"Artifact: {log['artifact']}")
    elif S["E16"].status is None:
        S["E16"].auto("not-started")
    qs = [i for i in inits if i.get("open")] + cfg.get("extraQuestions", [])
    S["E17"].later.append("Share the feedback sheet with each reviewer (edit access) and the map (Share button on the "
                          "artifact page on claude.ai), by hand.")
    if qs:
        S["E17"].you.append(f"Answer or pass on {len(qs)} open question(s) for the regional contact "
                            "(the sheet's \"Answer open questions\" tab).")
    if S["E17"].status is None:
        S["E17"].auto("needs-you" if qs else "complete",
                      f"{len(qs)} open question(s) for the regional contact." if qs else "No open questions.")
    S["E18"].auto("complete", "Written by build_report.py.")
    for s in S.values():
        if s.status is None:
            s.status = "not-started"
        if s.status == "complete" and s.fix:
            s.status = "issues"
    return S, log, cfg, data, pubs


def write(region, S, log, cfg, data, pubs, out):
    r = Path(region)
    n = {k: sum(1 for s in S.values() if s.status == k) for k in STATUSES}
    mins = sum(s.logged.get("minutes", 0) for s in S.values())
    wc = wall_clock(log)
    times = ""
    if wc:
        times = (f" Wall-clock time: {hm(int((wc[1] - wc[0]).total_seconds() // 60))} "
                 f"({wc[0]:%-d %b %H:%M} to {wc[1]:%-d %b %H:%M}).")
    if mins:
        times += (f" Time logged per step: {hm(mins)}" + (" (adds up steps that ran in parallel, so it can be more than "
                  "the wall-clock time)" if wc else "") + ".")
    L = [f"# Build report: {cfg.get('title', r.name)}", "",
         f"Written {dt.date.today():%-d %b %Y} by `regional-map/tools/build_report.py` from the build log and the region "
         f"files. Region folder: `{r.name}`." + (f" Started {log['started']}." if log.get("started") else "")
         + times, "",
         "**Status:** " + ", ".join(f"{n[k]} {STATUSES[k].lower()}" for k in ORDER if n[k]) + ".", "",
         f"**On the map:** {len(data.get('orgs', []))} organisations, {len(data.get('initiatives', []))} initiatives, "
         f"{len(data.get('databases', []))} OMOP databases, {len(pubs)} papers"
         + (f", {len((jload(r / 'studies.json') or {}).get('studies', []))} studies" if (r / "studies.json").exists() else "") + ".", ""]
    if log.get("artifact"):
        L += [f"**Map:** {log['artifact']}", ""]
    L += ["## Still to do", ""]
    fix = [(s, x) for s in S.values() for x in s.fix]
    you = [(s, x) for s in S.values() for x in s.you] + [(None, t) for t in log.get("todo", [])]
    skipped = [s for s in S.values() if s.status == "skipped"]
    todo = [s for s in S.values() if s.status == "not-started"]
    L += ["### Issues to fix", ""] + ([f"- [ ] **{s.id}** {x}" for s, x in fix] or ["None."]) + [""]
    L += ["### Steps not done yet", ""] + ([f"- [ ] **{s.id}** {s.title}" + (f": {s.found[0]}" if s.found else "") for s in todo] or ["None."]) + [""]
    L += ["### Needs you", ""] + ([f"- [ ] " + (f"**{s.id}** " if s else "") + x for s, x in you] or ["None."]) + [""]
    later = [x for s in S.values() for x in s.later]
    L += ["### Before sharing beyond the map team", ""] + ([f"- {x}" for x in later] or ["Nothing."]) + [""]
    L += ["### Skipped", ""] + ([f"- **{s.id}** {s.title}: " + (s.logged.get("note") or "; ".join(s.found) or "no reason logged")
                                  for s in skipped] or ["None."]) + [""]
    L += ["## Steps", "", "| Step | Status | What was done and found | Time |", "|---|---|---|---|"]
    part = None
    for s in S.values():
        if s.part != part:
            L.append(f"| **{s.part}** | | | |")
            part = s.part
        what = " ".join(x for x in [s.logged.get("note")] + s.found if x).replace("|", "/") or "–"
        L.append(f"| {s.id} {s.title} | {STATUSES[s.status]} | {what} | "
                 + (f"{s.logged['minutes']} min" if s.logged.get("minutes") else "") + " |")
    L += ["", "Statuses: Complete; Issues to fix (the files show a problem); Needs you (a decision or an action only "
          "the map's owner can take); Skipped (left out on purpose, with the reason); Not started.", ""]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {out}")
    print("Status: " + ", ".join(f"{n[k]} {STATUSES[k].lower()}" for k in ORDER if n[k])
          + f". To do: {len(fix)} issue(s) to fix, {len(todo)} step(s) not done, {len(you)} item(s) for you.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("region")
    ap.add_argument("rest", nargs="*", help="log STEP STATUS")
    ap.add_argument("--note"); ap.add_argument("--minutes", type=int)
    ap.add_argument("--todo", action="append"); ap.add_argument("--artifact")
    ap.add_argument("--out", help="where to write the report (default REGION/research/BUILD-REPORT.md)")
    ap.add_argument("--links", action="store_true", help="let the audit check every link and DOI (needs the internet)")
    a = ap.parse_args()
    if a.rest == ["start"]:
        cmd_start(a.region)
        return
    if a.rest:
        if len(a.rest) != 3 or a.rest[0] != "log":
            sys.exit("use: build_report.py REGION start, or build_report.py REGION log STEP STATUS [--note ...]")
        cmd_log(a.region, a.rest[1], a.rest[2], a.note, a.minutes, a.todo, a.artifact)
        return
    S, log, cfg, data, pubs = evaluate(a.region, a.links)
    write(a.region, S, log, cfg, data, pubs, a.out or Path(a.region) / "research" / "BUILD-REPORT.md")


if __name__ == "__main__":
    main()
