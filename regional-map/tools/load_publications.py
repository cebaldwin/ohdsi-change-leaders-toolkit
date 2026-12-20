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

"""Turn checked paper batches into a region's publications.json.

    python3 regional-map/tools/load_publications.py REGION [--checked "19 Dec 2026"] [--dry-run]

Input: REGION/research/pubcheck/batch-*-out.json, written by the checkers (research/PAPER-CHECK-BRIEF.md).
Checkers record organisations, databases and initiatives by name, as written in the paper; this script
turns names into map ids with REGION/research/patterns.json:

    {"orgs":  [["Example University Medical Cent(re|er)", "exumc"], ["^Example University$", "exuni"]],
     "dbs":   [["^Example Registry$", "exregistry"]],
     "inits": {"Example Data Network": "exnet"},
     "drop":  {"c0007": "the organisation is only in the consortium list, not among the authors"},
     "extraInits": {"c0002": ["exnet"]}}

- orgs, dbs: [regular expression, map id] pairs, tried in order, first match wins (case-sensitive: start
  a pattern with (?i) to ignore case). A name that is itself a map id also matches.
- inits: initiative name (any case) to map id; a list of [regex, id] pairs works too.
- drop: candidate ids (cid) to leave out, with the reason (a reviewer's decision after the checks).
- extraInits: initiative ids to add to a paper whose text names the initiative in a way the checker missed.

A later batch file (higher number) replaces earlier records with the same cid, so rechecks are new batches.
A paper goes in when the checker included it and at least one organisation or database maps to the map.
Ids in patterns.json that are not in data.json stop the script (the build would refuse them anyway).

Writes:
  REGION/publications.json        newest first, then by title. The file's own JSON format (indent, ASCII
                                  escapes, final newline) is kept; a new file gets indent 1 and UTF-8 text.
                                  Scores written by score_items.py (basis, score, scoreWhy, approved) and
                                  author fields are carried over for papers that stay.
  research/pubcheck/EXCLUDED.md   every candidate left out, with the reason
  research/pubcheck/LOAD-REPORT.md  counts; "Databases to consider adding to the map" (databases a paper
                                  used that are not on the map, network and European ones included, each
                                  printed as a prompt "add <name> as a database node?"); papers read in the
                                  abstract only (to recheck); names that matched nothing.

Optional, from tools of your own: research/pubcheck/authors.json ({pmid: [[forename, lastname], ...]}) and
authors-orgs.json ({pmid: {org id: [author positions]}}) fill authors, authorKeys and orgAuthors.
Run score_items.py afterwards for the confidence scores.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regionio  # noqa: E402

CARRY = ("basis", "score", "scoreWhy", "approved", "authors", "authorKeys", "orgAuthors")


def norm_key(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]+", " ", s).strip()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")


def batch_no(f):
    m = re.search(r"batch-(\d+)", f.name)
    return (int(m.group(1)) if m else 0, f.name)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog="See the top of this file for patterns.json and the outputs.")
    ap.add_argument("region", type=Path, help="region folder (data.json, research/patterns.json, research/pubcheck/)")
    ap.add_argument("--checked", help="date for papers whose record has no 'checked' date (default today, e.g. '19 Dec 2026')")
    ap.add_argument("--dry-run", action="store_true", help="print what would change; write nothing")
    a = ap.parse_args(argv)

    R = a.region.resolve()
    PC = R / "research" / "pubcheck"
    checked = a.checked or regionio.fmt_date()
    data = json.loads((R / "data.json").read_text(encoding="utf-8"))
    ids = {"dbs": {x["id"] for x in data.get("databases", [])}, "orgs": {o["id"] for o in data["orgs"]},
           "inits": {i["id"] for i in data["initiatives"]}}
    pf = R / "research" / "patterns.json"
    if not pf.exists():
        sys.exit(f"{pf} is missing: see the top of this script for its shape.")
    pat = json.loads(pf.read_text(encoding="utf-8"))
    inits = pat.get("inits", {})
    table = {"orgs": [(re.compile(p), i) for p, i in pat.get("orgs", [])],
             "dbs": [(re.compile(p), i) for p, i in pat.get("dbs", [])],
             "inits": ([(re.compile("(?i)^" + re.escape(k) + "$"), v) for k, v in inits.items()]
                       if isinstance(inits, dict) else [(re.compile(p), i) for p, i in inits])}
    errs = [f"patterns.json {k}: {i!r} is not an id in data.json" for k, t in table.items() for _, i in t if i not in ids[k]]
    errs += [f"patterns.json extraInits {c}: {i!r} is not an initiative in data.json"
             for c, v in pat.get("extraInits", {}).items() for i in v if i not in ids["inits"]]
    if errs:
        sys.exit("\n".join(errs))

    def to_ids(names, kind):
        out, miss = [], []
        for n in names or []:
            hit = n if n in ids[kind] else next((i for p, i in table[kind] if p.search(n)), None)
            if hit and hit not in out:
                out.append(hit)
            elif not hit:
                miss.append(n)
        return out, miss

    files = sorted(PC.glob("batch-*-out.json"), key=batch_no)
    if not files:
        sys.exit(f"no checked batches in {PC} (batch-<n>-out.json)")
    rows, order = {}, []
    for f in files:
        for r in json.loads(f.read_text(encoding="utf-8")):
            if r["cid"] not in rows:
                order.append(r["cid"])
            rows[r["cid"]] = r
    rows = [rows[c] for c in order]

    authors = json.loads((PC / "authors.json").read_text(encoding="utf-8")) if (PC / "authors.json").exists() else {}
    author_orgs = json.loads((PC / "authors-orgs.json").read_text(encoding="utf-8")) if (PC / "authors-orgs.json").exists() else {}
    holders = {x["id"]: x.get("holders", []) for x in data.get("databases", [])}
    members = {x["id"]: x.get("members", []) for x in data["initiatives"]}

    papers, excluded, offmap, offorgs, abstract_only, seen, used_ids = [], [], {}, {}, [], set(), set()
    for r in rows:
        title = (r.get("title") or "").strip().rstrip(".")
        key = (r.get("doi") or "").lower() or r.get("pmid") or r.get("url") or title.lower()
        if key in seen:
            excluded.append((r, "duplicate of another candidate"))
            continue
        seen.add(key)
        if not r.get("include"):
            excluded.append((r, r.get("exclude_reason") or "not included by the checker"))
            continue
        if r["cid"] in pat.get("drop", {}):
            excluded.append((r, pat["drop"][r["cid"]]))
            continue
        loc = r.get("local") or {}
        orgs, miss_o = to_ids(loc.get("orgs"), "orgs")
        dbs, miss_d = to_ids(loc.get("data"), "dbs")
        net, miss_n = to_ids(r.get("networkData"), "dbs")
        dbs += [d for d in net if d not in dbs]
        ini, _ = to_ids(loc.get("initiatives"), "inits")
        ini += [i for i in pat.get("extraInits", {}).get(r["cid"], []) if i not in ini]
        for n, kind in [(n, "database from the region") for n in miss_d] + [(n, "network or European database") for n in miss_n]:
            offmap.setdefault(n, {"kind": kind, "papers": []})["papers"].append(r)
        for n in miss_o:
            offorgs.setdefault(n, []).append(r["cid"])
        if not (orgs or dbs):
            why = "no organisation or database on the map"
            if miss_d or miss_n:
                why += f" (it used {', '.join(miss_d + miss_n)}: see 'Databases to consider adding' in LOAD-REPORT.md)"
            elif miss_o:
                why += f" (named: {', '.join(miss_o)})"
            excluded.append((r, why))
            continue
        doi = (r.get("doi") or "").lower() or None
        pmid = str(r["pmid"]) if r.get("pmid") else None
        url = None if doi else (f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else r.get("url"))
        if not (doi or str(url or "").startswith("https://")):
            excluded.append((r, "no DOI, PMID or https link to the paper: add one in the batch record"))
            continue
        pid = "pub-" + (slug(doi) if doi else f"pmid-{pmid}" if pmid else slug(urlpath(url)))
        n, base = 2, pid
        while pid in used_ids:
            pid, n = f"{base}-{n}", n + 1
        used_ids.add(pid)
        read = r.get("read") or "full text"
        if read == "abstract only":
            abstract_only.append(r)
        p = {"id": pid, "title": title, "journal": r.get("journal"), "year": int(r["year"]), "doi": doi, "url": url,
             "pmid": pmid, "type": r.get("type"), "omop": (r.get("omop") or "").split(";")[0].strip() or None,
             "links": {k: v for k, v in (("dbs", dbs), ("orgs", orgs), ("inits", ini)) if v},
             "evidence": r.get("evidence"), "read": read, "checked": r.get("checked") or checked,
             "grade": "A",  # source trust: a peer-reviewed paper, also when read in the abstract only
             "other": "; ".join(miss_o + miss_d + miss_n) or None, "note": r.get("note")}
        au = authors.get(pmid or "", [])
        if au:
            p["authors"] = [(f + " " + l).strip() for f, l in au]
            p["authorKeys"] = [(norm_key(l) + "|" + norm_key(f)[:1]) if f else "" for f, l in au]
            cand = (set(orgs) | {h for d in dbs for h in holders.get(d, [])} | {m for i in ini for m in members.get(i, [])})
            p["orgAuthors"] = {o: v for o, v in author_orgs.get(pmid or "", {}).items() if o in cand}
        papers.append({k: v for k, v in p.items() if v not in (None, "", [], {})})
    papers.sort(key=lambda p: (-p["year"], p["title"].lower()))

    # Keep the existing file's format, its other top-level keys, and the fields other tools wrote.
    out = R / "publications.json"
    if out.exists():
        old, fmt = regionio.read_json(out)
        old_by = {p["id"]: p for p in (old.get("papers", []) if isinstance(old, dict) else old)}
        for p in papers:
            for k in CARRY:
                if k not in p and k in old_by.get(p["id"], {}):
                    p[k] = old_by[p["id"]][k]
        doc = ({**old, "papers": papers} if isinstance(old, dict) else papers)
    else:
        fmt = None
        doc = {"about": "Peer-reviewed OMOP and OHDSI papers with data or author organisations from the region, each "
                        "checked in the paper itself. Written by regional-map/tools/load_publications.py from "
                        "research/pubcheck; do not edit by hand.", "papers": papers}

    ex = ["# Candidates not in the publications list", "",
          "Checked in the paper itself and left out, with the reason. Rule: regional-map/research/PAPER-CHECK-BRIEF.md.", "",
          "| Candidate | Year | Title | Reason |", "|---|---|---|---|"]
    for r, why in sorted(excluded, key=lambda x: (str(x[0].get("year")), x[0]["cid"]), reverse=True):
        ex.append(f"| {r['cid']} | {r.get('year') or ''} | {(r.get('title') or '').replace('|', '/')[:120]} | {why.replace('|', '/')} |")

    nd = sum(1 for p in papers if p["links"].get("dbs"))
    rep = ["# Loading the checked papers", "",
           f"{len(rows)} candidates checked in {len(files)} batch file(s); {len(papers)} papers in publications.json "
           f"({nd} with data used, {len(papers) - nd} with authors only); {len(excluded)} left out (EXCLUDED.md).", "",
           "## Databases to consider adding to the map", ""]
    prompts = []
    if offmap:
        rep += ["These databases were used as a data source by an included paper but are not on the map. A paper "
                "that used one of them counts for the map only through its authors. Add a database node "
                "(data.json `databases`) and a pattern in research/patterns.json `dbs`, or note why not.", "",
                "| Database | Kind | Papers |", "|---|---|---|"]
        for n, v in sorted(offmap.items(), key=lambda kv: (-len(kv[1]["papers"]), kv[0])):
            cids = ", ".join(f"{x['cid']} ({x.get('year')})" for x in v["papers"])
            rep.append(f"| {n} | {v['kind']} | {cids} |")
            prompts.append(f"add {n} as a database node? ({v['kind']}; used by {len(v['papers'])} paper(s): {cids})")
    else:
        rep.append("None: every database the included papers used is on the map.")
    rep += ["", "## Read in the abstract only: recheck", ""]
    if abstract_only:
        rep += ["Decided from the abstract alone. Read the full text (paper_text.py, then the publisher's page) and "
                "record the result in a new batch file; the abstract can miss a national database named in the methods.", ""]
        rep += [f"- {r['cid']} ({r.get('year')}): {r.get('title')}" for r in abstract_only]
    else:
        rep.append("None.")
    rep += ["", "## Organisation names that matched nothing on the map", ""]
    rep += ([f"- {n} ({', '.join(c)})" for n, c in sorted(offorgs.items())] or ["None."])
    rep += ["", "Add a pattern in research/patterns.json `orgs` for any that is on the map under another name."]

    if a.dry_run:
        print(regionio.dumps(doc, fmt))
    else:
        changed = regionio.write_json(out, doc, fmt)
        regionio.write_text(PC / "EXCLUDED.md", "\n".join(ex) + "\n")
        regionio.write_text(PC / "LOAD-REPORT.md", "\n".join(rep) + "\n")
        print(f"publications.json {'written' if changed else 'unchanged'}")
    print(f"{len(rows)} checked, {len(papers)} in publications.json ({nd} with data used), {len(excluded)} left out, "
          f"{len(abstract_only)} read in the abstract only (to recheck)")
    for q in prompts:
        print("  ?", q)
    if prompts:
        print("  (listed under 'Databases to consider adding to the map' in research/pubcheck/LOAD-REPORT.md)")
    return 0


def urlpath(u):
    from urllib.parse import urlparse
    parts = [x for x in urlparse(u or "").path.split("/") if x]
    return parts[-1] if parts else (u or "paper")


if __name__ == "__main__":
    sys.exit(main())
