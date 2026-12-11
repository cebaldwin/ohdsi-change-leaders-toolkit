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

"""Build a regional OMOP landscape map from a region folder.

Usage:
    python3 regional-map/build.py regional-map/regions/_starter
    python3 regional-map/build.py path/to/my-region -o my-map.html

A region folder holds:
    region.json     titles, labels, hub (node name and logo), OHDSI Battle Card links
    data.json       categories, support areas, organisations and initiatives
    intro.html      text under the title (why the map, how to use it, feedback links)
    undermap.html   optional: shown directly under the map, above everything else
    sections.html   sections below the map (cards per sector, initiatives, open questions, ...)
    footer.html     sources
    logo.svg        optional: the node's logo, shown faintly in the centre of the map
    publications.json  optional: peer-reviewed papers linked to the map's databases, organisations and
                    initiatives; adds a "Publications" map view and fills a #pubList element in sections.html
    studies.json    optional: studies on OMOP data linked to the map's databases, organisations and
                    initiatives, with open calls for data partners; adds a "Studies" map view and fills a
                    #studyList element in sections.html

The output is one self-contained HTML file (it only loads fonts from Google Fonts).

Optional: --overlay FILE applies a private overlay before building: a JSON file
{"files": {"data.json": [["text in the repo", "text to use instead"], ...], "footer.html": [...]}}.
Use it for details a node publishes on its own map but keeps out of this repository (for example the
names of its own reviewers). Every "text in the repo" must occur in that file, or the build stops.
The overlay may also hold structured changes, applied after the text replacements:
    "region": {...}                       keys merged into region.json (e.g. "members", see README)
    "data": {"orgs": {"<id>": {...}},     fields set on existing organisations (e.g. {"member": true})
             "addOrgs": [{...}, ...]}     extra organisations, in the same shape as in data.json
Python 3.8+ standard library only.
"""
import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "engine" / "page_template.html"

STATUSES = {"lead", "active", "planned", "engaged", "declined", "none"}
AREAS = {"aware", "etl", "study", "bridge"}           # fixed: the engine has a colour for each
PHASES = {"running", "planned", "ended"}
LEVELS = {"confirmed", "node", "public", "toconfirm"}


def check(data, cfg):
    """Return a list of problems in data.json / region.json (empty list = fine)."""
    errs = []
    for n in cfg.get("nav", []):
        if not (isinstance(n, dict) and isinstance(n.get("label"), str) and isinstance(n.get("target"), str)):
            errs.append(f"region.json nav: each item needs a 'label' and a 'target' (a section id), got {n!r}")
    cats = {c["id"] for c in data.get("categories", [])}
    areas = {a["id"] for a in data.get("areas", [])}
    if areas - AREAS:
        errs.append(f"areas: unknown id(s) {sorted(areas - AREAS)}; use {sorted(AREAS)} (labels may change)")
    if "aware" not in areas:
        errs.append("areas: 'aware' is required (organisations without an initiative get it)")
    orgs = {}
    for o in data.get("orgs", []):
        where = f"org {o.get('id')!r}"
        for k in ("id", "label", "name", "cat", "status", "facts", "verify"):
            if k not in o:
                errs.append(f"{where}: missing '{k}'")
        if o.get("id") in orgs:
            errs.append(f"{where}: duplicate id")
        orgs[o.get("id")] = o
        if o.get("cat") not in cats:
            errs.append(f"{where}: category {o.get('cat')!r} is not in categories")
        if o.get("status") not in STATUSES:
            errs.append(f"{where}: status {o.get('status')!r}; use one of {sorted(STATUSES)}")
        if o.get("verify", {}).get("level") not in LEVELS:
            errs.append(f"{where}: verify.level must be one of {sorted(LEVELS)}")
        if "member" in o and not isinstance(o["member"], bool):
            errs.append(f"{where}: member must be true or false")
        if "engaged" in o and not isinstance(o["engaged"], bool):
            errs.append(f"{where}: engaged must be true or false")
        if "city" in o and not (isinstance(o["city"], str) and o["city"].strip()):
            errs.append(f"{where}: city must be a non-empty string")
    dbs = set()
    DBLEVELS = {"study", "network", "mapped", "planned"}
    SOURCES = {"ehr_hosp", "ehr_gp", "icu", "claims", "pharmacy", "labs", "registry", "cohort", "trial", "proms", "genomics"}
    for x in data.get("databases", []):
        where = f"database {x.get('id')!r}"
        for k in ("id", "label", "name", "holders", "level", "sources"):
            if k not in x:
                errs.append(f"{where}: missing '{k}'")
        if x.get("id") in dbs:
            errs.append(f"{where}: duplicate id")
        dbs.add(x.get("id"))
        for m in x.get("holders", []):
            if m not in orgs:
                errs.append(f"{where}: holder {m!r} is not an organisation id")
        if not x.get("holders") and not x.get("holderText"):
            errs.append(f"{where}: needs holders or holderText")
        if x.get("level") not in DBLEVELS:
            errs.append(f"{where}: level must be one of {sorted(DBLEVELS)}")
        if not x.get("sources") or any(k not in SOURCES for k in x.get("sources", [])):
            errs.append(f"{where}: sources must be a non-empty list from {sorted(SOURCES)}")
    inits = set()
    for it in data.get("initiatives", []):
        where = f"initiative {it.get('id')!r}"
        if "network" in it and not isinstance(it["network"], bool):
            errs.append(f"{where}: network must be true or false")
        for k in ("id", "label", "members", "areas", "status", "desc", "phase", "verify"):
            if k not in it:
                errs.append(f"{where}: missing '{k}'")
        if it.get("id") in inits:
            errs.append(f"{where}: duplicate id")
        inits.add(it.get("id"))
        for m in it.get("members", []):
            if m not in orgs:
                errs.append(f"{where}: member {m!r} is not an organisation id")
        for a in it.get("areas", []):
            if a not in areas:
                errs.append(f"{where}: area {a!r} is not in areas")
        if it.get("phase") not in PHASES:
            errs.append(f"{where}: phase must be one of {sorted(PHASES)}")
        if it.get("verify", {}).get("level") not in LEVELS:
            errs.append(f"{where}: verify.level must be one of {sorted(LEVELS)}")
    bc = cfg.get("battleCards") or {}
    cards = bc.get("cards", {})
    for k, c in cards.items():
        if not str(c.get("url", "")).startswith("https://"):
            errs.append(f"battleCards.cards[{k!r}]: url must start with https://")
    for kind, table, ids in (("byCategory", bc.get("byCategory", {}), cats), ("byOrg", bc.get("byOrg", {}), set(orgs))):
        for key, ks in table.items():
            if key not in ids:
                errs.append(f"battleCards.{kind}: {key!r} is not a known id")
            for k in ks:
                if k not in cards:
                    errs.append(f"battleCards.{kind}[{key!r}]: card {k!r} is not in battleCards.cards")
    for k in ("pageTitle", "title", "hub", "statusLabels", "verify"):
        if k not in cfg:
            errs.append(f"region.json: missing '{k}'")
    return errs


def load_publications(region_dir, data):
    """Read the optional publications.json ({"papers": [...]}) and check it against data.json.

    Each paper: id, title, year (int), doi or url, and links {"dbs": [...], "orgs": [...], "inits": [...]}
    naming database, organisation and initiative ids. links.dbs = the region's data used in the study;
    links.orgs = organisations of the region among the authors' affiliations; at least one of the two.
    Optional: journal, type, omop, pmid, evidence, read ("full text" or "abstract only"), checked, other, note,
    grade (A-E, the source trust grade; a peer-reviewed paper is A).
    """
    f = Path(region_dir) / "publications.json"
    if not f.exists():
        return [], []
    raw = json.loads(f.read_text(encoding="utf-8"))
    papers = raw["papers"] if isinstance(raw, dict) else raw
    errs, seen = [], set()
    ids = {"dbs": {x["id"] for x in data.get("databases", [])}, "orgs": {o["id"] for o in data.get("orgs", [])},
           "inits": {i["id"] for i in data.get("initiatives", [])}}
    for p in papers:
        where = f"publication {p.get('id')!r}"
        for k in ("id", "title", "year", "links"):
            if k not in p:
                errs.append(f"{where}: missing '{k}'")
        if p.get("id") in seen:
            errs.append(f"{where}: duplicate id")
        seen.add(p.get("id"))
        if not isinstance(p.get("year"), int):
            errs.append(f"{where}: year must be a whole number")
        if not (p.get("doi") or str(p.get("url", "")).startswith("https://")):
            errs.append(f"{where}: needs a doi or an https url")
        links = p.get("links") or {}
        for k, v in links.items():
            if k not in ids:
                errs.append(f"{where}: links.{k} is unknown; use dbs, orgs or inits")
                continue
            for x in v:
                if x not in ids[k]:
                    errs.append(f"{where}: links.{k} {x!r} is not on the map")
        if not (links.get("dbs") or links.get("orgs")):
            errs.append(f"{where}: needs links.dbs (data used) or links.orgs (author organisations)")
        if p.get("grade") is not None and p["grade"] not in ("A", "B", "C", "D", "E"):
            errs.append(f"{where}: grade must be one of A, B, C, D, E")
        if p.get("read") not in (None, "full text", "abstract only"):
            errs.append(f"{where}: read must be 'full text' or 'abstract only'")
    return papers, errs


STUDY_STATUS = ("recruiting", "running", "results", "published", "stopped", "mixed")
SOURCE_CODES = ("ehr_hosp", "ehr_gp", "icu", "claims", "pharmacy", "labs", "registry", "cohort", "trial", "proms", "genomics")


def load_studies(region_dir, data, pubs):
    """Read the optional studies.json ({"studies": [...]}) and check it against data.json and publications.json.

    Each study: id, title, status (recruiting, running, results, published, stopped, or mixed for a grouped row),
    links {"dbs": [...], "orgs": [...], "inits": [...]} with ids on the map (dbs = the region's data used,
    orgs = the region's organisations involved). Optional: type, network (labels), statusBasis,
    lead {orgs, text, person}, year, urls {protocol, repo, results, catalogue, forum, ...: https links},
    papers (publication ids), paperDois, evidence, note, other, checked, grade, and for a grouped row
    count, members [{title, u}] and ownRows. An open call (status "recruiting") has
    recruiting {needs {sources, cdm, condition, period, minPersons}, partnerTask, until (YYYY-MM-DD),
    contact {s, u}, fitNote, checked}.
    """
    f = Path(region_dir) / "studies.json"
    if not f.exists():
        return [], []
    raw = json.loads(f.read_text(encoding="utf-8"))
    studies = raw["studies"] if isinstance(raw, dict) else raw
    errs, seen = [], set()
    ids = {"dbs": {x["id"] for x in data.get("databases", [])}, "orgs": {o["id"] for o in data.get("orgs", [])},
           "inits": {i["id"] for i in data.get("initiatives", [])}}
    pub_ids = {p["id"] for p in pubs}
    for s in studies:
        where = f"study {s.get('id')!r}"
        for k in ("id", "title", "status"):
            if k not in s:
                errs.append(f"{where}: missing '{k}'")
        if s.get("id") in seen:
            errs.append(f"{where}: duplicate id")
        seen.add(s.get("id"))
        if s.get("status") not in STUDY_STATUS:
            errs.append(f"{where}: status must be one of {', '.join(STUDY_STATUS)}")
        if s.get("grade") is not None and s["grade"] not in ("A", "B", "C", "D", "E"):
            errs.append(f"{where}: grade must be one of A, B, C, D, E (the grade of the study's best source)")
        for k, v in (s.get("links") or {}).items():
            if k not in ids:
                errs.append(f"{where}: links.{k} is unknown; use dbs, orgs or inits")
                continue
            errs += [f"{where}: links.{k} {x!r} is not on the map" for x in v if x not in ids[k]]
        errs += [f"{where}: lead.orgs {x!r} is not on the map" for x in (s.get("lead") or {}).get("orgs", []) if x not in ids["orgs"]]
        errs += [f"{where}: paper {x!r} is not in publications.json" for x in s.get("papers", []) if x not in pub_ids]
        for k, u in (s.get("urls") or {}).items():
            if not str(u).startswith("https://"):
                errs.append(f"{where}: urls.{k} must be an https link")
        rec = s.get("recruiting")
        if s.get("status") == "recruiting" and not rec:
            errs.append(f"{where}: an open call (status recruiting) needs a 'recruiting' block")
        if rec:
            errs += [f"{where}: recruiting.needs.sources {x!r} is not a source code" for x in (rec.get("needs") or {}).get("sources") or [] if x not in SOURCE_CODES]
            if rec.get("until") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", rec["until"]):
                errs.append(f"{where}: recruiting.until must be YYYY-MM-DD")
            c = rec.get("contact") or {}
            if c and not str(c.get("u", "")).startswith("https://"):
                errs.append(f"{where}: recruiting.contact.u must be an https link")
            if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", json.dumps(rec)):
                errs.append(f"{where}: no e-mail addresses in an open call; link to a public contact page")
    return studies, errs


def logo_markup(path, box=None):
    """Turn an SVG file into a nested <svg> centred on the hub (74 x 74 units unless hub.logoBox says otherwise)."""
    s = path.read_text(encoding="utf-8")
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    m = re.search(r"<svg\b([^>]*)>(.*)</svg>", s, flags=re.S)
    if not m:
        sys.exit(f"{path}: no <svg> element found")
    vb = re.search(r'viewBox="([^"]+)"', m.group(1))
    vb = vb.group(1) if vb else "0 0 100 100"
    if re.search(r"<script|\bon\w+\s*=|javascript:", m.group(2), flags=re.I):
        sys.exit(f"{path}: scripts and event handlers are not allowed in the logo")
    x, y, w, h = box or (-37, -37, 74, 74)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{m.group(2).strip()}</svg>'


def as_script_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")


def load_overlay(path):
    if not path:
        return {}
    ov = json.loads(Path(path).read_text(encoding="utf-8"))
    files = dict(ov.get("files", {}))
    files["__region__"] = ov.get("region", {})
    files["__data__"] = ov.get("data", {})
    return files


def patch_data(data, patch):
    """Apply an overlay's structured "data" patch: set fields on organisations, add organisations."""
    orgs = {o["id"]: o for o in data.get("orgs", [])}
    for oid, fields in patch.get("orgs", {}).items():
        if oid not in orgs:
            sys.exit(f"overlay: organisation {oid!r} is not in data.json")
        orgs[oid].update(fields)
    data["orgs"] = data.get("orgs", []) + list(patch.get("addOrgs", []))
    return data


def read_part(region_dir, name, overlay):
    f = region_dir / name
    if not f.exists():
        return ""
    text = f.read_text(encoding="utf-8")
    for old, new in overlay.get(name, []):
        if old not in text:
            sys.exit(f"overlay: {old[:60]!r}... not found in {name}")
        text = text.replace(old, new)
    return text


def page_text(page):
    """The visible text of a built page: tags and scripts removed, entities decoded, spaces collapsed."""
    page = re.sub(r"<(script|style)\b.*?</\1>", " ", page, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page))).replace(" ,", ",").replace(" .", ".")


def run_checks(region_dir, data, page):
    """Optional region checks.py: checks(data) returns (phrase, value) pairs. Each phrase, with {} filled in
    from the value (a tuple fills several), must appear in the built page text; returns the ones that don't."""
    path = Path(region_dir) / "checks.py"
    if not path.exists():
        return []
    spec = importlib.util.spec_from_file_location("region_checks", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    text = page_text(page)
    errs = []
    for phrase, val in mod.checks(data):
        want = phrase.format(*(val if isinstance(val, tuple) else (val,)))
        if want not in text:
            errs.append(f"expected: {want}")
    return errs


def build(region_dir, out=None, overlay=None):
    region_dir = Path(region_dir)
    ov = load_overlay(overlay)
    cfg = {**json.loads(read_part(region_dir, "region.json", ov)), **ov.get("__region__", {})}
    data = patch_data(json.loads(read_part(region_dir, "data.json", ov)), ov.get("__data__", {}))
    errs = check(data, cfg)
    pubs, perrs = load_publications(region_dir, data)
    errs += perrs
    if pubs:
        data["publications"] = pubs
    studies, serrs = load_studies(region_dir, data, pubs)
    errs += serrs
    if studies:
        data["studies"] = studies
    if errs:
        print("Problems in the region files:", *errs, sep="\n  - ", file=sys.stderr)
        sys.exit(1)
    part = lambda name: read_part(region_dir, name, ov)
    hub = dict(cfg["hub"])
    logo = hub.get("logo")
    hub["logo"] = logo_markup(region_dir / logo, hub.pop("logoBox", None)) if logo else None
    cfg = {**cfg, "hub": hub}
    t = TEMPLATE.read_text(encoding="utf-8")
    fills = {
        "{{PAGE_TITLE}}": html.escape(cfg["pageTitle"]),
        "{{SEARCH_META}}": html.escape(cfg.get("searchMeta") or (
            f"{cfg['title']}: an interactive map of the organisations, initiatives and OMOP databases involved, "
            "linked to their sources. Filter, search and click a bubble to read the facts; switch between the "
            "initiatives, databases" + (", publications" if data.get("publications") else "")
            + (" and studies" if data.get("studies") else "") + " views."), quote=True),
        "{{EYEBROW}}": html.escape(cfg.get("eyebrow", "")),
        "{{TITLE}}": html.escape(cfg["title"]),
        "{{BYLINE}}": f'<p class="byline">{cfg["byline"]}</p>' if cfg.get("byline") else "",
        "{{MAP_TITLE}}": html.escape(cfg.get("mapTitle", cfg["title"])),
        "{{SEARCH_PLACEHOLDER}}": html.escape(cfg.get("searchPlaceholder", "Organisation, initiative or keyword"), quote=True),
        "{{HUB_LABEL}}": html.escape(hub["label"]),
        "{{INTRO}}": part("intro.html").rstrip(),
        "{{UNDER_MAP}}": part("undermap.html").rstrip(),
        "{{SECTIONS}}": part("sections.html").rstrip(),
        "{{FOOTER}}": part("footer.html").rstrip(),
    }
    for k, v in fills.items():
        if k not in t:
            sys.exit(f"template is missing {k}")
        t = t.replace(k, v)
    t = t.replace("__CONFIG__", as_script_json(cfg), 1).replace("__DATA__", as_script_json(data), 1)
    errs = run_checks(region_dir, data, t)
    if errs:
        print("The page text no longer matches the data (fix the text, or the phrase in checks.py):", *errs, sep="\n  - ", file=sys.stderr)
        sys.exit(1)
    out = Path(out) if out else HERE / "dist" / f"{region_dir.name}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(t, encoding="utf-8")
    print(f"Built {out} ({len(data['orgs'])} organisations, {len(data['initiatives'])} initiatives"
          + (f", {len(pubs)} publications" if pubs else "") + (f", {len(studies)} studies" if studies else "") + ")")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("region", help="region folder, e.g. regional-map/regions/_starter")
    ap.add_argument("-o", "--out", help="output HTML file (default: regional-map/dist/<region>.html)")
    ap.add_argument("--overlay", help="private overlay JSON (see above)")
    a = ap.parse_args()
    build(a.region, a.out, a.overlay)
