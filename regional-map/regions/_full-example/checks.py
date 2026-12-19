"""Every number in the texts of this region (key findings, suggestions), as a phrase filled from the map data.

build.py runs checks(data) after each build: each phrase, with {} filled in, must appear in the page text, or
the build stops. Write a phrase here for every number you write in sections.html, intro.html or undermap.html.
The helpers come from regional-map/tools/checkslib.py (count by the field the text means; no fixed counts).
"""
from checkslib import (count, known_omop, status_counts, phase_counts, level_counts, in_network, open_to,
                       papers_with_data, open_questions, region_cfg)
from build import sector_rows  # the same sector table the build draws

CFG = region_cfg(__file__)


def checks(D):
    O, I, B = D["orgs"], D["initiatives"], D.get("databases", [])
    P, S = D.get("publications", []), D.get("studies", [])
    top = sector_rows(D, CFG["sectors"])[0]
    known, planned, none = status_counts(O)
    out = [
        ("{} organisations and {} initiatives", (len(O), len(I))),
        ("{} organisations have known OMOP work, {} plan it, and {} have none known yet", (known, planned, none)),
        ("All {} organisations and {} initiatives rest on public sources only", (len(O), len(I))),
        ("{} holds {}% of the organisations with known OMOP work", (top[0], top[3])),
        ("Of the {} initiatives, {} are running, {} are planned or starting, and {} have ended", (len(I),) + phase_counts(I)),
        ("{} are open to new partners", count(I, open_to("open"))),
        ("The {} OMOP databases: {} study-proven, {} in a network, {} mapped and {} planned", (len(B),) + level_counts(B)),
        ("{} are in the Example Data Network", count(B, in_network("Example Data Network"))),
        ("Of the {} peer-reviewed papers, {} used Exampleland data in OMOP", (len(P), papers_with_data(P))),
        ("Papers read in the abstract only: {}", count(P, lambda p: p.get("read") == "abstract only")),
        ("Of the {} studies, {} is looking for data partners now", (len(S), count(S, lambda s: s["status"] == "recruiting"))),
        # What the findings suggest
        ("starting with the {} open questions", len(open_questions(D, CFG))),
        ("help the {} organisations that plan OMOP work", planned),
        ("reach the {} organisations with no known OMOP work", none),
        ("among the {} organisations with known OMOP work and the {} initiatives open to new partners",
         (count(O, known_omop), count(I, open_to("open")))),
    ]
    return out
