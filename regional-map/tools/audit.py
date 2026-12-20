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

"""Audit a region map before every share and after every batch of changes.

Usage:
    python3 regional-map/tools/audit.py REGION [--page BUILT.html] [--links] [--sheet LIVE.xlsx]

Checks, each reported as ok, WARN or FAIL (exit 1 on any FAIL):
  data      the build's own checks, unique ids and labels, every referenced id exists
  status    the status rule (research/RESEARCH-PLAYBOOK.md): an organisation with an author on an included paper,
            or in a running or ended initiative, has known OMOP work; one in a planned initiative is at least
            planned; known OMOP work rests on an A or B source
  numbers   checks.py passes (every number in the texts), no fixed view counts that differ from the map's views
  dates     the newest date in the change log is not later than the byline's, and no text is dated after today
  feedback  every organisation and initiative links to its own sheet row; feedback.* tabs are set and distinct;
            "missing" links go to the Add something missing tab
  page      (--page) one <meta charset>, no duplicate ids, every #anchor and "Jump to" target exists,
            no {{...}} left unfilled
  links     (--links) HTTP status of every https link in the region files. DOIs are checked with the doi.org
            handle API (never cut at a bracket). Sites that block scripts are listed for a check in a browser.
  sheet     (--sheet, needs openpyxl) the live feedback sheet is in step with the map (feedback_sheet.py check)

What a script cannot check is printed at the end as a short browser checklist.
Python 3.8+ standard library only (except --sheet).
"""
import argparse
import datetime as dt
import html
import importlib.util
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import build  # noqa: E402  (the map builder: its checks and loaders)
from checkslib import views  # noqa: E402

# Sites that answer scripts with 403/429 or a challenge page although the page is fine: check them in a browser.
BOT_BLOCKED = ("linkedin.com", "sciencedirect.com", "onlinelibrary.wiley.com", "tandfonline.com", "academic.oup.com",
               "researchgate.net", "jamanetwork.com", "nejm.org", "thelancet.com", "bmj.com", "springer.com",
               "x.com", "twitter.com", "facebook.com")
SKIP = ("example.org", "example.com")
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
DATE = re.compile(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (20\d\d)\b")


class Report:
    def __init__(self):
        self.rows = []

    def add(self, level, area, msg):
        self.rows.append((level, area, msg))

    def ok(self, area, msg):
        self.add("ok", area, msg)

    def warn(self, area, msg):
        self.add("WARN", area, msg)

    def fail(self, area, msg):
        self.add("FAIL", area, msg)

    def print(self):
        for level, area, msg in self.rows:
            print(f"{level:4}  {area:8}  {msg}")
        f = sum(1 for r in self.rows if r[0] == "FAIL")
        w = sum(1 for r in self.rows if r[0] == "WARN")
        print(f"\n{f} to fix, {w} to look at, {len(self.rows) - f - w} fine.")
        return 1 if f else 0


def load(region):
    r = Path(region)
    cfg = json.loads((r / "region.json").read_text(encoding="utf-8"))
    data = json.loads((r / "data.json").read_text(encoding="utf-8"))
    pubs, perr = build.load_publications(r, data)
    studies, serr = build.load_studies(r, data, pubs)
    if pubs:
        data["publications"] = pubs
    if studies:
        data["studies"] = studies
    return r, cfg, data, perr + serr


def parse_date(m):
    return dt.date(int(m.group(3)), MONTHS[m.group(2).lower()[:3]], int(m.group(1)))


def check_data(rep, cfg, data, errs):
    errs = build.check(data, cfg) + errs
    for e in errs:
        rep.fail("data", e)
    for kind, xs in (("organisation", data["orgs"]), ("initiative", data["initiatives"]), ("database", data.get("databases", []))):
        seen = {}
        for x in xs:
            seen.setdefault(x["label"].strip().lower(), []).append(x["id"])
        for lab, ids in seen.items():
            if len(ids) > 1:
                rep.fail("data", f"{kind} label {lab!r} is used by {ids}: labels must be unique")
    orgs = {o["id"] for o in data["orgs"]}
    for o in data["orgs"]:
        for m in o.get("memberOf", []):
            if m.get("id") not in orgs:
                rep.fail("data", f"org {o['id']!r}: memberOf {m.get('id')!r} is not an organisation")
            if not (m.get("s") and m.get("g")):
                rep.warn("data", f"org {o['id']!r}: memberOf {m.get('id')!r} has no graded source (s, g)")
        ml = o.get("memberList")
        if ml and not ml.get("u"):
            rep.warn("data", f"org {o['id']!r}: memberList has no source link; leave out n (\"X of Y members\") when no source gives Y")
    if not errs:
        rep.ok("data", f"{len(data['orgs'])} organisations, {len(data['initiatives'])} initiatives, "
                       f"{len(data.get('databases', []))} databases, {len(data.get('publications', []))} papers, "
                       f"{len(data.get('studies', []))} studies; ids and references fine")


def check_status(rep, data):
    """The status rule, as written in research/RESEARCH-PLAYBOOK.md."""
    n0 = len(rep.rows)
    authors = {}
    for p in data.get("publications", []):
        for o in (p.get("links") or {}).get("orgs", []):
            authors.setdefault(o, []).append(p["id"])
    for o in data["orgs"]:
        st = o["status"]
        its = [i for i in data["initiatives"] if o["id"] in i.get("members", [])]
        if st in ("planned", "none") and o["id"] in authors:
            rep.fail("status", f"{o['id']!r} is {st!r} but has an author on included paper(s) {authors[o['id']][:3]}: should be 'active'")
        elif st == "none" and any(i.get("phase") in ("running", "ended") for i in its):
            rep.warn("status", f"{o['id']!r} is 'none' but takes part in {[i['id'] for i in its if i.get('phase') != 'planned']}: "
                               "'active' if the initiative's work uses OMOP")
        elif st == "none" and its:
            rep.warn("status", f"{o['id']!r} is 'none' but is named in planned initiative(s) {[i['id'] for i in its]}: should be 'planned'")
        if st == "active" and o.get("factGrades") and not set(o["factGrades"]) & {"A", "B"} and o["id"] not in authors:
            rep.warn("status", f"{o['id']!r} is 'active' but none of its facts has an A or B source")
    if len(rep.rows) == n0:
        rep.ok("status", "every organisation follows the status rule")


def check_numbers(rep, region, cfg, data, page_text):
    if (region / "checks.py").exists():
        page = None
        try:
            page = build_page(region)
        except SystemExit as e:
            rep.fail("numbers", f"the build stops: {e}")
        if page is not None:
            errs = build.run_checks(region, data, page)
            for e in errs:
                rep.fail("numbers", e)
            if not errs:
                rep.ok("numbers", "checks.py: every phrase is in the page")
    else:
        rep.warn("numbers", "no checks.py: numbers in the texts are not checked against the data")
    n = views(data)
    words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
    for m in re.finditer(r"\b(?:all|in all|the) (one|two|three|four|five|\d) (?:map )?views\b", page_text, flags=re.I):
        k = words.get(m.group(1).lower()) or int(m.group(1))
        if k != n:
            rep.fail("numbers", f"the text says {m.group(0)!r}, but the map has {n} views")


def build_page(region):
    import io
    import contextlib
    import tempfile
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        out = build.build(region, Path(d) / "page.html")
        return out.read_text(encoding="utf-8")


def region_texts(region):
    return {f.name: f.read_text(encoding="utf-8") for f in sorted(region.iterdir())
            if f.suffix in (".html", ".json") and f.is_file()}


def check_dates(rep, cfg):
    today = dt.date.today()
    by = DATE.findall(cfg.get("byline", "") or "") and max(parse_date(m) for m in DATE.finditer(cfg.get("byline", "")))
    cl = cfg.get("changelog")
    days = (cl.get("days") if isinstance(cl, dict) else cl) or []
    newest = None
    for d in days:
        m = DATE.search(d.get("date", ""))
        if m:
            newest = max(newest or parse_date(m), parse_date(m))
    if newest and by and newest > by:
        rep.warn("dates", f"the change log's newest day ({newest:%d %b %Y}) is after the byline's date ({by:%d %b %Y}): update the byline")
    for name, text in region_texts(Path(cfg["_dir"])).items():
        for m in DATE.finditer(text):
            if parse_date(m) > today:
                rep.warn("dates", f"{name}: {m.group(0)} is in the future")
    if not cl:
        rep.warn("dates", "no change log (region.json changelog): reviewers cannot see what moved")
    else:
        rep.ok("dates", f"change log with {len(days)} day(s)" + (f", newest {newest:%d %b %Y}" if newest else ""))


def check_feedback(rep, cfg, data):
    fb = cfg.get("feedback") or {}
    n0 = len(rep.rows)
    for k in ("initiativesSheet", "questionsSheet", "missingSheet"):
        if not fb.get(k):
            rep.warn("feedback", f"region.json feedback.{k} is not set")
    if data.get("databases") and not fb.get("databasesSheet"):
        rep.warn("feedback", "databases on the map but no feedback.databasesSheet")
    if data.get("publications") and not fb.get("publicationsSheet"):
        rep.warn("feedback", "papers on the map but no feedback.publicationsSheet")
    if data.get("studies") and not fb.get("studiesSheet"):
        rep.warn("feedback", "studies on the map but no feedback.studiesSheet")
    gid = lambda u: (re.search(r"gid=(\d+)", u or "") or [None, None])[1]
    if fb.get("missingSheet") and fb.get("organisationsSheet") and gid(fb["missingSheet"]) == gid(fb["organisationsSheet"]):
        rep.fail("feedback", "feedback.missingSheet opens the organisations tab: it should open \"Add something missing\"")
    tabs = {}
    for k, u in fb.items():
        if u and k not in ("sheet", "missingSheet", "reportLabel"):
            tabs.setdefault(gid(u), []).append(k)
    for g, ks in tabs.items():
        if g and len(ks) > 1:
            rep.fail("feedback", f"feedback keys {ks} all open the same tab (gid {g})")
    for kind, xs, key in (("initiative", data["initiatives"], "initiativesSheet"), ("organisation", data["orgs"], "organisationsSheet")):
        for n, x in enumerate(xs):
            u = (x.get("verify") or {}).get("sheet")
            if not u:
                if fb.get(key) or fb.get("initiativesSheet"):
                    rep.warn("feedback", f"{kind} {x['id']!r} has no verify.sheet row link (run feedback_sheet.py link)")
                continue
            m = re.search(r"range=[A-Z]+(\d+)", u)
            if not m or int(m.group(1)) != n + 2:
                rep.fail("feedback", f"{kind} {x['id']!r} links to row {m and m.group(1)}, but it is row {n + 2} of its tab: run feedback_sheet.py link")
            if fb.get(key) and gid(u) != gid(fb[key]):
                rep.fail("feedback", f"{kind} {x['id']!r} links to another tab than feedback.{key}")
    if len(rep.rows) == n0:
        rep.ok("feedback", "every organisation and initiative opens its own row; tabs set and distinct")


def check_page(rep, page):
    n0 = len(rep.rows)
    if len(re.findall(r"<meta charset=", page, flags=re.I)) != 1:
        rep.fail("page", "the page needs exactly one <meta charset>")
    body = re.sub(r"<script\b.*?</script>", "", page, flags=re.S)
    ids = re.findall(r'\bid="([^"]+)"', body)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        rep.fail("page", f"duplicate ids: {dup[:10]}")
    for a in sorted(set(re.findall(r'href="#([^"]+)"', body))):
        if a not in ids:
            rep.fail("page", f"link to #{a}, but no element has that id")
    cfg = json.loads(html.unescape(re.search(r'<script type="application/json" id="config">(.*?)</script>', page, flags=re.S).group(1)))
    for n in cfg.get("nav", []):
        if n["target"] not in ids:
            rep.fail("page", f"\"Jump to\" entry {n['label']!r} points to #{n['target']}, which is not on the page")
    left = re.findall(r"\{\{(?:[A-Z_]+|feedback\.\w+)\}\}", body)
    if left:
        rep.fail("page", f"unfilled placeholders: {sorted(set(left))[:5]}")
    if len(rep.rows) == n0:
        rep.ok("page", f"{len(ids)} ids, all unique; every anchor and menu entry has a target")


def urls_in(region):
    found = {}
    for name, text in region_texts(region).items():
        for u in re.findall(r'https://[^\s"\'<>\\]+', text):
            u = html.unescape(u).rstrip(".,;)")
            found.setdefault(u, set()).add(name)
    dois = set()
    for f in ("publications.json", "studies.json"):
        if (region / f).exists():
            for d in re.findall(r'"doi"\s*:\s*"([^"]+)"', (region / f).read_text(encoding="utf-8")):
                dois.add(d)
    for u in list(found):
        m = re.match(r"https://(?:dx\.)?doi\.org/(.+)$", u)
        if m:
            dois.add(urllib.parse.unquote(m.group(1)))  # the whole path: a DOI may hold brackets
            found.pop(u)
    return found, dois


def fetch_status(u, method="HEAD"):
    req = urllib.request.Request(u, method=method, headers={"User-Agent": "Mozilla/5.0 (map link check)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        if method == "HEAD" and e.code in (403, 405, 501):
            return fetch_status(u, "GET")
        return e.code
    except Exception as e:  # noqa: BLE001  (network errors are reported, not raised)
        return type(e).__name__


def check_links(rep, region):
    found, dois = urls_in(region)
    browser = []
    for u, where in sorted(found.items()):
        host = urllib.parse.urlparse(u).hostname or ""
        if any(host == s or host.endswith("." + s) for s in SKIP):
            continue
        if any(host == s or host.endswith("." + s) for s in BOT_BLOCKED):
            browser.append(u)
            continue
        st = fetch_status(u.split("#")[0])
        if st != 200 and not (isinstance(st, int) and 300 <= st < 400):
            (rep.warn if st in (403, 429) else rep.fail)("links", f"{st}  {u}  ({', '.join(sorted(where))})")
    for d in sorted(dois):
        if d.startswith("10.") is False:
            rep.fail("links", f"not a DOI: {d!r}")
            continue
        try:
            with urllib.request.urlopen(f"https://doi.org/api/handles/{urllib.parse.quote(d, safe='/')}", timeout=20) as r:
                code = json.load(r).get("responseCode")
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # noqa: BLE001
            code = type(e).__name__
        if code != 1:
            rep.fail("links", f"DOI {d} does not resolve (doi.org handle API: {code})")
    for u in browser:
        rep.warn("links", f"check in a browser (the site blocks scripts): {u}")
    rep.ok("links", f"{len(found)} links and {len(dois)} DOIs checked (example.org skipped)")


def check_sheet(rep, region, live):
    r = subprocess.run([sys.executable, str(HERE / "feedback_sheet.py"), "check", str(region), live], capture_output=True, text=True)
    (rep.ok if r.returncode == 0 else rep.fail)("sheet", (r.stdout.strip() or r.stderr.strip()).replace("\n", "; "))


BROWSER = """Browser checklist (a script can't do these):
  - open the page: no errors in the console; every view and every Quick view works; filters and search work
  - light and dark mode; the centre logo and name read well
  - serve it with `python3 -m http.server` and check that national letters show right
  - click a few "Report an error", "Answer" and tab links: each opens its own row or tab"""


def run(region, page=None, links=False, sheet=None):
    """Run every check; return the report and the built page (None when the build stops)."""
    rep = Report()
    region, cfg, data, errs = load(region)
    cfg["_dir"] = str(region)
    check_data(rep, cfg, data, errs)
    check_status(rep, data)
    if page is None and not errs:
        try:
            page = build_page(region)
        except SystemExit as e:
            rep.fail("data", f"the build stops: {e}")
    check_numbers(rep, region, cfg, data, build.page_text(page) if page else "")
    check_dates(rep, cfg)
    check_feedback(rep, cfg, data)
    if page:
        check_page(rep, page)
    if links:
        check_links(rep, region)
    if sheet:
        check_sheet(rep, region, sheet)
    return rep, page


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("region")
    ap.add_argument("--page", help="the built page to check (default: build one in a temporary folder)")
    ap.add_argument("--links", action="store_true", help="check every https link and DOI (needs the internet)")
    ap.add_argument("--sheet", help="the live feedback sheet, downloaded as .xlsx")
    a = ap.parse_args()
    rep, _ = run(a.region, Path(a.page).read_text(encoding="utf-8") if a.page else None, a.links, a.sheet)
    code = rep.print()
    print("\n" + BROWSER)
    sys.exit(code)

if __name__ == "__main__":
    main()
