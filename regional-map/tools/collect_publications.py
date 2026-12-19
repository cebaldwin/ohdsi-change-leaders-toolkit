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

"""Collect candidate papers (leads) for a region's publications view.

Leads only: every candidate must be checked in the paper itself (research/PAPER-CHECK-BRIEF.md) before
load_publications.py puts it in publications.json.

    python3 regional-map/tools/collect_publications.py REGION [--sources map,dash,pubmed,epmc]
            [--fixtures DIR | --record DIR] [--out DIR] [--allow-partial]

Sources:
  map     DOIs the map already cites (data.json, and db-sources.json / source-urls.json if present)
  dash    the OHDSI community dashboard (dash.ohdsi.org): papers with an author affiliation that names
          one of research.json dashboardAffiliation
  pubmed  PubMed: OMOP, OHDSI, DARWIN EU, EHDEN or "common data model", with research.json pubmedAffiliation
  epmc    Europe PMC full text: OMOP, OHDSI or DARWIN EU together with one of the region's database names
          (data.json databases label and name, plus research.json databaseNames). Full text finds papers
          that name a national database only in their methods.

Everything national comes from REGION/research.json; the script holds no country names:

    {"country": "Exampleland", "pubmedAffiliation": "Exampleland[ad]", "dashboardAffiliation": ["Exampleland"],
     "nationalDomains": [".ex"], "officialSources": ["Example government report"],
     "databaseNames": ["Example Registry"], "language": "English"}

(nationalDomains and officialSources are used by score_items.py; language is for the people and agents
doing the research.)

A source that does not answer is retried with a growing pause (--retries, default 4). If it still
fails, the run says so loudly: the output JSON and .md record "FAILED (HTTP 503)" for that source,
because 0 papers from a failed source does NOT mean there are no papers, and the script exits with
code 2. --allow-partial writes the same files and exits 0, for when you will rerun the failed source
later.

--record DIR saves every response (and every final failure) in DIR; --fixtures DIR replays them, with
no network, for a dry run or a test. regions/_full-example/research/fixtures is a recorded set in which
Europe PMC fails, to show the loud failure.

Writes REGION/research/PUBLICATIONS-CANDIDATES-<date>.json and .md (or in --out DIR):
  {"date", "region", "complete": true/false, "queries": {...},
   "sources": {"pubmed": {"ok": true, "count": 2, "hitCount": 2}, "epmc": {"ok": false, "error": "HTTP 503"}, ...},
   "candidates": [{"cid": "c0001", "sources": ["pubmed", "dash"], "doi", "pmid", "pmcid", "title",
                   "journal", "year", "pubtypes", "local_affs", "known"}]}
"known": true marks a paper already in publications.json. No author names or e-mail addresses are kept.
"""
import argparse
import collections
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regionio  # noqa: E402

UA = {"User-Agent": "ohdsi-regional-map-publications"}
EMAIL = re.compile(r"\s*(?:Electronic address:\s*)?[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}\.?")
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
ALL_SOURCES = ("map", "dash", "pubmed", "epmc")
SOURCE_NAMES = {"map": "Map DOIs", "dash": "OHDSI dashboard", "pubmed": "PubMed",
                "epmc": "Europe PMC full text", "enrich": "PubMed / NCBI id lookup (fills PMID, PMCID, titles)"}

OMOP_PUBMED = ('("OMOP"[tiab] OR "OHDSI"[tiab] OR "Observational Medical Outcomes Partnership"[tiab] '
               'OR "Observational Health Data Sciences"[tiab] OR "DARWIN EU"[tiab] OR "EHDEN"[tiab] '
               'OR "European Health Data and Evidence Network"[tiab] OR "common data model"[tiab])')
OMOP_EPMC = '("OMOP" OR "OHDSI" OR "Observational Medical Outcomes Partnership" OR "DARWIN EU")'


HOST_TAGS = {"eutils.ncbi.nlm.nih.gov": "pubmed", "pmc.ncbi.nlm.nih.gov": "idconv", "dash.ohdsi.org": "dash",
             "www.ebi.ac.uk": "epmc"}


class SourceFailed(Exception):
    """A source did not answer after all retries."""


class Fetcher:
    """GET or POST with retries; optionally records responses to, or replays them from, a folder."""

    def __init__(self, retries=4, backoff=2.0, record=None, replay=None):
        self.retries, self.backoff = retries, backoff
        self.record = Path(record) if record else None
        self.replay = Path(replay) if replay else None
        if self.record:
            self.record.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def key(url, data=None):
        h = hashlib.sha1((url + "\n" + (data.decode() if data else "")).encode()).hexdigest()[:16]
        host = urllib.parse.urlparse(url).netloc
        tag = HOST_TAGS.get(host, host.split(".")[0] or "x")
        if "esearch" in url or "esummary" in url:
            tag += "-" + ("esearch" if "esearch" in url else "esummary")
        return f"{tag}-{h}.json"

    def get(self, url, data=None, headers=None):
        name = self.key(url, data)
        if self.replay:
            f = self.replay / name
            if not f.exists():
                raise SourceFailed(f"no recorded response for {url} (expected {f.name} in {self.replay})")
            rec = json.loads(f.read_text(encoding="utf-8"))
            if rec.get("error"):
                raise SourceFailed(rec["error"])
            return rec["body"].encode("utf-8")
        err = None
        for k in range(self.retries):
            try:
                req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
                body = urllib.request.urlopen(req, timeout=90).read()
                self._save(name, url, data, body=body.decode("utf-8"))
                return body
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}"
                if e.code < 500 and e.code != 429:  # a bad request will not get better by waiting
                    break
            except Exception as e:  # noqa: BLE001  (timeouts, refused connections, DNS)
                err = f"{type(e).__name__}: {e}"
            if k < self.retries - 1:
                wait = self.backoff * (2 ** k)
                print(f"  {url[:70]}... {err}; retry in {wait:.0f} s", file=sys.stderr)
                time.sleep(wait)
        self._save(name, url, data, error=err)
        raise SourceFailed(err)

    def _save(self, name, url, data, body=None, error=None):
        if not self.record:
            return
        rec = {"url": url, "post": data.decode() if data else None}
        rec.update({"error": error} if error else {"body": body})
        (self.record / name).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    def pause(self, s):
        if not self.replay:
            time.sleep(s)


def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;)") or None


def quoted_or(names):
    names = [re.sub(r"\s+", " ", re.sub(r'\s*\([^)]*\)|"', " ", n)).strip() for n in names]
    names = list(dict.fromkeys(n for n in names if n))
    return "(" + " OR ".join(f'"{n}"' for n in names) + ")" if names else None


def db_names(region, research):
    data = json.loads((region / "data.json").read_text(encoding="utf-8"))
    names = []
    for x in data.get("databases", []):
        names += [x.get("label"), x.get("name")]
    names += research.get("databaseNames", [])
    return [n for n in dict.fromkeys(names) if n]


# ---- sources ------------------------------------------------------------------------------------------

def src_map(region, F):
    txt = "".join((region / f).read_text(encoding="utf-8") for f in ("data.json", "db-sources.json", "source-urls.json")
                  if (region / f).exists())
    dois = sorted({norm_doi(m) for m in re.findall(r"10\.\d{4,9}/[^\s\"'<>\]]+", txt)})
    return None, [{"doi": d} for d in dois]


def src_dash(F, affs):
    q = ("query S($q:String,$n:Int,$o:Int){searchContent(query:$q,size:$n,offset:$o)"
         "{total items{title contentType year journal doi url publishedDate authors{affiliation}}}}")
    items, off = [], 0
    while True:
        body = json.dumps({"query": q, "variables": {"q": "", "n": 100, "o": off}}).encode()
        d = json.loads(F.get("https://dash.ohdsi.org/graphql", body, {"Content-Type": "application/json"}))
        page = d["data"]["searchContent"]
        items += page["items"]
        if not page["items"] or len(items) >= page["total"]:
            break
        off += 100
        F.pause(0.4)
    keys = [a.lower() for a in affs]
    out = []
    for i in items:
        local = sorted({EMAIL.sub("", x["affiliation"]).strip() for x in (i.get("authors") or [])
                        if x.get("affiliation") and any(k in x["affiliation"].lower() for k in keys)})
        if local:
            out.append({"doi": norm_doi(i.get("doi")), "title": i.get("title"), "journal": i.get("journal"),
                        "year": i.get("year"), "type": i.get("contentType"), "local_affs": local})
    return len(items), out


def src_pubmed(F, query):
    q = urllib.parse.urlencode({"db": "pubmed", "term": query, "retmax": 2000, "retmode": "json"})
    res = json.loads(F.get(EUTILS + "esearch.fcgi?" + q))["esearchresult"]
    ids = res["idlist"]
    out = []
    for k in range(0, len(ids), 150):
        chunk = ids[k:k + 150]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "json"})
        summ = json.loads(F.get(EUTILS + "esummary.fcgi?" + q))["result"]
        for pid in chunk:
            r = summ.get(pid) or {}
            aid = {a.get("idtype"): a.get("value") for a in r.get("articleids", [])}
            out.append({"pmid": pid, "pmcid": aid.get("pmc"), "doi": norm_doi(aid.get("doi")), "title": r.get("title"),
                        "journal": r.get("source"), "year": (r.get("pubdate") or "")[:4], "pubtypes": r.get("pubtype", [])})
        F.pause(0.4)
    return int(res.get("count", len(ids))), out


def src_epmc(F, query):
    out, cursor = [], "*"
    while True:
        q = urllib.parse.urlencode({"query": query, "format": "json", "pageSize": 200, "cursorMark": cursor,
                                    "resultType": "lite"})
        d = json.loads(F.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + q))
        for r in d.get("resultList", {}).get("result", []):
            out.append({"pmid": r.get("pmid"), "pmcid": r.get("pmcid"), "doi": norm_doi(r.get("doi")),
                        "title": r.get("title"), "journal": r.get("journalTitle"), "year": r.get("pubYear"),
                        "pubtypes": [r.get("pubType")] if r.get("pubType") else []})
        nxt = d.get("nextCursorMark")
        if not nxt or nxt == cursor or not d.get("resultList", {}).get("result"):
            return d.get("hitCount"), out
        cursor = nxt
        F.pause(0.4)


def enrich(F, recs):
    """Fill PMID and PMCID for records found by DOI only (NCBI id converter), then PubMed titles and types."""
    need = [r for r in recs if r.get("doi") and not (r.get("pmid") and r.get("pmcid"))]
    for k in range(0, len(need), 100):
        chunk = need[k:k + 100]
        q = urllib.parse.urlencode({"ids": ",".join(r["doi"] for r in chunk), "format": "json",
                                    "tool": "ohdsi-regional-map", "idtype": "doi"})
        d = json.loads(F.get("https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?" + q))
        by = {norm_doi(x.get("doi")): x for x in d.get("records", [])}
        for r in chunk:
            x = by.get(r["doi"]) or {}
            if x.get("pmid") and not r.get("pmid"):
                r["pmid"] = str(x["pmid"])
            if x.get("pmcid") and not r.get("pmcid"):
                r["pmcid"] = x["pmcid"]
        F.pause(0.4)
    for r in recs:
        if r.get("doi") and not r.get("pmid"):
            q = urllib.parse.urlencode({"db": "pubmed", "term": f'{r["doi"]}[aid]', "retmode": "json"})
            ids = json.loads(F.get(EUTILS + "esearch.fcgi?" + q))["esearchresult"]["idlist"]
            if len(ids) == 1:
                r["pmid"] = ids[0]
            F.pause(0.35)
    miss = [r for r in recs if r.get("pmid") and not (r.get("title") and r.get("pubtypes"))]
    for k in range(0, len(miss), 150):
        chunk = miss[k:k + 150]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(r["pmid"] for r in chunk), "retmode": "json"})
        res = json.loads(F.get(EUTILS + "esummary.fcgi?" + q))["result"]
        for r in chunk:
            x = res.get(r["pmid"]) or {}
            r.setdefault("title", x.get("title"))
            r.setdefault("journal", x.get("source"))
            if not r.get("year") and (x.get("pubdate") or "")[:4].isdigit():
                r["year"] = int(x["pubdate"][:4])
            r["pubtypes"] = r.get("pubtypes") or x.get("pubtype", [])
            if not r.get("pmcid"):
                r["pmcid"] = next((a["value"] for a in x.get("articleids", []) if a.get("idtype") == "pmc"), None)
        F.pause(0.4)


# ---- main ---------------------------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 epilog="See the module docstring (top of this file) for research.json and the output.")
    ap.add_argument("region", type=Path, help="region folder (with data.json and research.json)")
    ap.add_argument("--sources", default=",".join(ALL_SOURCES), help="comma-separated, from map,dash,pubmed,epmc (default: all)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--fixtures", type=Path, metavar="DIR", help="replay recorded responses from DIR (no network)")
    g.add_argument("--record", type=Path, metavar="DIR", help="save every response in DIR, for later --fixtures runs")
    ap.add_argument("--out", type=Path, metavar="DIR", help="output folder (default REGION/research)")
    ap.add_argument("--allow-partial", action="store_true", help="exit 0 even if a source failed (the failure is still recorded)")
    ap.add_argument("--no-enrich", action="store_true", help="skip the NCBI lookups that fill PMIDs, PMCIDs and titles")
    ap.add_argument("--retries", type=int, default=4, help="tries per request before a source counts as failed (default 4)")
    ap.add_argument("--date", help="date in the file names (default today, YYYY-MM-DD)")
    a = ap.parse_args(argv)

    region = a.region.resolve()
    research = regionio.read_research(region, need=("country", "pubmedAffiliation", "dashboardAffiliation"))
    wanted = [s.strip() for s in a.sources.split(",") if s.strip()]
    bad = [s for s in wanted if s not in ALL_SOURCES]
    if bad:
        ap.error(f"unknown source(s) {bad}; use {','.join(ALL_SOURCES)}")
    F = Fetcher(retries=a.retries, record=a.record, replay=a.fixtures)
    today = a.date or dt.date.today().isoformat()

    names = db_names(region, research)
    queries = {"pubmed": f'{OMOP_PUBMED} AND {research["pubmedAffiliation"]}',
               "epmc": f"{OMOP_EPMC} AND {quoted_or(names)}" if names else None,
               "dash": "author affiliation contains: " + ", ".join(research["dashboardAffiliation"])}

    recs, by_key = [], {}

    def add(src, r):
        if str(r.get("year") or "").isdigit():
            r["year"] = int(r["year"])
        keys = [k for k in (("doi", r.get("doi")), ("pmid", r.get("pmid"))) if k[1]]
        if not keys:
            keys = [("title", re.sub(r"\W+", "", (r.get("title") or "").lower())[:80])]
        rec = next((by_key[k] for k in keys if k in by_key), None)
        if rec is None:
            rec = {"sources": []}
            recs.append(rec)
        if src not in rec["sources"]:
            rec["sources"].append(src)
        for f, v in r.items():
            if v and not rec.get(f):
                rec[f] = v
        for k in keys + [("doi", rec.get("doi")), ("pmid", rec.get("pmid"))]:
            if k[1]:
                by_key[k] = rec

    status = {}
    runners = {"map": lambda: src_map(region, F), "dash": lambda: src_dash(F, research["dashboardAffiliation"]),
               "pubmed": lambda: src_pubmed(F, queries["pubmed"]), "epmc": lambda: src_epmc(F, queries["epmc"])}
    for s in ALL_SOURCES:
        if s not in wanted:
            continue
        if s == "epmc" and not queries["epmc"]:
            status[s] = {"ok": False, "error": "no database names in data.json or research.json"}
            continue
        print(f"{SOURCE_NAMES[s]} ...", file=sys.stderr)
        try:
            total, found = runners[s]()
        except SourceFailed as e:
            status[s] = {"ok": False, "error": str(e)}
            print(f"  {s}: FAILED ({e})", file=sys.stderr)
            continue
        except (KeyError, ValueError, TypeError) as e:  # an answer we cannot read is a failure too
            status[s] = {"ok": False, "error": f"unexpected answer ({type(e).__name__}: {e})"}
            print(f"  {s}: FAILED ({status[s]['error']})", file=sys.stderr)
            continue
        for r in found:
            add(s, r)
        status[s] = {"ok": True, "count": len(found)}
        if total is not None:
            status[s]["hitCount" if s != "dash" else "itemsScanned"] = total

    if recs and not a.no_enrich:
        try:
            enrich(F, recs)
            status["enrich"] = {"ok": True}
        except (SourceFailed, KeyError, ValueError) as e:
            status["enrich"] = {"ok": False, "error": str(e)}
            print(f"  enrich: FAILED ({e})", file=sys.stderr)

    known = set()
    pf = region / "publications.json"
    if pf.exists():
        for p in json.loads(pf.read_text(encoding="utf-8")).get("papers", []):
            known |= {x for x in (norm_doi(p.get("doi")), str(p.get("pmid") or "")) if x}
    for r in recs:
        if norm_doi(r.get("doi")) in known or str(r.get("pmid") or "") in known:
            r["known"] = True
    recs.sort(key=lambda r: (str(r.get("year") or ""), r.get("title") or ""), reverse=True)
    for i, r in enumerate(recs, 1):
        r["cid"] = f"c{i:04d}"
    recs = [{"cid": r.pop("cid"), **r} for r in recs]

    failed = {s: v["error"] for s, v in status.items() if not v["ok"]}
    out = {"date": today, "region": research["country"], "complete": not failed, "queries": queries,
           "sources": status, "candidates": recs}
    outdir = a.out or region / "research"
    outj = outdir / f"PUBLICATIONS-CANDIDATES-{today}.json"
    regionio.write_text(outj, json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    lines = [f"# Publication candidates, {research['country']}, {today}", "",
             "Leads only: check each one in the paper itself (regional-map/research/PAPER-CHECK-BRIEF.md).", ""]
    if failed:
        lines += ["**INCOMPLETE: " + ", ".join(f"{s} FAILED ({e})" for s, e in failed.items())
                  + ". Rerun before trusting the counts.**", ""]
    for s, v in status.items():
        what = SOURCE_NAMES[s] + (f" (`{queries[s]}`)" if s in ("pubmed", "epmc") and queries.get(s) else "")
        if v["ok"]:
            extra = (f" (hitCount {v['hitCount']})" if "hitCount" in v else
                     f" of {v['itemsScanned']} items scanned" if "itemsScanned" in v else "")
            lines.append(f"- {what}: {v.get('count', 'done')}{extra}")
        else:
            lines.append(f"- {what}: FAILED ({v['error']}) — 0 here does NOT mean no papers")
    lines += [f"- Merged candidates: {len(recs)}" + (f", {sum(1 for r in recs if r.get('known'))} already in publications.json"
                                                     if known else ""), "", "| Sources | Count |", "|---|---|"]
    for k, v in collections.Counter("+".join(sorted(r["sources"])) for r in recs).most_common():
        lines.append(f"| {k} | {v} |")
    regionio.write_text(outj.with_suffix(".md"), "\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nWrote {outj} and {outj.with_suffix('.md').name}", file=sys.stderr)
    if failed:
        print("\n" + "!" * 72 + "\n" + "\n".join(
            f"! {s}: FAILED ({e}). 0 papers from {s} does NOT mean there are none." for s, e in failed.items())
            + "\n! Rerun later (or with --sources " + ",".join(failed) + ").\n" + "!" * 72, file=sys.stderr)
        if not a.allow_partial:
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
