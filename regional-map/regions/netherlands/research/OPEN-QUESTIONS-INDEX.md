# Open questions on the OMOP Landscape NL map: index

Started 4 Dec 2026. This file is the entry point for the map's open questions. Each question is either
researched online (notes in the `OPEN-Q-*.md` files linked below) or needs a person to answer it.
Build on this file: when a question is answered, record the answer in the topic file, update the map
(`src/mapdata.py`) only when there is a clear Dutch OMOP case, and add a change-log entry on the map.

## How to read the topic files

Each question has the same fields:
- **Status:** Answered, Partly answered, Needs a person, or Not found online.
- **Findings:** facts, each with its source and the date it was read.
- **Ask:** who to ask, when only a person can answer.
- **Map impact:** none, an update to an existing item, or a new initiative candidate.

## Topic files (online research)

| File | Covers (map ids) |
|---|---|
| [OPEN-Q-HOSPITALS.md](OPEN-Q-HOSPITALS.md) | regional (HRDS), icu, pcnode, openehr, ehden, hix, Isala, organisations that tried OMOP and stopped |
| [OPEN-Q-COHORTS-REGISTRIES.md](OPEN-Q-COHORTS-REGISTRIES.md) | ncc, ncdc, sophia, healthrewired, datanexus, cancerwatch, studyathon, registries not yet in OMOP |
| [OPEN-Q-EU-PROJECTS-1.md](OPEN-Q-EU-PROJECTS-1.md) | indicate, phems, prepare, pulse, h2o, capable, iderha, synthia |
| [OPEN-Q-EU-PROJECTS-2.md](OPEN-Q-EU-PROJECTS-2.md) | darwin, greg, umbrella, ueh, pioneer, digione, oncovalue |
| [EPIC-NL.md](EPIC-NL.md) | Epic EHR in NL and links to OMOP (epic, UMCs and hospitals on Epic, pipeline) |
| [PRIMARY-CARE-NL.md](PRIMARY-CARE-NL.md) | Primary care data and OMOP in NL (IPCI, PHARMO, Nivel, STIZON, GP networks, ICPC) |
| [OPEN-Q-FUNDERS-POLICY.md](OPEN-Q-FUNDERS-POLICY.md) | zonmwrwd, fairproms, hainl, funder links, unchecked EU projects on the OHDSI Europe page, policy statements |

## Questions that need a person (not researched online)

These depend on internal plans, contacts or decisions that are not public.

| Map id | Question | Ask |
|---|---|---|
| ibd | Why is Erasmus MC (Vantage6 node and OMOP data) not part of the IBD federated pilot? | A researcher in the pilot at UMCG or Maastricht UMC+; the OKR 1 team offered to ask |
| plugathon | Which partners join the Nictiz plug-a-thon (10 Mar 2027) from Maastricht and Groningen? | Nictiz; the OKR 1 team |
| mappings | Is UMC Utrecht using the shared Dutch mappings in its research data platform? How do we make sure NL uses the same mappings, and offer them? | UMC Utrecht research data platform team; the OKR 1 team to check. The second part is a node decision (OKR 3) |
| lumc | What support does LUMC want from the node? | LUMC's OMOP team |
| nivelws | Can OHDSI NL contribute to the next Nivel stakeholder workshop? | Nivel |
| santeonim | Can the node help Santeon compare its information model with OMOP? | The two Santeon contacts shared with the OKR 1 team (details with the team) |
| hix | Can VieCuri share its HiX ETL with other HiX hospitals, and would ChipSoft take part? | VieCuri's data team; ChipSoft. Online research checks only what is public |
| pipeline | Can VieCuri's HiX work join the reusable HiX and Epic pipelines, and which Epic hospitals (Groningen, Maastricht) take part? | Erasmus MC and Amsterdam UMC (pipeline leads); UMCG and Maastricht UMC+ |
| isala | Is Isala trying out OMOP mappings, and with whom? | Isala; the OKR 1 team raised it (30 Nov 2026) |
| hartwig | What OMOP work does Hartwig Medical Foundation do? | Hartwig Medical Foundation; Chris Baldwin raised it (3 Dec 2026). Online research checks HealthReWireD and DataNexus |
| epic (amc) | Is the Amsterdam hospital converting Epic Clarity data to OMOP (anonymous OHDSI forum post, Sep 2025) Amsterdam UMC? | Amsterdam UMC data team. See EPIC-NL.md |
| epic (umcg, mumc) | Do UMCG and Maastricht UMC+ extract from Epic Clarity or Caboodle, and would they reuse US Clarity/Caboodle to OMOP code? | UMCG and Maastricht UMC+ data teams. See EPIC-NL.md |

Several researched questions also end with "Needs a person" for the part that is not public; see the
**Ask** field in the topic files. The results summary below collects them.

## Results summary (4 Dec 2026)

Five research agents covered 36 questions and topics. **No new initiatives were added to the map**:
none of the findings was a clear, current Dutch OMOP initiative. Two weak candidates are kept here
until someone confirms them:
- **TREAT NL** eczema registry (Amsterdam UMC, ZonMw 2017–2023): one deliverable is titled "OMOP common data model". Ask Amsterdam UMC.
- **HAIDAL** (Limburg): an openEHR-to-OMOP demo seen only in LinkedIn snippets. Ask Maastricht UMC+.

The OHDSI Rehabilitation Workgroup (led by Erasmus MC and Radboudumc/HAN researchers) is an
international OHDSI workgroup and is recorded under PREPARE in the notes, not on the map.

### Applied to the map (4 Dec 2026)
| Item | Change | Evidence |
|---|---|---|
| pharmo | Status none → planned: OMOP v5.4 conversion in progress | HMA-EMA catalogue (updated 19 Dec 2025) |
| icu | Three sources in OMOP (NICE, ICU DWH COVID-19, AmsterdamUMCdb); Amsterdam UMC added as member | Int J Med Inform 2023 (read in full), JAMIA Open 2025, AMSTEL on GitHub |
| openehr | Mapping tooling exists (Eos/OMOCL), Maastricht DataHub co-author | arXiv Sep 2026, Health-RI data station spec |
| iderha | Janssen added as member; Lygature named in the text | CORDIS |
| capable | Question answered: no Dutch OMOP database, nothing still in use | CORDIS |
| ncdc, hainl, nivel, amc | New facts (public converter, connectathon, Nivel not in a CDM, AmsterdamUMCdb) | GitHub/Zenodo, RIVM, HMA-EMA catalogue |
| zin, healthri, nictiz | Policy signals that name OMOP | zorginstituutnederland.nl, health-ri.github.io, nictiz.nl |
| digione, sophia, healthrewired | Corrections (IQVIA's role; Maastricht Study not yet online; lead not named in source) | digicore-cancer.eu, Life 2024, Hartwig news |

### In the notes only (useful context, not map-worthy yet)
- DARWIN EU: no award published for the next Coordination Centre tender; only IPCI and IKNL are Dutch data partners.
- GREG, UMBRELLA, UroEvidenceHub, PIONEER, ONCOVALUE: partner roles and continuation details (OPEN-Q-EU-PROJECTS-2.md).
- PREPARE: Radboudumc brings intermittent claudication data (35,000 patients); NAALA's role not found.
- PALGA and DHD feed the Netherlands Cancer Registry, which IKNL holds in OMOP (indirect only).
- VieCuri: an NLP-built OMOP database (2,190 rheumatoid arthritis patients), from a search snippet only.
- Santeon's own route is zibs, Santeon "sibs" and FENIX (FHIR); no OMOP.
- EU projects on the OHDSI Europe page: GREGG = GREG; BigData@Heart, HONEUR, PV Clinical, FHIN and UHealthHub have no Dutch partners.

### Researched, but the rest needs a person
| Map id | Ask |
|---|---|
| regional (HRDS) | HRDS programme leader or data steward |
| pcnode | Nivel |
| indicate | The INDICATE sites (Amsterdam UMC, Erasmus MC, UMC Utrecht) |
| phems | Erasmus MC (Sophia Children's Hospital) |
| prepare, pulse | Erasmus MC rehabilitation / Xpert Clinics (Pulse mapping years and upkeep) |
| synthia | LUMC and Erasmus MC |
| ncc | NCC coordinators (data model, who maps each cohort) |
| healthrewired, datanexus, hartwig | Hartwig Medical Foundation |
| studyathon | OHDSI NL organisers (which databases took part) |
| cancerwatch | IKNL |
| darwin | Erasmus MC Coordination Centre or EMA |
| ueh | UroEvidenceHub (Dutch ProReg sites) |
| oncovalue | NKI-AVL and Rijnstate |
| zonmwrwd | Radboudumc (grant holder and title) |
| fairproms | The grant applicants (named at the 1 Dec meeting) |
| hainl | RIVM (which hospitals; contact address on rivm.nl) |
| isala, stopped | Isala; EHDEN (survey data on organisations that stopped) |
