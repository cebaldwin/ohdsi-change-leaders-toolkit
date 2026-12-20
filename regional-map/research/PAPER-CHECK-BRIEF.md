# Brief: check candidate papers for a region's publications view

For checker agents (or people). You get a batch of candidate papers for a map of OMOP and OHDSI work in
{COUNTRY}. The candidates come from `tools/collect_publications.py` (PubMed, Europe PMC, the OHDSI
dashboard and the map's own citations): they are **leads only**. Decide for each paper, from the paper
itself, whether it belongs in the list and how {COUNTRY} took part.

Fill in the placeholders before you hand this brief to an agent: `{COUNTRY}`, `{REGION_FOLDER}`, the
batch file names, and `{GREP_TERMS}` (see "How to read each paper").

## Inclusion rule

Include a paper only if **all three** hold:

1. **Peer-reviewed journal article**: research articles and letters, methods and software papers, data
   resource profiles, published protocols, reviews, and conference proceedings papers (also 2-page short
   papers). **Exclude** conference abstracts and posters (also when printed in a journal supplement),
   preprints (medRxiv, arXiv, Research Square, SSRN), errata, editorials, comments and news.
2. **OMOP or OHDSI is part of the work**: data converted to or analysed in the OMOP CDM; OHDSI tools
   (ATLAS, HADES packages, Achilles, Data Quality Dashboard, Usagi, CohortDiagnostics,
   PatientLevelPrediction, CohortMethod, DARWIN EU R packages such as CDMConnector or
   IncidencePrevalence); an OHDSI, EHDEN or DARWIN EU network study; or the paper is about OMOP itself
   (mapping, vocabularies, CDM methods, standards). A mere citation of OMOP in the introduction or
   discussion does **not** count. Other common data models (Sentinel, PCORnet, i2b2, TriNetX, a national
   or project CDM) do **not** count unless OMOP is also used.
3. **A link to {COUNTRY} named in the article**, at least one of:
   - **Data from {COUNTRY} used**: a database from {COUNTRY} is a data source of the study (methods,
     data-source table, supplement).
   - **An organisation in {COUNTRY} among the authors**: an author affiliation is an organisation in
     {COUNTRY}. A company's office in {COUNTRY} counts; say so in `note`.

   An initiative (a network, project or funder) named as the paper's framework is recorded, but on its
   own it is **not** enough: the paper also needs data from {COUNTRY} or an author there.

Traps:

- National registers are often analysed **without** OMOP. Check that the data from {COUNTRY} itself was
  in OMOP; if not, say "author from {COUNTRY}, data not in OMOP" in `note`.
- In network papers a national database is often named **only** in the data-source table or the
  supplement. Look there before you decide "no data from {COUNTRY}". If the supplement cannot be read,
  say so in `note`.
- A database listed only in a feasibility step was not used. Record only databases actually used.

## Read the full text, not just the abstract

An earlier check read one paper in its abstract only and missed that the study used a national
database: the abstract named the network, the methods named the database. So:

1. Always run `paper_text.py` first. When it prints `READ: full text (PMC)`, decide from the full text,
   including tables, supplements and acknowledgements.
2. When it prints `READ: abstract only`, open the DOI (`https://doi.org/<doi>`) with your web-fetch tool
   and read the methods, data sources and affiliations at the publisher. If that works, set `read` to
   `"full text"` and `readFrom` to `"publisher"`.
3. Only when neither works, decide from what you could read and set `read` to `"abstract only"`. Never
   write "full text" for a paper you did not read in full. Papers marked "abstract only" are listed by
   `load_publications.py` for a recheck, and their confidence score is 10 lower until then.

## How to read each paper

From the repository root, for each candidate:

    python3 regional-map/tools/paper_text.py <PMCID or PMID or DOI> --region {REGION_FOLDER} > $SCRATCH/<cid>.txt
    grep -n -i -E '{GREP_TERMS}' $SCRATCH/<cid>.txt

`$SCRATCH` is your own temporary folder. The script prints PubMed metadata, the affiliations (no author
names), the abstract, the PMC full text with tables when there is one, a "LINES TO CHECK" list of lines
that name OMOP terms or the region's databases and organisations, and the `READ:` line. Build
`{GREP_TERMS}` from OMOP terms (`omop|ohdsi|darwin|ehden|common data model|data source`), the country and
its adjective, the main cities, and the national database names and abbreviations in the region's
`research.json` (`databaseNames`) and `data.json` (`databases`). Europe PMC may be down; do not rely on it.

## Input: `research/pubcheck/batch-<n>-in.json`

A JSON array of candidates, copied from `research/PUBLICATIONS-CANDIDATES-<date>.json` (`candidates`),
about 40 per batch, most recent years first. Skip candidates with `"known": true` (already in
`publications.json`) unless you are rechecking them.

```json
[{"cid": "c0003", "doi": "10.1000/xyz123", "pmid": "12345678", "pmcid": "PMC1234567",
  "title": "…", "journal": "…", "year": 2025, "sources": ["pubmed", "dash"]}]
```

## Output: `research/pubcheck/batch-<n>-out.json`

A JSON array with one object per candidate (all of them, included or not):

```json
{
  "cid": "c0003",
  "doi": "10.1000/xyz123",
  "pmid": "12345678",
  "url": null,
  "title": "…",
  "journal": "…",
  "year": 2025,
  "include": true,
  "exclude_reason": null,
  "type": "network study",
  "omop": "data in OMOP",
  "local": {
    "data": ["<database from {COUNTRY}, by name as written in the paper>"],
    "orgs": ["<organisation in {COUNTRY}, by name as written in the affiliation>"],
    "initiatives": ["<network, project or funder named as the framework, e.g. EHDEN>"]
  },
  "networkData": ["<network or European database used as a data source that is not from {COUNTRY}>"],
  "evidence": "Methods 2.1 and Table 1: … (paraphrase, or a quote of at most 25 words)",
  "read": "full text",
  "readFrom": "PMC",
  "checked": "19 Dec 2026",
  "note": null
}
```

- Record organisations, databases and initiatives **by name, as written in the paper** (for example
  "Example University Medical Centre", "Example Registry"), not as map ids. `load_publications.py` turns
  names into map ids with the region's `research/patterns.json`, so a paper checked before an
  organisation was on the map is picked up once it is.
- `networkData`: any database the study used that is run by a network or at European level (a
  European registry, a multinational database) and is not one of the {COUNTRY} databases in
  `local.data`, whether or not it is on the map. The loader asks whether to add such databases to the
  map; they must not get lost in a note.
- `type`: one of `network study` (several databases or sites), `single-database study`, `method`,
  `software tool`, `data resource profile`, `protocol`, `review`.
- `omop`: one of `data in OMOP`, `OHDSI tool used`, `about OMOP`.
- `exclude_reason` (when `include` is false): short, e.g. "conference abstract", "preprint", "OMOP only
  cited", "other CDM (Sentinel)", "no data or author from {COUNTRY}", "not found".
- `evidence`: where the link to {COUNTRY} and the OMOP use are shown (section, table, supplement).
  Required for included papers.
- `read`: `full text` or `abstract only`. `readFrom`: `PMC`, `publisher` or `abstract`.
- `checked`: the date you read the paper.
- `url`: only for a paper without a DOI or PMID (an https link to the paper).
- `note`: anything a reviewer should know (e.g. "database listed in feasibility, not in the results").
- **No author names** (organisations only) and **no e-mail addresses** in your output.

Keep going until every candidate in your batch has an object. Then reply with a short summary: counts
included and excluded, the reasons, the papers read in the abstract only, any database you recorded in
`networkData`, and any paper you are unsure about.

## After the checks

    python3 regional-map/tools/load_publications.py {REGION_FOLDER}
    python3 regional-map/tools/score_items.py {REGION_FOLDER}

A later batch file (or a `recheck` batch with a higher number) replaces earlier records with the same
`cid`, so a recheck of an "abstract only" paper is simply a new batch.
