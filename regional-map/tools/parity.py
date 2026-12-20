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

"""Feature parity: what a reference region has that a new region lacks, in one list.

Usage:
    python3 regional-map/tools/parity.py NEW_REGION [REFERENCE_REGION] [--strict]

The reference defaults to regions/_full-example, which shows every feature. It compares:
  files      region files (publications.json, studies.json, checks.py, logo.svg, sources-trust.json, ...)
  settings   region.json keys, one level deep (hub.logoOpacity, feedback.missingSheet, sectors, changelog, ...)
  fields     fields used on organisations, initiatives, databases, papers and studies (contact, openTo, memberOf,
             factGrades, size, cdm, ...), and how many items of the new region have each field the reference uses
  sections   section ids, the parts the engine fills (#cards, #dbCards, #pubList, #studyList, #questions, #bcRows),
             feedback cards and findings tabs in the HTML parts
  every      fields that each item should have (contact, openTo, factGrades, database details, ...) but some lack
  menu       "Jump to" entries
Only names are compared, never content: it is a checklist, not a judgement. --strict exits 1 when something is
missing (for a check before sharing). Python 3.8+ standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = ("intro.html", "undermap.html", "sections.html", "footer.html")
# Fields every item should have once the map is complete (the rest are on some items by nature, like "network").
EVERY = {"contact", "openTo", "factGrades", "verify.basis", "size", "cdm", "networks", "studies", "access", "grade",
         "basis", "read", "checked", "evidence"}
FILLED = ("cards", "dbCards", "pubList", "studyList", "questions", "bcRows")


def jload(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def keys(cfg):
    out = set()
    for k, v in (cfg or {}).items():
        if k.startswith("_"):
            continue
        out.add(k)
        if isinstance(v, dict) and k not in ("battleCards", "texts", "statusLabels"):
            out |= {f"{k}.{s}" for s in v if not s.startswith("_")}
    return out


def fields(items):
    """field -> number of items that have it (non-empty), one level into verify."""
    n = {}
    for x in items or []:
        for k, v in x.items():
            if v in (None, "", [], {}):
                continue
            n[k] = n.get(k, 0) + 1
            if k == "verify" and isinstance(v, dict):
                for s, w in v.items():
                    if w not in (None, "", [], {}):
                        n[f"verify.{s}"] = n.get(f"verify.{s}", 0) + 1
    return n


def region(r):
    r = Path(r)
    data = jload(r / "data.json") or {}
    pubs = jload(r / "publications.json") or {}
    studies = jload(r / "studies.json") or {}
    html = "\n".join((r / p).read_text(encoding="utf-8") for p in PARTS if (r / p).exists())
    cfg = jload(r / "region.json") or {}
    return {
        "files": {p.name for p in r.iterdir() if p.is_file() and not p.name.startswith(".")} | (
            {"research/"} if (r / "research").is_dir() else set()),
        "settings": keys(cfg),
        "fields": {kind: fields(xs) for kind, xs in (
            ("organisations", data.get("orgs")), ("initiatives", data.get("initiatives")),
            ("databases", data.get("databases")),
            ("papers", pubs.get("papers") if isinstance(pubs, dict) else pubs),
            ("studies", studies.get("studies") if isinstance(studies, dict) else studies))},
        "counts": {k: len(data.get(k) or []) for k in ("orgs", "initiatives", "databases")},
        "sections": set(re.findall(r'<(?:section|div|details)\b[^>]*\bid="([^"]+)"', html))
                    | {f"#{f} (filled by the engine)" for f in FILLED if f'id="{f}"' in html}
                    | ({"feedback cards (.fbcard)"} if "fbcard" in html else set())
                    | ({"findings tabs (.ftab)"} if "ftab" in html else set())
                    | ({"How this map is generated (#how)"} if 'id="how"' in html else set())
                    | ({"sources section markers (SOURCES:START)"} if "SOURCES:START" in html else set())
                    | ({"{{feedback.<key>}} links"} if "{{feedback." in html else set()),
        "menu": {n.get("label") for n in cfg.get("nav", [])},
    }


def compare(new_dir, ref_dir):
    """What the reference has and the new region lacks: a list of (group, text) lines."""
    new, ref = region(new_dir), region(ref_dir)
    out = []
    for k, label in (("files", "Files"), ("settings", "region.json settings"), ("sections", "Sections and parts"),
                     ("menu", "Jump to entries")):
        out += [(label, x) for x in sorted(ref[k] - new[k])]
    for kind, f in ref["fields"].items():
        nf = new["fields"].get(kind, {})
        total = max(nf.values(), default=0)
        if f and not nf:
            out.append((f"Fields of {kind}", "none on this map"))
            continue
        out += [(f"Fields of {kind}", f"missing: {k}") for k in sorted(f) if k not in nf]
        out += [(f"Fields of {kind}", f"on some items only: {k} {nf[k]}/{total}") for k in sorted(f)
                if k in nf and nf[k] < total and k in EVERY]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("new")
    ap.add_argument("reference", nargs="?", default=str(HERE.parent / "regions" / "_full-example"))
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    lines = compare(a.new, a.reference)
    print(f"What {a.reference} has and {a.new} lacks:\n")
    groups = {}
    for g, x in lines:
        groups.setdefault(g, []).append(x)
    for g, xs in groups.items():
        print(f"{g}: " + ", ".join(xs))
    missing = sum(1 for g, x in lines if not x.startswith("on some items only"))
    print(f"\n{missing} feature(s) missing." if missing else "\nNothing missing.")
    sys.exit(1 if a.strict and missing else 0)

if __name__ == "__main__":
    main()
