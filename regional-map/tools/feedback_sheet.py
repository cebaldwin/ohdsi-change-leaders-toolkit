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

"""The feedback sheet of a region map: build it, link it to the map, and keep it in step with the map.

    build REGION OUT.xlsx      Write the workbook from the region folder. Upload it to Google Drive and open it
                               with Google Sheets (File > Save as Google Sheets).
    link REGION URL GIDS.json  After the upload: write the sheet links into region.json (feedback.*) and data.json
                               (verify.sheet of every organisation and initiative). GIDS.json maps each tab title to
                               its gid, the number after #gid= when the tab is open.
    sync REGION LIVE.xlsx      After the map changed: compare the map with the live sheet (File > Download >
                               Microsoft Excel) and write the row changes that bring the sheet in step, in place
                               (same file, same link). Refuses when someone has answered, unless --allow-answered.
    locks REGION GIDS.json     Write the Google Sheets API requests that lock what reviewers must not change: the
                               Instructions and Colour key tabs, every header row, and the navy (what the map says)
                               and grey (map team) columns. Send them with spreadsheets.batchUpdate, for example
                               with Claude and the Google Sheets connector. Only the sheet's owner can then edit
                               those cells; reviewers keep the orange columns and can add rows.
    check REGION LIVE.xlsx     Exit 0 when the live sheet is in step with the map (every tab), 1 otherwise.

Tabs: Instructions, Colour key, Verify initiatives, Verify organisations, Verify databases, Verify publications, Verify studies
(only those the region has), Score sources, Answer open questions, Add something missing. Prefilled columns
(navy headers) say what the map says; answer columns (orange, light yellow cells) are empty, with dropdowns;
map-team columns are grey. Rows follow the map's order, because the map links to row numbers.

Lessons built in (from an earlier map):
- Dropdown values never contain a comma: Google Sheets splits "Yes, right" into two options and the colour rule
  never fires. The build stops if a value has one.
- Colour rules are formulas (=$K2="Correct"), never "cell is equal to" rules: the conversion to Google Sheets
  turns a text "equal" rule into a number rule that never matches. After the upload, pick an answer in one row
  of each tab and check that it colours.
- Reviewers type into the navy columns when nothing stops them, and their corrections then overwrite what the map
  says. The Instructions tab says where to write, and 'locks' makes the navy and grey columns read-only. The .xlsx
  carries no locks into Google Sheets, so 'locks' runs after the upload.
- The map links rows by position, so one new paper moves every later row. sync writes the inserts and rewrites
  that put each item back on its own row, and covers every tab, sources and questions included.

Needs openpyxl (pip install -r regional-map/tools/requirements.txt).
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

NAVY, ORANGE, GREY, INPUT, PREFILL = "1F4158", "DF891D", "5F6268", "FFF8D7", "EDF3F7"
GREEN, LORANGE, BLUE, LGREY = "D9EAD2", "FBE4CD", "CFE1F3", "EEEEEE"
DBLEVEL = {"study": "Study-proven", "network": "In a network", "mapped": "Mapped", "planned": "Planned"}
SRC = {"ehr_hosp": "EHR, hospital", "ehr_gp": "EHR, primary care (GP)", "icu": "ICU", "claims": "Claims",
       "pharmacy": "Pharmacy", "labs": "Labs", "registry": "Registry", "cohort": "Cohort or biobank",
       "trial": "Trial or study data", "proms": "Patient-reported outcomes", "genomics": "Genomics"}
GRADE_TEXT = {"A": "Official record or peer-reviewed", "B": "Organisation or project website",
              "C": "Node record", "D": "Low-trust page (blog, slides)", "E": "Undated internal list"}
CORRECT = ["Correct", "Needs correction", "Remove from map", "Not sure"]
STATUS = ["New", "Needs check", "Applied to map", "Not applied"]
QSTATUS = ["Open", "New", "Needs check", "Answered", "Applied to map", "Not applied"]
HOW = ["I am involved", "I heard it from someone involved", "I read it in a source", "Other"]
GRADE_OK = ["Grade is right", "Should be higher", "Should be lower", "Not sure"]
# Tab title -> the region.json feedback key that links to it.
FEEDBACK_KEYS = {"Verify initiatives": "initiativesSheet", "Verify organisations": "organisationsSheet",
                 "Verify databases": "databasesSheet", "Verify publications": "publicationsSheet",
                 "Verify studies": "studiesSheet", "Score sources": "sourcesSheet",
                 "Answer open questions": "questionsSheet", "Add something missing": "missingSheet"}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json_like(path, obj):
    """Rewrite a JSON file in its own format: same indent, same escaping, same trailing newline."""
    path = Path(path)
    old = path.read_text(encoding="utf-8")
    m = re.search(r'^\{\s*\n( +)"', old)
    indent = len(m.group(1)) if m else None
    ascii_ = bool(re.search(r"\\u[0-9a-fA-F]{4}", old)) and not re.search(r"[^\x00-\x7f]", old)
    text = json.dumps(obj, ensure_ascii=ascii_, indent=indent)
    path.write_text(text + ("\n" if old.endswith("\n") else ""), encoding="utf-8")


def load(region):
    r = Path(region)
    data, reg = read_json(r / "data.json"), read_json(r / "region.json")
    pubs = read_json(r / "publications.json") if (r / "publications.json").exists() else {"papers": []}
    studies = read_json(r / "studies.json") if (r / "studies.json").exists() else {"studies": []}
    return data, reg, pubs.get("papers", pubs if isinstance(pubs, list) else []), studies.get("studies", [])


def fact_source(f):
    m = re.findall(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)", f)
    return m[-1] if m else "no source given"


def basis_text(bs):
    return "\n".join(f'{b["s"]} ({b["g"]})' + (f': {b["u"]}' if b.get("u") else "") for b in bs or [])


def tabs(region):
    """Every tab of the sheet: title, headers, column kinds (n prefilled, o answer, g map team), widths, notes,
    dropdowns, colour rules, rows, and the column that names each row (for sync)."""
    data, reg, papers, studies = load(region)
    node = reg["hub"]["label"]
    O = {o["id"]: o for o in data["orgs"]}
    I = {i["id"]: i for i in data["initiatives"]}
    DB = {d["id"]: d for d in data.get("databases", [])}
    cat = {c["id"]: c["label"] for c in data["categories"]}
    areas = data["areas"]
    lab = lambda ids, M: ", ".join(M[x]["label"] for x in ids or [] if x in M)
    pct = lambda v: (v.get("score") / 100) if isinstance(v.get("score"), (int, float)) else None
    st = reg["statusLabels"]
    T = []

    def status_cf(c):
        return [(f"{c}2:{c}#", f'${c}2="New"', BLUE), (f"{c}2:{c}#", f'${c}2="Needs check"', LORANGE),
                (f"{c}2:{c}#", f'${c}2="Not applied"', LGREY), (f"{c}2:{c}#", f'LEFT(${c}2,7)="Applied"', GREEN),
                (f"{c}2:{c}#", f'${c}2="Answered"', GREEN)]

    def correct_cf(c, fix):
        return [(f"{c}2:{c}#", f'${c}2="Correct"', GREEN), (f"{c}2:{c}#", f'${c}2="Not sure"', LGREY),
                (fix + "#", f'OR(${c}2="Needs correction",${c}2="Remove from map")', LORANGE),
                (f"{c}2:{c}#", f'OR(${c}2="Needs correction",${c}2="Remove from map")', LORANGE)]

    # Verify initiatives / organisations: columns K (Is this correct?) is where the map's links land.
    A = len(areas)
    area_cols = [chr(ord("F") + k) for k in range(A)]
    ihead = ["Type", "Name", "Group", "Status on the map", "What the map says", *[a["label"] for a in areas],
             "Linked organisations", "Is this correct?", "Your correction (only what is wrong)", "Stakeholders to add",
             "Stakeholders to remove", "Source or comment", "Your name or organisation", "Status (map team)",
             "Confidence score (map team)", "Why this score", "Sources on the map (grade in brackets)"]
    kinds = list("nnnnn") + ["o"] * len(areas) + ["n"] + ["o"] * 6 + ["g", "g", "g", "n"]
    iw = [95, 210, 150, 150, 380] + [105] * len(areas) + [190, 150, 188, 188, 188, 188, 140, 140, 110, 300, 340]
    inotes = {6: f"Columns {area_cols[0]} to {area_cols[-1]} are the support areas: how {node} could support this "
                 "initiative or organisation. They set the colours on the map. Ticked = the map shows this area.",
              9 + A: "For initiatives: organisations to add, and their role if you know it (lead, partner, data holder). One per line.",
              10 + A: "For initiatives: organisations listed as linked that are not part of this initiative. One per line.",
              11 + A: "A link, document or person we can check this with.",
              14 + A: "Confidence score: the estimated chance (0 to 100%) that this item is shown correctly on the map, worked "
                  "out from its graded sources. 95% or more with an A source and nothing open is High confidence."}
    col = lambda n: chr(ord("A") + n - 1)
    K, Q, R = col(7 + A), col(13 + A), col(14 + A)  # K with the four support areas: the map's row links land there
    dvi = {**{c: "bool" for c in area_cols}, K: CORRECT, Q: STATUS}
    cfi = correct_cf(K, f"{col(8 + A)}2:{col(11 + A)}") + status_cf(Q) + [(f"{R}2:{R}#", f"${R}2>=0.95", GREEN)]
    inits = []
    for i in data["initiatives"]:
        v = i.get("verify", {})
        inits.append(["Initiative", i["label"], "Network" if i.get("network") else "Initiative", i.get("status", ""),
                      i.get("desc", ""), *[a["id"] in i.get("areas", []) for a in areas], lab(i.get("members"), O),
                      None, None, None, None, None, None, None, pct(v), v.get("scoreWhy", ""), basis_text(v.get("basis"))])
    T.append(dict(title="Verify initiatives", heads=ihead, kinds=kinds, widths=iw, notes=inotes, dv=dvi, cf=cfi,
                  rows=inits, key=1, freeze=2, link=K))
    orgs = []
    for o in data["orgs"]:
        v = o.get("verify", {})
        linked = [i["label"] for i in data["initiatives"] if o["id"] in i.get("members", [])]
        linked += [d["label"] + " (database)" for d in data.get("databases", []) if o["id"] in d.get("holders", [])]
        g = o.get("factGrades", [])
        orgs.append(["Organisation", o.get("name") or o["label"], cat.get(o["cat"], o["cat"]), st.get(o["status"], o["status"]),
                     " ".join(o.get("facts", [])), *[a["id"] in o.get("areas", []) for a in areas], "; ".join(linked),
                     None, None, None, None, None, None, None, pct(v), v.get("scoreWhy", ""),
                     "\n".join(f'{fact_source(f)} ({g[k] if k < len(g) else "?"})' for k, f in enumerate(o.get("facts", [])))])
    ohead = ihead[:]; ohead[5 + len(areas)] = "Linked initiatives and databases"
    onotes = dict(inotes)
    onotes[9 + A] = "For organisations: initiatives or databases it takes part in that are missing. One per line."
    onotes[10 + A] = "For organisations: linked initiatives or databases it is not part of. One per line."
    T.append(dict(title="Verify organisations", heads=ohead, kinds=kinds, widths=iw, notes=onotes, dv=dvi, cf=cfi,
                  rows=orgs, key=1, freeze=2))
    dk = ["n"] * 10 + ["o", "o", "n", "o", "g", "n"]
    if data.get("databases"):
        dbs = [[d["label"], d.get("name", ""), lab(d.get("holders"), O) or d.get("holderText", ""),
                DBLEVEL.get(d["level"], d["level"]), ", ".join(SRC.get(s, s) for s in d.get("sources", [])),
                d.get("size", ""), d.get("cdm", ""), d.get("networks", ""), d.get("studies", ""), d.get("access", ""),
                None, None, d.get("ref", ""), None, None, basis_text(d.get("basis"))] for d in data["databases"]]
        T.append(dict(title="Verify databases", heads=[
            "Database", "Full name", "Held by", "Maturity on the map", "Source data", "Size and years", "CDM version",
            "Networks", "Studies with results", "How to approach", "Is this correct?", "Your correction (only what is wrong)",
            "Where these details come from (prefilled)", "Your name or organisation", "Status (map team)",
            "Sources on the map (grade in brackets)"], kinds=dk,
            widths=[150, 220, 170, 110, 150, 220, 80, 240, 240, 240, 150, 260, 240, 150, 150, 500],
            notes={11: "Columns A to J are prefilled from public catalogues and papers. Only tell us what is wrong: pick "
                       "an answer here, and write the correction in column L."},
            dv={"K": CORRECT, "O": STATUS}, cf=correct_cf("K", "L2:L") + status_cf("O"), rows=dbs, key=0, freeze=1))
    pl = reg.get("publications", {})
    if papers:
        rows = []
        for p in papers:
            L = p.get("links", {})
            link = ("https://doi.org/" + p["doi"]) if p.get("doi") else p.get("url", "")
            rows.append([p["title"], str(p.get("year", "")), p.get("journal", ""), link,
                         pl.get("dataLabel", "Data used") if L.get("dbs") else pl.get("authorsLabel", "Authors only"),
                         lab(L.get("dbs"), DB), lab(L.get("orgs"), O), lab(L.get("inits"), I), p.get("type", ""),
                         p.get("evidence", ""), None, None, f'{p.get("read", "")}, {p.get("checked", "")}'.strip(", "), None, None,
                         " ".join(x for x in [p.get("other") and "Also involved, not on the map: " + p["other"].rstrip(".") + ".", p.get("note")] if x)])
        T.append(dict(title="Verify publications", heads=[
            "Title", "Year", "Journal", "Link (DOI)", "Involvement", "Databases used (data sources)",
            "Author organisations on the map", "Initiatives named", "Type", "How we checked (prefilled)", "Is this correct?",
            "Your correction (only what is wrong)", "Read (prefilled)", "Your name or organisation", "Status (map team)",
            "Notes (prefilled)"], kinds=dk,
            widths=[380, 60, 170, 230, 150, 170, 220, 150, 110, 420, 150, 260, 160, 150, 150, 380],
            notes={11: "Columns A to J are prefilled from the paper (column M says whether we read the full text or only "
                       "the abstract). Only tell us what is wrong: pick an answer here, and write the correction in column L."},
            dv={"K": CORRECT, "O": STATUS}, cf=correct_cf("K", "L2:L") + status_cf("O"), rows=rows, key=0, freeze=1))
    if studies:
        rows = []
        for s in studies:
            L, rec = s.get("links", {}), s.get("recruiting") or {}
            lead = s.get("lead") or {}
            rows.append([s["title"], s["status"], s.get("type", ""), lab(lead.get("orgs"), O) or lead.get("text", ""),
                         str(s.get("year", "")), lab(L.get("dbs"), DB), lab(L.get("orgs"), O), lab(L.get("inits"), I),
                         ("Open call until " + rec["until"]) if rec.get("until") else ("Open call" if rec else ""),
                         "\n".join(f"{k}: {u}" for k, u in (s.get("urls") or {}).items()), None, None,
                         s.get("evidence", ""), None, None, s.get("checked", "")])
        T.append(dict(title="Verify studies", heads=[
            "Title", "Status on the map", "Type", "Led by", "Year", "Databases used", "Organisations involved",
            "Initiatives", "Open call", "Links", "Is this correct?", "Your correction (only what is wrong)",
            "How we checked (prefilled)", "Your name or organisation", "Status (map team)", "Last checked"], kinds=dk,
            widths=[380, 110, 130, 200, 60, 170, 220, 150, 170, 300, 150, 260, 300, 150, 150, 110],
            notes={11: "Columns A to J are prefilled from the study's public pages. Is the status right, and is an open "
                       "call still open? Pick an answer here, and write the correction in column L."},
            dv={"K": CORRECT, "O": STATUS}, cf=correct_cf("K", "L2:L") + status_cf("O"), rows=rows, key=0, freeze=1))
    # Score sources: every graded source once, with what it is used for, best grade first.
    src = {}

    def add(name, g, url, item, who):
        k = re.sub(r"\s+", " ", name).strip()
        s = src.setdefault(k, {"g": g, "u": url, "items": [], "orgs": []})
        s["u"] = s["u"] or url
        for lst, xs in ((s["items"], [item]), (s["orgs"], who)):
            lst.extend(x for x in xs if x not in lst)
    for i in data["initiatives"]:
        for b in i.get("verify", {}).get("basis", []):
            add(b["s"], b["g"], b.get("u"), i["label"], [O[m]["label"] for m in i.get("members", []) if m in O])
    for d in data.get("databases", []):
        for b in d.get("basis", []):
            add(b["s"], b["g"], b.get("u"), d["label"], [O[m]["label"] for m in d.get("holders", []) if m in O])
    for o in data["orgs"]:
        g = o.get("factGrades", [])
        for k, f in enumerate(o.get("facts", [])):
            if k < len(g) and g[k] in "ABCDE":
                add(fact_source(f), g[k], None, o["label"], [o["label"]])
        for b in o.get("sources", []):
            add(b["s"], b["g"], b.get("u"), o["label"], [o["label"]])
    rows = [[k + (f'\n{s["u"]}' if s.get("u") else ""), s["g"], GRADE_TEXT.get(s["g"], ""), "; ".join(s["items"]),
             "; ".join(s["orgs"]), None, None, None, None, None]
            for k, s in sorted(src.items(), key=lambda kv: ("ABCDE?".index(kv[1]["g"]) if kv[1]["g"] in "ABCDE?" else 9, kv[0].lower()))]
    T.append(dict(title="Score sources", heads=[
        "Source", "Current grade", "What this grade means", "Used on the map for", "Organisations involved",
        "Is this grade right?", "Your grade (A to E)", "Why (a link helps)", "Your name or organisation", "Status (map team)"],
        kinds=list("nnnnn") + ["o"] * 4 + ["g"], widths=[430, 100, 200, 280, 260, 150, 150, 300, 170, 170],
        notes={2: "Trust grades, most to least trusted, with the value they give a score:\nA 95: official record or "
                  "peer-reviewed paper\nB 85: the organisation's or project's own website\nC 70: the node's own dated "
                  "records\nD 60: low-trust page such as a blog or slides\nE 50: undated internal list"},
        dv={"F": GRADE_OK, "G": list("ABCDE"), "J": STATUS},
        cf=[("F2:F#", '$F2="Grade is right"', GREEN), ("F2:F#", '$F2="Not sure"', LGREY),
            ("G2:H#", 'OR($F2="Should be higher",$F2="Should be lower")', LORANGE)] + status_cf("J"),
        rows=rows, key=0, freeze=1))
    qs = [[i["label"], i["open"]] for i in data["initiatives"] if i.get("open")] + [list(q) for q in reg.get("extraQuestions", [])]
    T.append(dict(title="Answer open questions", heads=[
        "No.", "Initiative or topic", "Open question", "Your answer", "Source or evidence (link, document or contact)",
        "How do you know?", "Your name or organisation", "Date", "Status (map team)", "Notes (map team)"],
        kinds=list("nnn") + ["o"] * 5 + ["g", "g"], widths=[50, 180, 380, 380, 240, 190, 120, 120, 150, 220],
        notes={4: "Type your answer in the yellow cell of the question's row. If someone has already answered, add a "
                  "new row at the bottom with the same No. and topic."},
        dv={"F": HOW, "H": "date", "I": QSTATUS}, cf=status_cf("I"),
        rows=[[n + 1, t, q, None, None, None, None, None, "Open", None] for n, (t, q) in enumerate(qs)], key=2, freeze=1))
    T.append(dict(title="Add something missing", heads=[
        "Date", "Your name or organisation", "Organisation or initiative on the map", "What is wrong or missing?",
        "Suggested correction or addition", "Source or contact (optional)", "Status (map team)"],
        kinds=["o"] * 6 + ["g"], widths=[120, 160, 200, 320, 320, 220, 150], notes=None, dv={"G": STATUS},
        cf=status_cf("G"), rows=[], key=None, freeze=0))
    for t in T:
        for c, vals in t["dv"].items():
            if isinstance(vals, list):
                bad = [v for v in vals if "," in v]
                if bad:
                    sys.exit(f'{t["title"]}: dropdown values must not contain a comma (Google Sheets splits them): {bad}')
    return T, reg


def instructions(T, reg, about, contact):
    """The rows of the Instructions tab: (label, text); a label without text is a section heading."""
    names = ", ".join(t["title"] for t in T if t["key"] is not None)
    return [
        (f"How to give feedback on the map: {reg.get('title') or reg['hub']['label']}", None),
        ("About this draft", about + " Your knowledge matters most where the map is wrong or incomplete. Only tell us "
         "what is wrong; no need to confirm what is right."),
        ("1. Find the right row", None),
        ("Map links", "Every card and side panel on the map has a link that opens its own row here. Or open the tab "
         f"({names}) and find the name in the first columns."),
        ("2. Know the column colours", None),
        ("Navy header", "What the map says now. Locked: please don't type here. Write your change in the orange columns "
         "instead, so we can see both the map's text and your correction."),
        ("Orange header", "For you. Type or pick your answer in these columns (light yellow cells)."),
        ("Grey header", "For the map team (status, score, notes). Locked."),
        ("3. Suggest a change", None),
        ("Is this correct?", "Pick " + ", ".join(CORRECT[:-1]) + " or " + CORRECT[-1] + "."),
        ("Your correction", "Write only what should change, in full. For a new description, write the whole new sentence. "
         "Example: \"Status on the map: Running (not Planned).\""),
        ("Stakeholders to add / remove", "Organisations that should be linked to this item, or that should not. One name "
         "each, separated by commas, preferably the name as it appears on the map."),
        ("Source or comment", "A link or document that shows it, or the person who can confirm it. Every fact on the map "
         "needs a source; a correction without one goes on the map as your own statement (grade C)."),
        ("Your name or organisation", "So we know who to ask if something is unclear."),
        ("4. Add something new", None),
        ("Add something missing", "An organisation, initiative, database or paper that is not on the map yet: add a row "
         "in the tab \"Add something missing\", with a source or contact person if you have one."),
        ("Answer open questions", "The map lists questions it could not answer from public sources. Answer them in the "
         "tab \"Answer open questions\"."),
        ("5. What happens next", None),
        ("Map team", "We read every row, check it against the source and update the map. The grey status column then "
         "shows " + ", ".join(STATUS[:-1]) + " or " + STATUS[-1] + ". Needs check means part of it is on the map and the "
         "rest waits for a source or confirmation; the map's change log says what changed. To add more to a row marked "
         "Applied to map, write in its orange columns again."),
        ("Questions?", f"Contact {contact}."),
    ]


def build(region, out, about, contact="the map team"):
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter as CL
    from openpyxl.worksheet.datavalidation import DataValidation
    T, reg = tabs(region)
    fill = lambda c: PatternFill("solid", fgColor=c)
    wb = Workbook(); wb.remove(wb.active)
    ws = wb.create_sheet("Instructions")
    for i, (a, b) in enumerate(instructions(T, reg, about, contact), 1):
        x, y = ws.cell(i, 1, a), ws.cell(i, 2, b)
        head = b is None
        x.font = Font(name="Arial", size=12 if i == 1 else 10, bold=head or i == 1, color="FFFFFF" if i == 1 else "000000")
        x.alignment = y.alignment = Alignment(wrap_text=True, vertical="top")
        y.font = Font(name="Arial", size=10)
        if i == 1:
            ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=2); x.fill = fill(NAVY)
        elif head:
            x.fill = y.fill = fill(LGREY)
    ws.column_dimensions["A"].width = 27; ws.column_dimensions["B"].width = 90
    ws.sheet_properties.tabColor = ORANGE
    ws = wb.create_sheet("Colour key")
    key = [("Colour key", "What it means", NAVY), ("Column headers", None, None),
           ("Navy header", "What the map says (prefilled, no need to change)", NAVY), ("Orange header", "For you to fill in", ORANGE),
           ("Grey header", "For the map team", GREY), ("Light yellow cell", "Type or pick your answer here", INPUT),
           ("Answers and status", None, None), ("Green", "Correct, approved or applied to the map", GREEN),
           ("Light orange", "Needs correction or a check; the correction cells of that row light up too", LORANGE),
           ("Blue", "New, waiting for the map team", BLUE), ("Grey", "Not sure, or not applied", LGREY), (None, None, None),
           ("How to give feedback", "See the tab \"Instructions\": find your row (the links on the map open it), pick an "
            "answer in \"Is this correct?\" and write your correction in the orange columns. The navy and grey columns are "
            "locked. Something missing from the map? Add it in the tab \"Add something missing\".", None),
           ("About this draft", about, None)]
    for i, (a, b, c) in enumerate(key, 1):
        x, y = ws.cell(i, 1, a), ws.cell(i, 2, b)
        x.font = y.font = Font(name="Arial", size=10, bold=(i in (1, 2, 7, 13, 14)), color="FFFFFF" if i == 1 else "000000")
        y.alignment = Alignment(wrap_text=True, vertical="top")
        if c and i == 1:
            x.fill = y.fill = fill(c)
        elif c:
            x.fill = fill(c)
    ws.column_dimensions["A"].width = 27; ws.column_dimensions["B"].width = 74
    for t in T:
        ws = wb.create_sheet(t["title"])
        kinds = t["kinds"]
        for j, (hd, k) in enumerate(zip(t["heads"], kinds), 1):
            c = ws.cell(1, j, hd); c.font = Font(bold=True, color="FFFFFF", name="Arial", size=10)
            c.fill = fill({"n": NAVY, "o": ORANGE, "g": GREY}[k]); c.alignment = Alignment(wrap_text=True, vertical="top")
            if t["notes"] and j in t["notes"]:
                c.comment = Comment(t["notes"][j], "map team")
        for i, r in enumerate(t["rows"], 2):
            write_row(ws, i, r, kinds)
        for j, w in enumerate(t["widths"], 1):
            ws.column_dimensions[CL(j)].width = round(w / 7)
        ws.freeze_panes = ws.cell(2, t["freeze"] + 1)
        last = max(len(t["rows"]) + 1, 2) + 200  # rules and dropdowns reach 200 rows past the data, for new rows
        for c, vals in t["dv"].items():
            if vals == "bool":
                d = DataValidation(type="list", formula1='"TRUE,FALSE"')
            elif vals == "date":
                d = DataValidation(type="date", operator="greaterThan", formula1="1")
            else:
                d = DataValidation(type="list", formula1='"' + ",".join(vals) + '"', allow_blank=True)
            ws.add_data_validation(d); d.add(f"{c}2:{c}{last}")
        for rng, formula, color in t["cf"]:
            ws.conditional_formatting.add(rng.replace("#", str(last)), FormulaRule(formula=[formula], fill=fill(color)))
    wb.save(out)
    print(f"{out}: " + ", ".join(f'{t["title"]} {len(t["rows"])}' for t in T if t["rows"]))
    print("Next: upload it to Google Drive, open it with Google Sheets, turn the support-area columns of the two Verify "
          "tabs into checkboxes (Insert > Checkbox), pick an answer in one row per tab to check the colours, then run "
          "'link' and 'locks'.")


def locks(region, gids_file, out):
    """Google Sheets API requests (spreadsheets.batchUpdate) that lock the Instructions and Colour key tabs, every
    header row, and the navy and grey columns of each data tab from row 2 down. With no editors listed, only the
    owner (and whoever sends the requests) can edit them."""
    T, _ = tabs(region)
    g = read_json(gids_file)
    need = ["Instructions", "Colour key"] + [t["title"] for t in T if t["rows"] or t["key"] is None]
    miss = [x for x in need if x not in g]
    if miss:
        sys.exit(f"{gids_file} has no gid for: {', '.join(miss)}")
    prot = lambda rng, why: {"addProtectedRange": {"protectedRange": {"range": rng, "description": why, "warningOnly": False}}}
    req = [prot({"sheetId": g[x]}, f"{x} (map team only)") for x in ("Instructions", "Colour key")]
    for t in T:
        if t["title"] not in g:
            continue
        sid = g[t["title"]]
        req.append(prot({"sheetId": sid, "startRowIndex": 0, "endRowIndex": 1}, "Headers (map team only)"))
        runs, j = [], 0
        while j < len(t["kinds"]):  # runs of columns of one kind: navy "n" or grey "g"
            k, s = t["kinds"][j], j
            while j < len(t["kinds"]) and t["kinds"][j] == k:
                j += 1
            if k in ("n", "g"):
                runs.append((s, j, k))
        for s, e, k in runs:
            why = "What the map says (map team only)" if k == "n" else "Status and notes for the map team (map team only)"
            req.append(prot({"sheetId": sid, "startRowIndex": 1, "startColumnIndex": s, "endColumnIndex": e}, why))
    Path(out).write_text(json.dumps({"requests": req}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(req)} protected ranges written to {out}. Send them as one spreadsheets.batchUpdate on the live sheet "
          "(Claude with the Google Sheets connector, or the API). Then open the sheet as a reviewer, or check Data > "
          "Protect sheets and ranges: the orange columns must stay editable.")


def write_row(ws, i, r, kinds):
    from openpyxl.styles import Alignment, Font, PatternFill
    for j, v in enumerate(r, 1):
        c = ws.cell(i, j, v); c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(name="Arial", size=10)
        if kinds[j - 1] == "o":
            c.fill = PatternFill("solid", fgColor=INPUT)
        elif kinds[j - 1] == "n":
            c.fill = PatternFill("solid", fgColor=PREFILL)
        if isinstance(v, float) and kinds[j - 1] == "g":
            c.number_format = "0%"


def link(region, url, gids_file):
    r = Path(region)
    base = url.split("#")[0].split("/edit")[0] + "/edit"
    g = read_json(gids_file)
    tab = lambda t: f"{base}#gid={g[t]}"
    K = tabs(region)[0][0]["link"]
    data, reg = read_json(r / "data.json"), read_json(r / "region.json")
    for k, t in (("initiatives", "Verify initiatives"), ("orgs", "Verify organisations")):
        for n, x in enumerate(data[k]):
            x.setdefault("verify", {})["sheet"] = f"{tab(t)}&range={K}{n + 2}"
    write_json_like(r / "data.json", data)
    fb = reg.setdefault("feedback", {})
    # feedback.sheet is the engine's fallback for items without their own row; every item has one, so it goes to
    # the tab for missing items, like missingSheet ("Know a database that is missing?").
    fb["sheet"] = tab("Add something missing")
    for t, k in FEEDBACK_KEYS.items():
        if t in g:
            fb[k] = tab(t)
    write_json_like(r / "region.json", reg)
    print(f'linked {len(data["orgs"])} organisations, {len(data["initiatives"])} initiatives and the tabs '
          + ", ".join(t for t in FEEDBACK_KEYS if t in g) + ". Rebuild the map; {{feedback.<key>}} links in the HTML parts follow.")


def live_rows(path):
    from openpyxl import load_workbook
    wb = load_workbook(path)
    return {ws.title: [list(r) for r in ws.iter_rows(min_row=2, values_only=True)] for ws in wb.worksheets}


def norm(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, float):
        return f"{v:.4f}".rstrip("0").rstrip(".")
    return re.sub(r"\s+", " ", str(v)).strip()


def plan(region, live):
    """The row changes per tab that bring the live sheet in step with the map, bottom-up (so row numbers hold),
    and the answered rows they touch."""
    T, _ = tabs(region)
    L = live_rows(live)
    out = []
    for t in T:
        if t["key"] is None:
            continue
        if t["title"] not in L:
            out.append({"tab": t["title"], "ops": [{"op": "add tab", "rows": len(t["rows"])}], "answered": []})
            continue
        pre = [j for j, k in enumerate(t["kinds"]) if k == "n"]
        ans = [j for j, k in enumerate(t["kinds"]) if k == "o"]
        live_r = [r for r in L[t["title"]] if any(norm(x) for x in r)]
        want = [[norm(x) for x in r] for r in t["rows"]]
        have = [[norm(r[j]) if j < len(r) else "" for j in range(len(t["kinds"]))] for r in live_r]
        ans = [j for j in ans if t["dv"].get(chr(65 + j)) != "bool"]  # ticked support areas are prefilled from the map
        answered = {n + 2 for n, r in enumerate(have) if any(r[j] for j in ans)}
        sm = difflib.SequenceMatcher(None, [r[t["key"]] for r in have], [r[t["key"]] for r in want], autojunk=False)
        ops = []
        for tag, a1, a2, b1, b2 in sm.get_opcodes():
            if tag == "equal" or (tag == "replace" and a2 - a1 == b2 - b1):
                for a, b in zip(range(a1, a2), range(b1, b2)):
                    if any(have[a][j] != want[b][j] for j in pre):
                        ops.append({"op": "rewrite", "row": a + 2, "values": {chr(65 + j): t["rows"][b][j] for j in pre if have[a][j] != want[b][j]},
                                    "was": have[a][t["key"]], "now": want[b][t["key"]]})
                continue
            if tag in ("delete", "replace"):
                for a in range(a1, a2):
                    ops.append({"op": "delete", "row": a + 2, "was": have[a][t["key"]]})
            if tag in ("insert", "replace"):
                ops.append({"op": "insert", "before": a2 + 2 if tag == "replace" else a1 + 2,
                            "rows": [t["rows"][b] for b in range(b1, b2)], "now": [want[b][t["key"]] for b in range(b1, b2)]})
        ops.sort(key=lambda o: -(o.get("row") or o.get("before")))
        touched = sorted({o["row"] for o in ops if o["op"] in ("delete", "rewrite")} & answered)
        out.append({"tab": t["title"], "ops": ops, "answered": sorted(answered), "touched": touched})
    return out


def sync(region, live, out, allow_answered, apply_to):
    P = plan(region, live)
    answered = [(p["tab"], p["answered"]) for p in P if p["answered"] and p["ops"]]
    if answered and not allow_answered:
        for tab, rows in answered:
            print(f"{tab}: someone has answered in rows {rows}", file=sys.stderr)
        sys.exit("Refusing: the sheet has answers in tabs that need changes. Inserts keep answers on their rows; "
                 "rerun with --allow-answered to write the plan (rows with answers are never deleted or rewritten).")
    for p in P:
        if p.get("touched"):
            sys.exit(f'Refusing: {p["tab"]} rows {p["touched"]} have answers and would be rewritten or deleted. '
                     "Move those answers by hand first.")
    n = sum(len(p["ops"]) for p in P)
    Path(out).write_text(json.dumps(P, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
    for p in P:
        for o in p["ops"]:
            if o["op"] == "insert":
                print(f'{p["tab"]}: insert {len(o["rows"])} row(s) before row {o["before"]}: {"; ".join(o["now"])[:120]}')
            elif o["op"] == "delete":
                print(f'{p["tab"]}: delete row {o["row"]} ({o["was"][:80]})')
            elif o["op"] == "rewrite":
                print(f'{p["tab"]}: rewrite row {o["row"]} columns {",".join(o["values"])} ({o["now"][:80]})')
            else:
                print(f'{p["tab"]}: {o["op"]}')
    print(f"{n} change(s) written to {out}." if n else "The sheet is in step with the map.")
    if n:
        print("Apply them bottom-up, as listed, in the live sheet: insert rows with the format of the row above "
              "(Google Sheets: Insert 1 row below; the Sheets API: insertDimension with inheritFromBefore), then "
              "write the values. Then run 'check' on a fresh download.")
    if apply_to and n:
        apply_xlsx(live, P, apply_to)


def apply_xlsx(live, P, out):
    """Apply a plan to a downloaded copy (to test a plan, or to keep a local copy in step)."""
    from copy import copy
    from openpyxl import load_workbook
    wb = load_workbook(live)
    for p in P:
        ws = wb[p["tab"]] if p["tab"] in wb.sheetnames else None
        if ws is None:
            continue
        for o in p["ops"]:
            if o["op"] == "delete":
                ws.delete_rows(o["row"])
            elif o["op"] == "rewrite":
                for c, v in o["values"].items():
                    ws[f'{c}{o["row"]}'] = v
            elif o["op"] == "insert":
                at = o["before"]
                ws.insert_rows(at, len(o["rows"]))
                src = at - 1 if at > 2 else at + len(o["rows"])
                for k, r in enumerate(o["rows"]):
                    for j, v in enumerate(r, 1):
                        c = ws.cell(at + k, j, v); s = ws.cell(src, j)
                        c.font, c.fill, c.alignment, c.number_format = copy(s.font), copy(s.fill), copy(s.alignment), s.number_format
    wb.save(out)
    print(f"Applied to a copy: {out}")


def check(region, live):
    P = plan(region, live)
    n = sum(len(p["ops"]) for p in P)
    for p in P:
        if p["ops"]:
            print(f'{p["tab"]}: {len(p["ops"])} change(s) needed')
    print("In step." if not n else "Out of step: run 'sync'.")
    return 0 if not n else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="write the workbook")
    b.add_argument("region"); b.add_argument("out")
    b.add_argument("--about", default="Every row comes from public sources. Nobody involved has checked it yet.",
                   help="the 'About this draft' line of the Instructions and Colour key tabs")
    b.add_argument("--contact", default="the map team", help="who reviewers contact, on the Instructions tab "
                   "(an organisation or a public role; no personal email)")
    lk = sub.add_parser("link", help="write the sheet links into region.json and data.json")
    lk.add_argument("region"); lk.add_argument("url"); lk.add_argument("gids")
    lo = sub.add_parser("locks", help="write the Sheets API requests that lock the map's and the map team's columns")
    lo.add_argument("region"); lo.add_argument("gids")
    lo.add_argument("--out", default="sheet-locks.json", help="where to write the requests (default sheet-locks.json)")
    s = sub.add_parser("sync", help="plan the row changes that bring a live sheet in step with the map")
    s.add_argument("region"); s.add_argument("live", help="the live sheet, downloaded as .xlsx")
    s.add_argument("--out", default="sheet-sync-plan.json", help="where to write the plan (default sheet-sync-plan.json)")
    s.add_argument("--allow-answered", action="store_true", help="plan even when tabs with changes have answers")
    s.add_argument("--apply-to", help="also apply the plan to a copy of the download, written here")
    c = sub.add_parser("check", help="exit 0 when the live sheet is in step with the map")
    c.add_argument("region"); c.add_argument("live")
    a = ap.parse_args()
    if a.cmd == "build":
        build(a.region, a.out, a.about, a.contact)
    elif a.cmd == "link":
        link(a.region, a.url, a.gids)
    elif a.cmd == "locks":
        locks(a.region, a.gids, a.out)
    elif a.cmd == "sync":
        sync(a.region, a.live, a.out, a.allow_answered, a.apply_to)
    else:
        sys.exit(check(a.region, a.live))


if __name__ == "__main__":
    main()
