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

"""Work out the confidence score of every item on a region map from its graded sources.

    python3 regional-map/tools/score_items.py REGION [--date "19 Dec 2026"] [--check]

Reads REGION/sources-trust.json: the grades with their values (A 95, B 85, C 70, D 60, E 50), the rules
{"extraPerSource": 3, "extraMax": 6, "extraGrades": ["A", "B", "C"], "confirmedBonus": 5, "cap": 98} and
"reviewed" ({source label: {"g": grade, "date": ...}}, grades people approved; they override the grade
in the data). And REGION/research.json: "officialSources" (source names graded A when a fact cites them)
and "nationalDomains" (a fact citing a page on such a domain is graded B). See collect_publications.py
for the whole research.json.

The score of an item: the value of its best source for the key claim, plus extraPerSource for each further
source of an extraGrades grade (at most extraMax), plus confirmedBonus when verify.level is "confirmed",
at most cap; then each adjustment {n, why} with its reason. A source marked "c": 1 is context: listed, not
counted. "High confidence" (an "approved" {date, score}): 95 or more, a grade A source for the key claim,
nothing marked to confirm. The date is kept while the score stays the same; it changes only when the
score changes or the item is newly approved.

What it scores and writes:
  initiatives    verify.basis [{s, g, u?, c?}] and verify.adjust [{n, why}] -> verify.score, scoreWhy,
                 approved, grade (data.json)
  organisations  each fact graded by the source it cites, in brackets at its end -> factGrades (a grade
                 set by hand stays where the rules find no source), verify.score, scoreWhy, approved;
                 3 off per fact without an A or B source (at most 15)
  databases      basis in data.json (or db-sources.json {id: [[source, grade], [source, grade, "context"]],
                 "adjust": {id: [{n, why}]}} if the region has one) -> basis, grade, score, scoreWhy, approved
  publications   publications.json, if present: the paper is grade A; 10 off when read in the abstract only
  studies        studies.json, if present: its papers and catalogue entries (A), its own repository,
                 protocol or results site (B); for a running or recruiting study a paper is only context
  sections.html  the part between <!-- SOURCES:START ... --> and <!-- SOURCES:END --> is rewritten (a
                 grade table and a score summary per view, counting the views the map has); hand-written
                 notes between <!-- SOURCES:NOTES --> and <!-- /SOURCES:NOTES --> inside it are kept.
                 Without the markers sections.html is not touched.
  source-urls.json  optional {source label: https link}, adds links to graded sources

Every file keeps its own JSON format (indent, ASCII escapes, final newline), and a file is written only
when its content changes, so a second run changes nothing. --check writes nothing and exits 1 when a run
would change a file.
"""
import argparse
import collections
import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regionio  # noqa: E402

MINUS = "−"
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
E = lambda s: html.escape(str(s), quote=True)  # noqa: E731

# Fact grading: generic source kinds. Country-specific names come from research.json.
RA = (r"cordis|\bpaper\b|papers|journal|\bdoi\b|lancet|\bbmj\b|jamia|jmir|\bbmc\b|catalogue|ehden\.eu|data partner list|"
      r"darwin-eu|darwin eu data partner|clinicaltrials|eu pas|deliverable|tender notice|\(ema\)|\bema\b|parliament|"
      r"government decision|award page|sme directory|official register")
RB = r"website|news|press release|poster|slides|abstract|symposium|showcase|forum|report|github|zenodo|arxiv|medrxiv|preprint"
RD = re.compile(r"\bblog|vacanc|job ad|webinar|linkedin|marketing", re.I)
RN = re.compile(r"node meeting|meeting of|\bcall\b|notes|tracker|feedback sheet", re.I)
RU = re.compile(r"undated list|internal list|data holders list", re.I)
GENERIC_TLDS = ["org", "eu", "com", "io", "net", "int"]


class Scorer:
    def __init__(self, R, today):
        self.R, self.today = R, today
        trust = json.loads((R / "sources-trust.json").read_text(encoding="utf-8"))
        self.trust = trust
        self.G = {g["id"]: g for g in trust["grades"]}
        self.rules = trust["rules"]
        self.REV = {k: v for k, v in trust.get("reviewed", {}).items() if not k.startswith("_")}
        up = R / "source-urls.json"
        self.URLS = {k: v for k, v in (json.loads(up.read_text(encoding="utf-8")) if up.exists() else {}).items()
                     if isinstance(v, str) and v.startswith("https://")}
        research = regionio.read_research(R) if (R / "research.json").exists() else {}
        if not research:
            print("note: no research.json, so no official source names or national domains are known", file=sys.stderr)
        tlds = GENERIC_TLDS + [d.lstrip(".").lower() for d in research.get("nationalDomains", [])]
        tld = "|".join(re.escape(t) for t in dict.fromkeys(tlds))
        self.domain_cite = re.compile(r"\bon ([\w.-]+\.(?:" + tld + r"))\b", re.I)
        official = [re.escape(s) for s in research.get("officialSources", []) if s.strip()]
        self.RO = re.compile("|".join(official), re.I) if official else None
        self.RA = re.compile(RA, re.I)
        self.RB = re.compile(RB + r"|\.(?:" + tld + r")\b", re.I)

    # ---- the shared score ----
    def mark(self, b):
        """Apply a reviewed grade (b.r = date) and a link from source-urls.json to one graded source."""
        b.pop("r", None)
        if b["s"] in self.REV:
            b["g"], b["r"] = self.REV[b["s"]]["g"], self.REV[b["s"]]["date"]
        if b["s"] in self.URLS:
            b["u"] = self.URLS[b["s"]]
        return b

    def score_basis(self, where, b, confirmed=False, adj=()):
        """Returns (sources, claim-first then by grade; parts of the sum; total; best claim grade)."""
        G, rules = self.G, self.rules
        bad = [s for s in b if s.get("g") not in G]
        if bad:
            raise SystemExit(f"{where}: unknown grade in {bad}")
        order = sorted(b, key=lambda s: (bool(s.get("c")), -G[s["g"]]["value"]))
        claim = [s for s in order if not s.get("c")]
        if not claim:
            raise SystemExit(f"{where}: only context sources, none for the key claim")
        best = G[claim[0]["g"]]["value"]
        more = sum(1 for s in claim[1:] if s["g"] in rules["extraGrades"])
        extra = min(rules["extraMax"], rules["extraPerSource"] * more)
        conf = rules["confirmedBonus"] if confirmed else 0
        raw = best + extra + conf
        base = min(rules["cap"], raw)
        total = max(5, min(rules["cap"], base + sum(a["n"] for a in adj)))
        parts = [f'{best} for the best source ({claim[0]["g"]})']
        if extra:
            parts.append(f"+{extra} for {more} more source" + ("s" if more > 1 else ""))
        if conf:
            parts.append(f"+{conf}: confirmed by someone involved")
        if raw > rules["cap"]:
            parts.append(f'capped at {rules["cap"]}')
        for a in adj:
            parts.append(("+" if a["n"] > 0 else MINUS) + f'{abs(a["n"])}: {a["why"]}')
        nctx = len(order) - len(claim)
        if nctx:
            parts.append(f"{nctx} context source" + ("s" if nctx > 1 else "") + " not counted")
        return order, parts, total, claim[0]["g"]

    def approve(self, x, total, grade, open_point=False):
        """High confidence: 95 or more, a grade A source for the key claim, nothing marked to confirm.
        Keeps the approval date while the score is unchanged."""
        if total >= 95 and grade == "A" and not open_point:
            old = x.get("approved") or {}
            date = old["date"] if old.get("date") and old.get("score") == total else self.today
            x["approved"] = {"date": date, "score": total}
        else:
            x.pop("approved", None)

    # ---- organisation facts ----
    def cites(self, f):
        out = re.findall(r"\(((?:[^()]|\([^()]*\))*)\)", f)
        out += self.domain_cite.findall(f)
        return out

    def grade_one(self, c):
        if re.search(r"abstract|poster", c, re.I):  # a conference abstract or poster is B, even in a journal
            return "B"
        if self.RO and self.RO.search(c):
            return "A"
        if self.RA.search(c):
            return "A"
        if RD.search(c):
            return "D"
        if self.RB.search(c):
            return "B"
        if RU.search(c):
            return "E"
        if RN.search(c):
            return "C"
        return None

    def grade_fact(self, f):
        gs = [g for g in (self.grade_one(p) for c in self.cites(f) for p in c.split(";")) if g]
        return min(gs, key="ABCDE".index) if gs else "?"

    def regrade(self, o):
        """Grade each fact; keep a grade set by hand (or earlier) where the rules find no source ('?')."""
        old_list = list(o.get("factGrades") or "")
        old = dict(zip(o.get("facts", []), old_list))
        new = [g if g != "?" or old.get(f, "?") == "?" else old[f] for f, g in ((f, self.grade_fact(f)) for f in o.get("facts", []))]
        return "".join(new) if isinstance(o.get("factGrades"), str) or "factGrades" not in o else new

    def org_score(self, o):
        v = o.setdefault("verify", {})
        gs = list(o.get("factGrades") or "")
        b = [{"s": f"fact {n + 1}", "g": g} for n, g in enumerate(gs) if g in self.G]
        if not b:
            for k in ("score", "scoreWhy", "approved"):
                v.pop(k, None)
            return None
        weak = sum(1 for g in gs if g not in ("A", "B"))
        adj = [{"n": -min(15, 3 * weak), "why": f"{weak} fact" + (" rests" if weak == 1 else "s rest")
                + " on a weak source or cite" + ("s" if weak == 1 else "") + " no source"}] if weak else []
        order, parts, total, grade = self.score_basis(o["id"], b, v.get("level") == "confirmed", adj)
        v["score"] = total
        v["scoreWhy"] = f"Score {total} = " + ", ".join(parts).replace("best source", "best fact").replace("more source", "more fact") + "."
        self.approve(v, total, grade, v.get("level") == "toconfirm")
        return total


def load(path):
    return regionio.read_json(path) if path.exists() else (None, None)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog="See the top of this file for what is scored and written.")
    ap.add_argument("region", type=Path, help="region folder (data.json, sources-trust.json, research.json)")
    ap.add_argument("--date", help="date for new approvals (default today), e.g. '19 Dec 2026' or 2026-12-19")
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a run would change a file")
    a = ap.parse_args(argv)
    R = a.region.resolve()
    today = regionio.fmt_date(regionio.parse_date(a.date) if a.date else None)
    S = Scorer(R, today)
    G, rules = S.G, S.rules

    data, dfmt = regionio.read_json(R / "data.json")
    regcfg = json.loads((R / "region.json").read_text(encoding="utf-8")) if (R / "region.json").exists() else {}
    warn = []

    # ---- initiatives ----
    rows = []
    for i in data["initiatives"]:
        v = i.setdefault("verify", {})
        if not v.get("basis"):
            warn.append(f"initiative {i['id']}: no verify.basis, no score")
            for k in ("score", "scoreWhy", "approved", "grade"):
                v.pop(k, None)
            continue
        b = [S.mark(x) for x in v["basis"]]
        order, parts, total, grade = S.score_basis(i["id"], b, v.get("level") == "confirmed", v.get("adjust", []))
        v["score"] = total
        v["scoreWhy"] = f"Score {total} = " + ", ".join(parts) + "."
        S.approve(v, total, order[0]["g"], v.get("level") == "toconfirm")
        v["grade"] = max(v["basis"], key=lambda s: G[s["g"]]["value"])["g"]
        rows.append((i, order, parts, total))

    # ---- organisations ----
    fcount = collections.Counter()
    for o in data["orgs"]:
        o["factGrades"] = S.regrade(o)
        S.org_score(o)
        fcount.update(list(o["factGrades"]))

    # ---- databases ----
    dsf = R / "db-sources.json"
    dbsrc = json.loads(dsf.read_text(encoding="utf-8")) if dsf.exists() else {}
    drows = []
    for x in data.get("databases", []):
        if x["id"] in dbsrc:
            entries = dbsrc[x["id"]]
            bad = [e for e in entries if e[2:] not in ([], ["context"])]
            if bad:
                raise SystemExit(f"db-sources.json {x['id']}: entries must be [source, grade] or [source, grade, 'context']: {bad}")
            b = [S.mark({"s": e[0], "g": e[1], **({"c": 1} if e[2:] == ["context"] else {})}) for e in entries]
            adj = dbsrc.get("adjust", {}).get(x["id"], [])
        elif x.get("basis"):
            b = [S.mark(s) for s in x["basis"]]
            adj = x.get("adjust", [])
        else:
            warn.append(f"database {x['id']}: no basis, no score")
            continue
        order, parts, total, grade = S.score_basis(x["id"], b, adj=adj)
        x["basis"], x["grade"], x["score"] = order, grade, total
        x["scoreWhy"] = f"Score {total} = " + ", ".join(parts) + "."
        S.approve(x, total, grade)
        drows.append((x, order, parts, total))

    outputs = [(R / "data.json", regionio.dumps(data, dfmt))]

    # ---- publications ----
    pj, pfmt = load(R / "publications.json")
    papers = (pj.get("papers", []) if isinstance(pj, dict) else pj) if pj is not None else None
    if papers is not None:
        for p in papers:
            lab = ", ".join(str(x) for x in (p.get("journal"), p.get("year")) if x) or "The paper"
            b = {"s": lab + (" (abstract read)" if p.get("read") == "abstract only" else " (full text read)"), "g": p.get("grade") or "A"}
            if p.get("doi"):
                b["u"] = "https://doi.org/" + p["doi"]
            elif str(p.get("url", "")).startswith("https://"):
                b["u"] = p["url"]
            adj = [{"n": -10, "why": "checked in the abstract only"}] if p.get("read") == "abstract only" else []
            order, parts, total, grade = S.score_basis(p["id"], [b], adj=adj)
            p["basis"], p["score"] = order, total
            p["scoreWhy"] = f"Score {total} = " + ", ".join(parts) + "."
            S.approve(p, total, grade)
        outputs.append((R / "publications.json", regionio.dumps(pj, pfmt)))
    pubs = {p["id"]: p for p in papers or []}

    # ---- studies ----
    sj, sfmt = load(R / "studies.json")
    studies = (sj.get("studies", []) if isinstance(sj, dict) else sj) if sj is not None else None
    URLLAB = {"catalogue": ("HMA-EMA catalogue entry", "A"), "repo": ("Study repository", "B"),
              "protocol": ("Study protocol", "B"), "results": ("Results site", "B"), "forum": ("OHDSI forum post", "C")}
    iso_today = regionio.parse_date(today).isoformat()
    if studies is not None:
        for x in studies:
            live = x.get("status") in ("running", "recruiting")
            paps = []
            for pid in x.get("papers") or []:
                p = pubs.get(pid, {})
                b = {"s": ", ".join(str(v) for v in (p.get("journal"), p.get("year")) if v) or pid, "g": "A"}
                if p.get("doi"):
                    b["u"] = "https://doi.org/" + p["doi"]
                paps.append(b)
            for doi in x.get("paperDois") or []:
                paps.append({"s": "Paper, DOI " + doi, "g": "A", "u": "https://doi.org/" + doi})
            own = [{"s": URLLAB[k][0], "g": URLLAB[k][1], "u": u} for k, u in (x.get("urls") or {}).items() if k in URLLAB]
            adj = []
            if live and own:
                for b in paps:
                    b["c"] = 1
            elif live and paps:
                adj.append({"n": -10, "why": "that it is still " + x["status"] + " is inferred from a protocol paper only"})
            if live and re.search(r"README badge", x.get("statusBasis") or ""):
                adj.append({"n": -5, "why": "its status rests on the badge in its repository’s README"})
            rec = x.get("recruiting") or {}
            dl = rec.get("until") or rec.get("deadline")
            if dl and re.match(r"\d{4}-\d{2}-\d{2}$", str(dl)) and str(dl) < iso_today:
                adj.append({"n": -10, "why": f"its call deadline ({dl}) has passed"})
            b = paps + own
            if not b:
                for k in ("score", "scoreWhy", "approved", "basis"):
                    x.pop(k, None)
                continue
            order, parts, total, grade = S.score_basis(x["id"], b, adj=adj)
            x["basis"], x["score"] = order, total
            x["scoreWhy"] = f"Score {total} = " + ", ".join(parts) + "."
            S.approve(x, total, grade)
        outputs.append((R / "studies.json", regionio.dumps(sj, sfmt)))

    # ---- the Sources section of sections.html ----
    sec_path = R / "sections.html"
    sec = sec_path.read_text(encoding="utf-8") if sec_path.exists() else ""
    m = re.search(r"([ \t]*)(<!-- SOURCES:START.*?-->)(.*?)([ \t]*<!-- SOURCES:END -->)", sec, re.S)
    if m:
        block = sources_block(S, data, rows, papers, studies, regcfg, fcount)
        notes = re.search(r"[ \t]*<!-- SOURCES:NOTES.*?<!-- /SOURCES:NOTES -->", m.group(3), re.S)
        if notes:
            k = next(n for n, line in enumerate(block) if 'class="sub" id="factsNote"' in line)
            block.insert(k + 1, notes.group(0))
        new_sec = sec[:m.start(3)] + "\n" + "\n".join(block) + "\n" + sec[m.end(3):]
        outputs.append((sec_path, new_sec))
    elif sec_path.exists():
        print("note: sections.html has no <!-- SOURCES:START --> / <!-- SOURCES:END --> markers; left as it is", file=sys.stderr)

    changed = []
    for path, text in outputs:
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != text:
            changed.append(path.name)
            if not a.check:
                regionio.write_text(path, text)
    for w in warn:
        print("  !", w, file=sys.stderr)
    print("initiative scores:", " ".join(f'{i["id"]}={t}' for i, _, _, t in rows))
    print("organisation scores:", dict(sorted(collections.Counter(o["verify"].get("score") for o in data["orgs"]).items(),
                                              key=lambda kv: (kv[0] is None, kv[0] or 0))))
    print("database scores:", " ".join(f'{x["id"]}={t}' for x, _, _, t in drows))
    if papers is not None:
        print("publication scores:", dict(sorted(collections.Counter(p["score"] for p in papers).items())))
    if studies is not None:
        print("study scores:", " ".join(f'{x["id"]}={x.get("score")}' for x in studies))
    print("fact grades:", dict(sorted(fcount.items())))
    if a.check:
        print("would change: " + (", ".join(changed) if changed else "nothing"))
        return 1 if changed else 0
    print("changed: " + (", ".join(changed) if changed else "nothing"))
    return 0


def sources_block(S, data, rows, papers, studies, regcfg, fcount):
    G, rules, trust = S.G, S.rules, S.trust
    hub = (regcfg.get("hub") or {}).get("label") or "this map"
    views = ["initiatives"] + (["databases"] if data.get("databases") else []) + \
            (["publications"] if papers is not None else []) + (["studies"] if studies is not None else [])
    where = f"in all {NUM.get(len(views), len(views))} views" if len(views) > 1 else "on the map"
    claims = (["for a database, that it is in OMOP at the level shown"] if "databases" in views else []) + \
             (["for a paper, its OMOP role and its link to the region"] if "publications" in views else []) + \
             (["for a study, its status"] if "studies" in views else [])
    claim_txt = f" (its key claim: {'; '.join(claims)})" if claims else " (its key claim)"
    counts = collections.Counter(s["g"] for _, order, _, _ in rows for s in order)
    gtag = lambda g: f'<span class="grade g{g}">{g}</span>'  # noqa: E731
    out = ['  <section class="box" id="sourcesSection">',
           "    <h2>Sources and how much we trust them</h2>",
           '    <style>.grade{display:inline-block;min-width:1.5em;padding:1px 5px;border-radius:4px;font-weight:700;font-size:12px;'
           'text-align:center;color:#fff}.gA{background:#2e7d4f}.gB{background:#3f6e9e}.gC{background:#1f3a52}.gD{background:#b26a00}'
           '.gE{background:#8a8f96}.srctable td{vertical-align:top}.srctable .chk{color:#2e7d4f;font-size:12px;font-weight:700;white-space:nowrap}</style>',
           f'    <p class="sub">Everything on the map, {where}, gets a confidence score worked out from its sources, so anyone can '
           f'check it. Each source gets a trust grade. The score counts only sources that back what the map says about the '
           f'item{claim_txt}; a source that only shows the item exists is listed as &ldquo;context&rdquo; and not counted. '
           f'The score starts from the best such source&rsquo;s value, adds {rules["extraPerSource"]} for each further one '
           f'(at most {rules["extraMax"]}) and {rules["confirmedBonus"]} if someone involved has confirmed the entry, and stops '
           f'at {rules["cap"]}. A known doubt then moves the score down, always with the reason shown. A score of 95 or more, '
           f'with a grade A source for the key claim and nothing left to confirm, is marked High confidence. Each side panel '
           f'on the map shows the sources and the sum.</p>',
           '    <div class="tablewrap"><table class="bctable srctable"><thead><tr><th scope="col">Grade</th><th scope="col">Value</th>'
           '<th scope="col">What counts</th><th scope="col">Sources of initiatives</th></tr></thead><tbody>']
    for g in trust["grades"]:
        out.append(f'      <tr><td>{gtag(g["id"])} {E(g["label"])}</td><td>{g["value"]}</td><td>{E(g["what"])}</td><td>{counts[g["id"]]}</td></tr>')
    out.append("    </tbody></table></div>")

    def summary(label, items, sc, hc, name, how):
        xs = [x for x in items if isinstance(sc(x), int)]
        low = sorted(xs, key=sc)[:3]
        short = lambda t: t if len(t) <= 50 else t[:50].rsplit(" ", 1)[0].rstrip(" :,-") + "…"  # noqa: E731
        lows = ", ".join(f"{E(short(name(x)))} ({sc(x)})" for x in low)
        return (f"      <tr><td>{label}</td><td>{E(how)}</td><td>{len(xs)} of {len(items)}</td>"
                f"<td>{sum(1 for x in xs if hc(x))}</td><td>{lows}</td></tr>")
    vv = lambda o: o.get("verify", {})  # noqa: E731
    out.append('    <div class="tablewrap"><table class="bctable srctable"><thead><tr><th scope="col">On the map</th>'
               '<th scope="col">What its score rests on</th><th scope="col">With a score</th><th scope="col">High confidence</th>'
               '<th scope="col">Lowest scores</th></tr></thead><tbody>')
    out.append(summary("Initiatives", data["initiatives"], lambda x: vv(x).get("score"), lambda x: "approved" in vv(x),
                       lambda x: x["label"], f"Its graded sources; confirmation by someone involved adds {rules['confirmedBonus']}."))
    out.append(summary("Organisations", data["orgs"], lambda x: vv(x).get("score"), lambda x: "approved" in vv(x), lambda x: x["label"],
                       "Its graded facts, each counted as a source; 3 off for each fact without a public source (at most 15). "
                       "No graded fact, no score."))
    if "databases" in views:
        out.append(summary("Databases", data["databases"], lambda x: x.get("score"), lambda x: "approved" in x, lambda x: x["label"],
                           "Sources that show it is in OMOP at the level shown."))
    if papers is not None:
        out.append(summary("Publications", papers, lambda x: x.get("score"), lambda x: "approved" in x, lambda x: x["title"],
                           "The paper itself (A); 10 off when only its abstract could be read."))
    if studies is not None:
        out.append(summary("Studies", studies, lambda x: x.get("score"), lambda x: "approved" in x, lambda x: x["title"],
                           "Sources for its status: papers and catalogue entries (A), its own repository, protocol or results site (B); "
                           "for a running or recruiting study a paper only gives context."))
    out.append("    </tbody></table></div>")
    out.append('    <details class="more">')
    out.append(f"      <summary>Every initiative, its graded sources and its score ({len(rows)})</summary>")
    out.append('      <div class="tablewrap"><table class="bctable srctable"><thead><tr><th scope="col">Initiative</th>'
               '<th scope="col">Sources and grades</th><th scope="col">How the score is made</th><th scope="col">Score</th></tr></thead><tbody>')
    for i, order, parts, total in sorted(rows, key=lambda r: (-r[3], r[0]["label"].lower())):
        srcs = "<br>".join(gtag(s["g"]) + " " + (f'<a href="{E(s["u"])}">{E(s["s"])}</a>' if s.get("u") else E(s["s"]))
                           + (f' <span class="chk" title="Grade reviewed by people, {E(s["r"])}">&#10003; grade checked</span>' if s.get("r") else "")
                           for s in order)
        out.append(f'        <tr><td>{E(i["label"])}</td><td>{srcs}</td><td>{E("; ".join(parts))}</td><td><b>{total}</b></td></tr>')
    out.append("      </tbody></table></div>")
    out.append("    </details>")
    nf = sum(fcount.values())
    pub = fcount.get("A", 0) + fcount.get("B", 0)
    def an(t):
        return ("an " if t[:1].lower() in "aeiou" else "a ") + t
    rest = [f"{fcount[g]} rest{'s' if fcount[g] == 1 else ''} on {an(G[g]['label'].lower())} ({g})"
            for g in ("C", "D", "E") if fcount.get(g) and g in G]
    if fcount.get("?"):
        rest.append(f"{fcount['?']} cite{'s' if fcount['?'] == 1 else ''} no source yet (?)")
    rest_txt = ""
    if rest:
        rest_txt = (", " + ", ".join(rest[:-1]) if len(rest) > 1 else "") + " and " + rest[-1]
    out.append(f'    <p class="sub" id="factsNote">Facts about organisations carry the same letters in their side panel. Of the {nf} facts, '
               f'{pub} cite a public source (A {fcount.get("A", 0)}, B {fcount.get("B", 0)}){rest_txt}. Those without a grade A or B '
               f'source are greyed: treat them as leads to check, not as facts. Initiatives with no public source carry a '
               f'&ldquo;No public source yet&rdquo; label.</p>')
    ssheet = (regcfg.get("feedback") or {}).get("sourcesSheet") or ""
    fb = "" if not ssheet else (f' Do you trust a source more or less than its grade says? <a class="fb-inline" href="{E(ssheet)}">'
                                 f'Score the sources in the feedback sheet &#8599;</a>: every source on the map has its own row, where you '
                                 f'can agree with its grade or suggest another. The map team reviews the scores and updates the grades.')
    if S.REV:
        fb += f" So far {len(S.REV)} source" + (" has" if len(S.REV) == 1 else "s have") + " a grade reviewed this way, marked &#10003; grade checked."
    nconf = sum(1 for x in data["initiatives"] + data["orgs"] if (x.get("verify") or {}).get("level") == "confirmed")
    conf = ("Nothing on this map has been confirmed by anyone involved yet, so no item gets the bonus for confirmation."
            if not nconf else f"{nconf} item" + (" has" if nconf == 1 else "s have") + " been confirmed by someone involved and get"
            + ("s" if nconf == 1 else "") + " the bonus for confirmation.")
    out.append(f'    <p class="sub">{E(hub)} sets the grades and their values in the map&rsquo;s sources-trust.json: published, '
               f'official sources need the least checking by people, so they count most; blogs count least. {conf}{fb}</p>')
    out.append("  </section>")
    return out


if __name__ == "__main__":
    sys.exit(main())
