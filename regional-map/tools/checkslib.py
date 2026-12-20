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

"""Helpers for a region's checks.py: count from the map data the way the texts mean it.

build.py puts this folder on the import path before it loads a region's checks.py, so a region can write
    from checkslib import *
Every number in a key finding, a suggestion or a section text is a phrase in checks.py, filled from the data,
that must appear in the built page. Lessons from earlier maps, built into these helpers:
- Count by the field the text means. "In the X network" is databases whose `networks` text names X
  (in_network), not every database at the "network" maturity level (level_is).
- No hard-coded counts in shared texts: "in all {} views" takes views(data), the views the map really has.
- Open questions are the initiatives' `open` plus region.json `extraQuestions`, in the map's order.
Python 3.8+ standard library only.
"""
import json
from pathlib import Path

OMOP = ("active", "lead")


def count(xs, f):
    """How many items of xs pass f."""
    return sum(1 for x in xs if f(x))


def known_omop(o):
    """An organisation with known OMOP work (status active or lead)."""
    return o.get("status") in OMOP


def status_counts(orgs):
    """(known OMOP work, planned, none): the usual first line of the key findings."""
    return (count(orgs, known_omop), count(orgs, lambda o: o["status"] == "planned"), count(orgs, lambda o: o["status"] == "none"))


def phase_counts(inits):
    """(running, planned, ended) initiatives."""
    return tuple(count(inits, lambda i, p=p: i.get("phase") == p) for p in ("running", "planned", "ended"))


def level_is(level):
    """Filter for databases at one maturity level: study, network, mapped or planned."""
    return lambda b: b.get("level") == level


def level_counts(dbs):
    """(study-proven, in a network, mapped, planned) databases."""
    return tuple(count(dbs, level_is(k)) for k in ("study", "network", "mapped", "planned"))


def in_network(name):
    """Filter for databases whose `networks` text names this network (not every database at level "network")."""
    return lambda b: name.lower() in str(b.get("networks", "")).lower()


def main_source(code):
    """Filter for databases whose main source type (the first) is this code, e.g. "registry"."""
    return lambda b: (b.get("sources") or [None])[0] == code


def open_to(v):
    """Filter for initiatives whose openTo.v is open, closed or unknown."""
    return lambda i: (i.get("openTo") or {}).get("v") == v


def views(data):
    """The number of map views the page has: initiatives, plus databases, publications and studies when present."""
    return 1 + sum(1 for k in ("databases", "publications", "studies") if data.get(k))


def papers_with_data(pubs):
    """Papers that used the region's data (links.dbs), as against authors only."""
    return count(pubs, lambda p: (p.get("links") or {}).get("dbs"))


def region_cfg(checks_file):
    """region.json of the region whose checks.py calls this (pass __file__)."""
    return json.loads((Path(checks_file).parent / "region.json").read_text(encoding="utf-8"))


def open_questions(data, cfg):
    """The open questions in the map's order: initiatives with an open question, then extraQuestions."""
    return [i["open"] for i in data["initiatives"] if i.get("open")] + [q[1] for q in cfg.get("extraQuestions", [])]


def high_confidence(xs, get=lambda x: x.get("verify", {})):
    """Items at High confidence (the scorer's verify.approved, or approved on a database or paper)."""
    return count(xs, lambda x: "approved" in get(x) or "approved" in x)
