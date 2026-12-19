# Research playbook: briefs for research agents

Reusable briefs for the research behind a new regional OMOP map. Give each brief to a research sub-agent
(for example a Claude Code sub-agent with web search), run them in parallel, and let each write one sourced
note into the region's `research/` folder. You then turn the notes into `data.json`, `region.json` and
`publications.json` (see [`../README.md`](../README.md) for every field).

The briefs were first written for the Swedish map (built in December 2026); they carry its process, not its
content.

## How to use

1. Fill in the placeholders in each brief:

   | Placeholder | Example |
   | --- | --- |
   | `{COUNTRY}` | Exampleland |
   | `{LANGUAGE}` | Examplish |
   | `{REGION_FOLDER}` | `~/my-node/region-exampleland` (kept outside this repository) |
   | `{NODE}` | OHDSI Exampleland |
   | `{DATE}` | 19 Dec 2026 |

2. Paste the **shared rules block** (below) into every brief where it says `{SHARED_RULES}`. A brief
   without it is incomplete: the rules are what make the notes of different agents fit together.
3. Run brief (c) first or alongside the others; see "Order of work and timing" at the end.
4. Read every note before you use it. Agents can be wrong in the same confident tone as when they are right.

## Shared rules block

Copy everything inside the block.

```text
SHARED RULES (apply to everything you write)

Sources and grades
- Every fact needs a source. Never invent figures, names, dates or links. If you cannot find something,
  write "Not found in public sources" and say where you looked.
- Give every source a grade and write the date you read it:
  A (95) Official record or peer-reviewed: registers and catalogues (EHDEN data partner list, DARWIN EU
         data network page and EMA's onboarded data partner list, HMA-EMA RWD catalogue,
         ClinicalTrials.gov), EU project records and deliverables (CORDIS, EC and IHI pages), research
         funder award pages, official government decisions and reports, peer-reviewed papers.
  B (85) The organisation's or project's own website, news or press release; public scientific output:
         OHDSI symposium posters, showcases and community call slides, conference abstracts, GitHub,
         Zenodo, preprints.
  C (70) The node's own dated records (meeting notes, trackers). Not public. Do not use unless given.
  D (60) Low-trust public pages: blogs, LinkedIn, vendor marketing or webinar pages, vacancy texts, trade
         press, and any record you saw only as a search snippet.
  E (50) Undated internal lists. Do not use unless given.
- A grade rates the source, not the claim. A project record proves the project and its partners; it
  rarely proves OMOP use. Say which claim each source supports.
- A record seen only as a search snippet is D until you open and read it.

The status rule (organisations)
- Status is `none` unless a source shows otherwise. Never guess a status.
- `active` when an A or B source shows one of: the organisation's own OMOP work; an author from the
  organisation on an included OMOP paper; partnership in an OMOP initiative; funding of OMOP work.
- `planned` when a source names the organisation in planned OMOP work.
- Otherwise `none`. Taking part in meetings, speaking at or sponsoring an event does not count on its
  own: record it as a fact, not as status.
- The rule is re-applied after the papers are loaded: an organisation with an author on an included paper
  can no longer be `planned` or `none`. `regional-map/tools/audit.py` checks this.

Verification
- `verify.level` is `public` for every item that comes from public sources only. Nothing is `confirmed`
  until someone involved has checked it.

Search
- Search in {LANGUAGE} as well as in English, with the national words for OMOP, common data model,
  health data, registers and the EHDS. On an earlier build the strongest single source was a
  national-language government report that English searches did not find.
- Note sites that block automated requests and addresses that moved or no longer resolve.

Privacy
- Name organisations, not people. Name a person only in a public role, and only when a public source names
  them in that role and the name is needed. No e-mail addresses, phone numbers or personal pages.
- Contacts are public contact or research-access pages only, never a person.

Doubts
- Record every doubt the moment you find it, not at the end: conflicting sources, an unconfirmed holder or
  partner, a search hit you could not open, and every judgement call (which body counts as the umbrella,
  how to group a category into a sector, whether a cross-border project or a multinational's national
  office belongs on the map, use of a logo). Write each as a question for the regional contact, ready for
  region.json extraQuestions and the feedback sheet: ["Topic", "Question?"].

Output
- Write one Markdown note to the file named in the brief. Start with the date, the scope and a numbered
  source list (| # | Source | URL | Grade | Date read |), then one entry per item in the format the brief
  gives, then a DOUBTS section with the questions. Field names follow data.json (see the regional-map
  README); refer to sources by their number.
```

## Entry formats

The briefs ask for entries in these shapes. Each maps onto a field in `data.json` (see
[`../README.md`](../README.md#datajson)).

**Organisation** → `orgs[]`

```text
### {Full name} ({short label})
- id: lower-case-word        - cat: {category id}       - city: {city}
- status: active | planned | none   (why, with source numbers)
- facts: one short sentence per fact, each ending with its source, e.g. "Data partner in EHDEN (S1, A)."
- memberOf: [{umbrella id}, source number, grade]   (only with a source)
- contact: {label}, {https link to a public contact or research-access page}
- verify: public; searched: "{what a public search found, or that it found nothing}"
```

**Initiative** → `initiatives[]`

```text
### {Name}
- id, label, phase: running | planned | ended, status: {free text}
- members: [organisation ids in {COUNTRY}], each with source number
- areas: aware | etl | study | bridge;  network: true if a federated data network
- desc: one or two sentences
- basis: [{source, grade}], best first; grade = best grade
- openTo: open | closed | unknown, reason, source, grade, link
- contact: {label}, {https link}
```

**Database** → `databases[]`

```text
### {Name}
- id, label, holders: [organisation ids] (or holderText)
- level: study | network | mapped | planned  (why, with source)
- sources: ehr_hosp | ehr_gp | icu | claims | pharmacy | labs | registry | cohort | trial | proms | genomics
- size, cdm, networks, studies, access: text, each with source number, or "Not found in public sources"
- basis: [{source, grade}]; grade = best grade
```

## The briefs

### (a) EU networks and projects with partners in {COUNTRY}

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only.

Task: find every EU-level or international network and project that works with the OMOP Common Data Model
(or OHDSI tools) and has a partner in {COUNTRY}. Check at least:
- EHDEN: the data partner list (ehden.eu/datapartners), the SME business directory (filter on {COUNTRY}),
  and EHDEN papers that list data partners.
- DARWIN EU: the data network page (darwin-eu.org) and EMA's PDF "DARWIN EU Data Partners onboarded"
  (latest year); DARWIN EU study reports that name data sources from {COUNTRY}.
- The HMA-EMA RWD catalogue (catalogues.ema.europa.eu), country filter {COUNTRY}: which data sources say
  OMOP in their common data model field.
- IHI / IMI and Horizon projects: search CORDIS for "OMOP" and "OHDSI", then filter on participants from
  {COUNTRY}; read the project page or deliverable for the OMOP link.
- EHDS and HealthData@EU pilots with partners from {COUNTRY}.
- Cross-border regional programmes (for example Nordic or Benelux ones) that use OMOP: list them, but flag
  them as a doubt (do they belong on the map?).
- OHDSI community presence: dash.ohdsi.org (affiliation search), OHDSI Europe symposium posters and
  showcases with authors from {COUNTRY}.
For each project, also list projects you checked that have partners from {COUNTRY} but no OMOP evidence,
and OMOP projects you checked with no partner from {COUNTRY}, so the next person does not search again.

Write the note to {REGION_FOLDER}/research/EU-NETWORKS.md with sections ORGANISATIONS (organisation entry
format), INITIATIVES (initiative entry format), DATABASES (database entry format, split into "Shown to be in
OMOP", "Planned or partly mapped" and "Exist but not shown to be in OMOP (context only)") and DOUBTS.

{SHARED_RULES}
```

### (b) National organisations and their OMOP status

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only. Another agent covers EU network lists (EHDEN, DARWIN EU, CORDIS, HMA-EMA
catalogue); use them only where a national source points to them.

Task: list the organisations in {COUNTRY} that matter for OMOP and give each its OMOP status under the
status rule. Work by category, and use {REGION_FOLDER}/research/SOURCE-EQUIVALENTS.md (if it exists) for
the national bodies:
1. Government, ministry and agencies (medicines agency, statistics office, registers holder, e-health
   agency, HTA and reimbursement bodies, public health institute, inspectorate, the (prospective) Health
   Data Access Body).
2. Research funders and innovation programmes (look in their award databases for OMOP awards).
3. Universities and research institutes.
4. University hospitals and other hospitals; regions or health authorities that run them.
5. Primary care data holders; quality registers and registry centres.
6. Research data infrastructures.
7. Companies: OMOP service providers, data platforms, EHR vendors, pharma with OMOP work in {COUNTRY}.
   Flag national offices of multinationals as a doubt.
8. Umbrella bodies: associations of regions, hospitals or municipalities, patient umbrellas, medical
   informatics society, industry associations. Give each umbrella's public member list (memberList:
   number of members, source) and which organisations on the map belong to it (memberOf).
9. The national OHDSI chapter or OMOP community, its events and its funded projects.
Search in {LANGUAGE} and English for "OMOP", "OHDSI", "common data model" plus each organisation's name.
Speakers, attendees and sponsors of OMOP events are facts, not status.

Write the note to {REGION_FOLDER}/research/ORGANISATIONS.md: a key-source table, then one organisation
entry per organisation grouped by category, then initiatives found on the way (initiative entry format),
then DOUBTS. End with a count per category and per status.

{SHARED_RULES}
```

### (c) Source equivalents

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only.

Task: fill in the "National equivalent" column of the source-kinds checklist. Copy
regional-map/research/SOURCE-KINDS.md from the OHDSI Change Leaders Toolkit to
{REGION_FOLDER}/research/SOURCE-EQUIVALENTS.md. For each row give:
- the national body or source (official name, an English name if it has one), or "none found";
- its public URL (an English page if there is one), and whether the URL returned a page today;
- confidence that it is the right equivalent: high, medium or low, with one line of reason (for example
  "role split over two bodies");
- "OMOP on site": yes (with the link) / no / not checked, from a quick site-restricted search in
  {LANGUAGE} and English.
Add rows for national sources that fit no existing row. List moved or dead addresses at the end.
Then write the questions for the regional contact: start from the standard questions in SOURCE-KINDS.md,
fill in the placeholders, and add one question for every row with low or medium confidence, more than one
candidate, or no equivalent.

{SHARED_RULES}
```

### (d) OMOP databases with details

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only.

Task: list every OMOP instance (a database in the OMOP CDM, not a project) held in {COUNTRY}, and for each
give, with a graded source per item:
- name, holder organisation(s), source data types (hospital EHR, GP EHR, ICU, claims, pharmacy, labs,
  registry, cohort, trial, PROMs, genomics; main one first);
- level: study (took part in an OMOP network study with results), network (reachable through a federated
  OMOP network such as EHDEN or DARWIN EU), mapped (data in the OMOP CDM), planned (conversion planned or
  under way). Say which source shows the level;
- size (persons) and years covered; CDM version; networks it is in; studies with results (title, year,
  link); how to get access (the holder's public data-access page).
Where to look: EHDEN data partner list and papers, DARWIN EU data network page and study reports, HMA-EMA
RWD catalogue ("data flows and management" tab: common data model), OHDSI posters and showcases, GitHub ETL
repositories, papers (PubMed, Europe PMC full text), the holders' own pages, national-language reports.
Write "Not found in public sources" for every item you could not find. Check the date of catalogue
entries: an entry may predate an OMOP conversion, and a listing may be years old. Where sources disagree
(one says mapped, another says not converted), give both and add a doubt.
A database that exists but is not shown to be in OMOP goes in a separate "context only" list.

Write the note to {REGION_FOLDER}/research/DATABASES.md (database entry format), then DOUBTS.

{SHARED_RULES}
```

### (e) Contact pages

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only.

Task: for each organisation and initiative in {REGION_FOLDER}/data.json (or in the research notes if
data.json is not filled in yet), find one public page where someone can get in touch about OMOP, data
access or research collaboration. Prefer, in this order: a research or data-access page; a project contact
page; the organisation's general contact page. Never a person's page, name, e-mail address or phone number.
Check that each link opens today.

Output, one line per item, ready for data.json:
| id | contact.s (label) | contact.u (https link) | kind (data access / project / general) | checked |
Write "Not found in public sources" where there is none. Write the note to
{REGION_FOLDER}/research/CONTACTS.md.

{SHARED_RULES}
```

### (f) Open-to-join status per initiative

```text
You are a research agent for an OMOP landscape map of {COUNTRY}, made for {NODE}. Today is {DATE}.
Use public web sources only.

Task: for each initiative in {REGION_FOLDER}/data.json (or the research notes), find whether a new
organisation from {COUNTRY} can still join:
- open: a public call, membership or onboarding page, or a statement that new partners are welcome;
- closed: the consortium is fixed (for example a funded project with a closed partner list), or it ended;
- unknown: no public source either way.
Give the reason in one line and the graded source with its link. A funded project's end date alone is a
reason for "closed" only if the source says no new partners join. Add a doubt for every "unknown" that the
regional contact could answer.

Output, one line per initiative, ready for data.json openTo:
| id | v (open / closed / unknown) | note | s (source) | g (grade) | u (link) |
Write the note to {REGION_FOLDER}/research/OPEN-TO-JOIN.md.

{SHARED_RULES}
```

### (g) Publications

Papers go through their own pipeline, not a free research brief:

1. Collect leads with [`../tools/collect_publications.py`](../tools/collect_publications.py) (PubMed,
   Europe PMC and the OHDSI community dashboard, for your country and national database names).
2. Check each paper in its text with the brief in [`PAPER-CHECK-BRIEF.md`](PAPER-CHECK-BRIEF.md), split
   over two or more agents.
3. Load the kept papers into `publications.json`, then re-apply the status rule to the organisations.

The collector fails loudly when a source is down (exit code 2, "FAILED" in its output): a failed source is
never "no papers". Rerun it later; only with `--allow-partial` go on without that source, and record it as an open
question and in "What this draft does not show yet".

## Order of work and timing

| Step | Briefs | Runs | Needs |
| --- | --- | --- | --- |
| 1 | (c) source equivalents | first, alone or alongside step 2 | nothing |
| 2 | (a) EU networks, (b) national organisations, (d) databases | in parallel | the filled-in checklist helps (b) |
| 3 | Merge notes into `data.json`; collect doubts into `extraQuestions` | by hand | step 2 |
| 4 | (e) contacts, (f) open-to-join, (g) publications | in parallel | the ids in `data.json` |
| 5 | Re-apply the status rule after papers are loaded; grades, scores, build, `checks.py` | by hand | step 4 |

On an earlier build (the Swedish map, December 2026), the source equivalents took about 7 minutes with one
agent, organisations and initiatives about 11 minutes with two agents, and paper checking about 6 minutes
with two agents. The whole map took about 1.5 hours of wall-clock time, most of it research and paper
checking. Run one agent after another and it takes several hours.

Keep a short log as you go (step, time, what worked from the toolkit, what needed new work), so the next
region starts from a better playbook.
