# Source kinds: what a regional OMOP map should cover

A checklist of the kinds of sources behind a regional OMOP landscape map, with the EU-wide and international
sources already filled in. The national column is empty on purpose: each country fills it in.

## How to use

1. Copy this file into your region's research folder as `SOURCE-EQUIVALENTS.md`.
2. Fill in the "National equivalent" column: the body, its public URL, how sure you are (high / medium / low)
   and whether a quick site search finds OMOP on it ("no" means nothing found, not proof of absence).
   Search in the national language as well as English. Brief (c) in
   [`RESEARCH-PLAYBOOK.md`](RESEARCH-PLAYBOOK.md) does this with a research agent.
3. Do this **before** the research on organisations and initiatives, so every agent uses the same kinds of
   sources and the same grades.
4. Turn every open cell (no equivalent found, more than one candidate, low confidence) into an entry in
   `region.json` `extraQuestions`, and ask the regional contact (see the questions at the end).
5. Note moved or dead addresses and sites that block automated requests (open those in a browser before
   publishing).

Grades are the A–E source trust grades (A 95, B 85, C 70, D 60, E 50); see
[`RESEARCH-PLAYBOOK.md`](RESEARCH-PLAYBOOK.md#shared-rules-block) and the `factGrades` row in
[`../README.md`](../README.md#files-in-a-region-folder). A grade rates the source, not whether it supports
the claim: a project record proves the project and its partners, rarely the OMOP use.

What it gives the map: **orgs** = organisations on the rim; **init** = initiatives; **db** = OMOP databases;
**papers** = publications; **status** = an organisation's OMOP status or a database's maturity level.

## Checklist

| # | Kind of source | What it gives the map | EU-wide or international source | National equivalent (fill in) | Usual grade |
| --- | --- | --- | --- | --- | --- |
| 1 | Federated OMOP data network: data partners | orgs, init, db, status (`network` level) | EHDEN data partner list (ehden.eu/datapartners); EHDEN descriptive papers in journals | Partners from {COUNTRY} on the list; their own news on joining | A (list, paper); B (partner's own news) |
| 2 | Certified OMOP service companies | orgs (services, consultancy), init | EHDEN SME business directory (country filter) | National companies listed; their own case-study pages | A (directory); B (own site); D (marketing pages) |
| 3 | Regulator's real-world evidence network | orgs, init, db, status | DARWIN EU data network page (darwin-eu.org); EMA "DARWIN EU Data Partners onboarded" list (PDF on ema.europa.eu); DARWIN EU study reports | National data partners and their databases | A |
| 4 | Real-world data catalogue | db (size, years, CDM, access), orgs (holders) | HMA-EMA RWD catalogue (catalogues.ema.europa.eu, country filter; the "data flows and management" tab shows the common data model) | Data sources with country = {COUNTRY}; note entries marked outdated | A (but check the date: an entry can predate the OMOP conversion) |
| 5 | EU-funded projects | init, orgs (partners) | CORDIS project records (search "OMOP", then country); IHI / IMI project pages and deliverables; EC project pages | National partners in each project; national co-funding | A (record, deliverable); B (project site). Proves partnership, not OMOP use |
| 6 | EU health data space | orgs (HDAB), init (pilots) | EHDS regulation and HealthData@EU pilot pages (concepts: Health Data Access Body, secure processing environment) | Body designated, or tasked to prepare, as the national Health Data Access Body (HDAB); bodies studying secure processing environments | A (law, government decision); B (agency pages) |
| 7 | OHDSI community activity | orgs, init, papers, status | OHDSI community dashboard (dash.ohdsi.org, affiliation search); OHDSI symposium posters, showcases and community call slides (ohdsi.org); OHDSI forums | National OHDSI chapter or community pages; national OHDSI or OMOP symposium pages and agendas | B (posters, showcases, own pages); speaker lists are context only |
| 8 | Peer-reviewed papers | papers, orgs (author affiliations), db (data used), status | PubMed (`{COUNTRY}[ad] AND OMOP`); Europe PMC full text (finds OMOP in methods sections); journal pages | National journals and national-language papers | A (B for congress abstracts and posters) |
| 9 | Preprints, code and data | init, db, papers | GitHub (ETL repos, study packages), Zenodo, medRxiv / arXiv | Repos of national universities and hospitals | B |
| 10 | Trial and study registries | init, db (studies) | ClinicalTrials.gov; EU CTIS; EU PAS / HMA-EMA study register | National study registries | A when the record itself is read; D from search snippets only |
| 11 | Medicines agency | orgs | EMA (for DARWIN EU and EU PAS links) | National medicines agency; its RWD or EHDS tasks | A (official pages, reports) |
| 12 | Government and ministry | orgs, init (government assignments), status | European Commission pages | Ministry of health; government assignments, decisions and press releases (in {LANGUAGE}) | A |
| 13 | National e-health agency | orgs, init | n/a | National e-health agency (standards, terminology, national services); joint e-service companies of regions or municipalities | A (official reports); B (news) |
| 14 | National statistics and registers holder | orgs, db | n/a | Statistics office; holder of the national health registers (patients, prescriptions, cancer, causes of death); any study of mapping those registers to OMOP | A |
| 15 | Quality registers and registry centres | orgs, db | n/a | National quality registers and the centres that run them; disease-specific cancer registries | A (register pages); B (registry centre news) |
| 16 | Primary care data holders | orgs, db | HMA-EMA catalogue (country filter) | GP research databases, regional primary care databases, GP network research institutes | A (catalogue); B (own site) |
| 17 | University hospitals and their group | orgs, init, db, status | EHDEN and DARWIN EU lists (rows 1, 3) | Each university hospital; the national alliance or federation of university hospitals; universities and medical faculties | B (own site); A (papers, lists) |
| 18 | Umbrella bodies | orgs (`memberOf`, `memberList`) | n/a | Associations of regions, municipalities or hospitals; patient umbrella; medical informatics society; industry associations (pharma, biotech, medtech); government life science office | B (own site, member list) |
| 19 | Research funders | orgs, init (funded OMOP work), status | CORDIS (EU funding); IHI calls | National research council, innovation agency, health research funder, cancer charity, strategic innovation programmes; their **award databases** | A (award page); B (news) |
| 20 | HTA and reimbursement bodies | orgs | EUnetHTA / EU HTA regulation pages | National HTA body; reimbursement and pricing body; regional councils for new medicines | A (official pages) |
| 21 | Public health institute and inspectorate | orgs | ECDC (context) | Public health agency; health care inspectorate (for EHDS supervision tasks) | A |
| 22 | Research data infrastructures | orgs, init | ELIXIR, BBMRI-ERIC, EUCAIM nodes (context) | National ELIXIR and BBMRI nodes, national data service, life science data centres, genomic medicine programmes, register research guidance sites | B; A for award pages |
| 23 | National-language government reports | orgs, init, db, status | n/a | Reports, assignments and consultations on OMOP, EHDS or health data reuse, found only by searching in {LANGUAGE} | A (official, government-commissioned) |
| 24 | Trade press | leads only | n/a | Health IT and life science trade titles | D; follow the link to the primary source and grade that instead |
| 25 | Vendors, blogs, social media, vacancies | leads only | Vendor pages, LinkedIn | National EHR vendors, consultancies, job ads mentioning OMOP | D |
| 26 | The node's own records | orgs, init, status | n/a | The node's dated meeting notes and trackers (not public) | C; an undated internal list is E |

A database that exists but is not shown to be in OMOP goes in the notes as context, not on the map. On a
first public-only map there are usually no C or E sources.

## Questions this raises for the regional contact

Standard questions for the person who asked for the map. Ask them early (a 15-minute call with the filled-in
table works well), and copy each one that stays open into `region.json` `extraQuestions` and the feedback
sheet. Replace the placeholders.

1. **HDAB.** Is {BODY} the body to show as the national Health Data Access Body, given that it is
   {designated / only tasked to prepare}?
2. **E-health.** Which is the main national e-health body: {BODY A}, {BODY B}, or both?
3. **University hospitals.** Is {GROUP} the right group of university hospitals, and does it have its own
   public page? Should the hospitals show as members of it, or of their regions?
4. **Primary care data.** There is {a national / no national} primary care database. Which primary care data
   ({DATABASE A}, {DATABASE B}, ...) matter most for OMOP?
5. **Quality registers.** Should the quality registers show one by one (about {N}) or through the registry
   centres that run them?
6. **Umbrella bodies.** Which umbrella bodies should be on the map ({ASSOCIATION OF REGIONS}, {PATIENT
   UMBRELLA}, {INDUSTRY ASSOCIATION}, ...), and with which member lists?
7. **Cross-border projects.** Do cross-border regional programmes (for example a Nordic or Benelux programme)
   belong on the map, or only EU and national work?
8. **Multinationals.** Do the national offices or registered entities of multinational companies belong on
   the map, or only organisations that hold or use data in {COUNTRY}?
9. **Sectors.** Is this grouping of categories into sectors right ({CATEGORY} → {SECTOR})? Where do
   government, funders and associations go?
10. **Weak sources.** These items rest on one D or E source, or on conflicting sources: {LIST}. Can you
    confirm or correct them?
11. **Missing sources.** Which national sources are missing because the checklist has no row for them?
12. **Node and logo.** What name goes in the centre of the map, may we use the node's logo, and whose name
    (if any) goes in the byline? Is there anything about the forming node that must stay off the map?
13. **Feedback.** Who checks the map, and should the feedback sheet be shared with the organisations on it?
