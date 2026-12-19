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

"""Print the text of one paper for checking: metadata, affiliations (no author names), the abstract,
and the PubMed Central full text (sections, tables, supplements, acknowledgements) when there is one.

    python3 regional-map/tools/paper_text.py <PMID | PMCID | DOI> [--region REGION] > paper.txt

The last line says what could be read, for the checker's "read" field:
  READ: full text (PMC)    the body of the paper is printed above
  READ: abstract only      no PMC full text: try the publisher's page (https://doi.org/<doi>) before
                           settling for "abstract only" (see research/PAPER-CHECK-BRIEF.md)

--region REGION adds a section "LINES TO CHECK": every printed line that names OMOP/OHDSI terms, the
country (research.json country and dashboardAffiliation), a database on the map (data.json databases)
or in research.json databaseNames, or an organisation on the map (data.json orgs label and name).
Grep the text yourself as well: a database can be named by an abbreviation the map does not know.

Uses the NCBI E-utilities (PubMed, PMC); standard library only. Requests are retried with a growing pause.
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "ohdsi-regional-map-publications"}
OMOP_TERMS = ["OMOP", "OHDSI", "Observational Medical Outcomes Partnership", "Observational Health Data Sciences",
              "DARWIN EU", "EHDEN", "common data model", "ATLAS", "HADES", "Achilles", "Data Quality Dashboard",
              "Usagi", "CohortMethod", "PatientLevelPrediction", "CohortDiagnostics", "CDMConnector", "data source"]
OUT = []


def say(*parts):
    line = " ".join(str(p) for p in parts)
    OUT.append(line)
    print(line)


def get(url, tries=4):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
        except urllib.error.HTTPError as e:
            if (e.code < 500 and e.code != 429) or k == tries - 1:
                raise
        except Exception:  # noqa: BLE001
            if k == tries - 1:
                raise
        time.sleep(2 * 2 ** k)


def text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


def resolve(x):
    x = x.strip()
    if x.upper().startswith("PMC"):
        return None, x.upper()
    if x.isdigit():
        pmid = x
    else:
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", x)
        ids = json.loads(get(E + "esearch.fcgi?" + urllib.parse.urlencode(
            {"db": "pubmed", "term": f"{doi}[aid]", "retmode": "json"})))["esearchresult"]["idlist"]
        pmid = ids[0] if ids else None
    pmc = None
    if pmid:
        d = json.loads(get(E + "elink.fcgi?" + urllib.parse.urlencode(
            {"dbfrom": "pubmed", "db": "pmc", "id": pmid, "retmode": "json", "linkname": "pubmed_pmc"})))
        for ls in d.get("linksets", []):
            for db in ls.get("linksetdbs", []):
                if db.get("links"):
                    pmc = "PMC" + str(db["links"][0])
    return pmid, pmc


def pubmed(pmid):
    root = ET.fromstring(get(E + f"efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"))
    a = root.find(".//Article")
    if a is None:
        say("(PubMed returned no article)")
        return None
    say("TITLE:", text(a.find("ArticleTitle")))
    say("JOURNAL:", text(a.find("Journal/Title")), "|", text(a.find("Journal/JournalIssue/PubDate")))
    say("PUBTYPES:", "; ".join(text(p) for p in a.findall("PublicationTypeList/PublicationType")))
    doi = None
    for i in root.findall(".//PubmedData/ArticleIdList/ArticleId"):
        say(f"ID {i.get('IdType')}: {text(i)}")
        if i.get("IdType") == "doi":
            doi = text(i)
    affs = []
    for af in a.findall(".//AffiliationInfo/Affiliation"):
        t = re.sub(r"\S+@\S+", "", text(af)).strip()
        if t not in affs:
            affs.append(t)
    say("\nAFFILIATIONS (unique, no names):")
    for t in affs:
        say(" -", t)
    say("\nABSTRACT:", text(a.find("Abstract")))
    return doi


def pmc_text(pmc):
    """Print the PMC full text. Returns True when the body of the paper was there."""
    root = ET.fromstring(get(E + f"efetch.fcgi?db=pmc&id={pmc}&rettype=xml"))
    art = root.find(".//article")
    if art is None:
        say("\n(no PMC full text)")
        return False
    affs = [re.sub(r"\S+@\S+", "", text(x)) for x in art.findall(".//front//aff")]
    if affs:
        say("\nPMC AFFILIATIONS:")
        for t in dict.fromkeys(affs):
            say(" -", t)
    body = art.find("body")
    if body is None:
        say("\n(PMC record has no body: the publisher does not allow the full text here)")
    else:
        say("\nFULL TEXT:")
        for sec in body.iter("sec"):
            title = text(sec.find("title"))
            paras = [text(p) for p in sec.findall("p")]
            if title or paras:
                say(f"\n## {title}")
                for p in paras:
                    say(p)
        for tw in body.iter("table-wrap"):
            say("\nTABLE:", text(tw.find("label")), text(tw.find("caption")))
            for tr in tw.iter("tr"):
                say(" | ".join(text(c) for c in tr))
    for sm in art.iter("supplementary-material"):
        say("\nSUPPLEMENT:", text(sm)[:300])
    for s in ("ack", "notes"):
        for x in art.iter(s):
            say(f"\n## {s.upper()}", text(x)[:3000])
    return body is not None


def region_terms(region):
    region = Path(region)
    terms = list(OMOP_TERMS)
    rf = region / "research.json"
    if rf.exists():
        r = json.loads(rf.read_text(encoding="utf-8"))
        terms += [r.get("country") or ""] + r.get("dashboardAffiliation", []) + r.get("databaseNames", [])
    d = json.loads((region / "data.json").read_text(encoding="utf-8"))
    for x in d.get("databases", []) + d.get("orgs", []):
        terms += [x.get("label") or "", re.sub(r"\s*\([^)]*\)", "", x.get("name") or "")]
    return [t for t in dict.fromkeys(t.strip() for t in terms) if len(t) > 2]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog="Example: python3 regional-map/tools/paper_text.py 10.1000/xyz123 --region my-region > paper.txt")
    ap.add_argument("paper", help="PMID (digits), PMCID (PMC...) or DOI")
    ap.add_argument("--region", help="region folder: list the lines that name OMOP or the region's databases and organisations")
    a = ap.parse_args(argv)
    pmid, pmc = resolve(a.paper)
    doi = pubmed(pmid) if pmid else say("(not found in PubMed)")
    if not doi and not a.paper.isdigit() and not a.paper.upper().startswith("PMC"):
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", a.paper.strip())
    full = False
    if pmc:
        say("\nPMCID:", pmc)
        full = pmc_text(pmc)
    if a.region:
        pat = re.compile("|".join(re.escape(t) for t in region_terms(a.region)), re.I)
        hits = [ln for ln in OUT if pat.search(ln)]
        print("\nLINES TO CHECK (OMOP terms, the country, databases and organisations of the region):")
        for ln in hits:
            print(" >", ln[:600])
    print()
    if full:
        print("READ: full text (PMC)")
    else:
        where = f"https://doi.org/{doi}" if doi else "the publisher's page"
        print(f"READ: abstract only. Open {where} for the full text before you settle for \"abstract only\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
