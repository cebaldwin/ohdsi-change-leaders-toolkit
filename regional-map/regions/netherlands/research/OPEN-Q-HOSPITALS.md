# Open questions: hospitals, ICU and data nodes (researched 4 Dec 2026)

*Compiled by a Claude subagent from public online sources only. "Read in full" means the page or PDF text was read; "snippet" means only a search-engine summary was seen. Verify before publishing.*

Already known and not repeated here: research/HRDS.md (HRDS members, governance, HiX per hospital), research/OHDSI-ABSTRACTS-SWEEP.md (NICE / ICU posters, VieCuri rheumatology poster lead, EBMT posters), research/EU-PROJECTS-SWEEP.md.

---

## [regional] HRDS Zuidwest-NL

**Question:** Is OMOP the agreed HRDS data model, who builds the ETL, how far along is each hospital (Albert Schweitzer, Maasstad, Franciscus Gasthuis & Vlietland, Ikazia, IJsselland, Erasmus MC)? Which research environment is used? Do the hospitals use ChipSoft HiX?

**Status:** Needs a person

**Findings:**
- hrds.nl does not mention OMOP, a common data model, ETL, HiX or a named research environment (DRE platform). Its newest dated items are from 7 May 2025 and 22 May 2024; no news after Sept 2026 (https://hrds.nl/, read in full, read 4 Dec 2026).
- No public source links OMOP to BeterKeten, HRDS, Maasstad, Albert Schweitzer or Franciscus (web search, snippets, read 4 Dec 2026). This repeats the HRDS.md finding: the only public OMOP mention is the 2025 data steward vacancy.
- Erasmus MC has its own "Erasmus MC OMOP database" in the Medical Informatics department (vacancy "Data Engineer OMOP Research database", deadline 25 Mar 2025). The vacancy names no source systems (no HiX) and no regional hospitals (https://academictransfer.com/350111, read in full, read 4 Dec 2026).
- Research environment: Erasmus MC's Research Suite offers myDRE (anDREa consortium: Radboudumc, Erasmus MC, UMC Utrecht) (https://erasmusmc.nl/en/research/research-suite, snippet, read 4 Dec 2026). Whether HRDS uses myDRE is not found online.
- HiX: covered in HRDS.md (Erasmus MC, Franciscus, Maasstad/Ikazia confirmed by press; Albert Schweitzer and IJsselland inferred). Nothing new found.

**Ask:** HRDS programme leader (Dr. Natalie Terzikhan, named on hrds.nl per HRDS.md) or the HRDS regional data steward (employed by Stichting BeterKeten); on the Erasmus MC side, the OKR 1 team can say what Erasmus MC does for the other hospitals.

**Map impact:** None (keep the current text; "publicly, OMOP appears only in the data steward vacancy" is still correct).

---

## [icu] ICU data in OMOP

**Question:** Do the NICE registry and the Dutch ICU Data Warehouse overlap, could they share one ETL? What is public about NICE and OMOP, and AmsterdamUMCdb in OMOP?

**Status:** Partly answered

**Findings:**
- Both Dutch ICU databases were **already converted to OMOP and published on the EHDEN portal by 2023**, each by a different researcher with its own ETL (WhiteRabbit/Rabbit-in-a-Hat/Usagi, DQD, validated by EHDEN): (1) the NICE minimal dataset (MDS): 1.3 million ICU admission records, 104 data items, all 80 Dutch ICUs; (2) the Dutch ICU Data Warehouse for COVID-19 (DIDWC19): 942 data elements (demographics, observations, device data, medication, lab) for 1,800 COVID-19 patients from the EHRs of 25 Dutch ICUs. Authors: Puttmann (Amsterdam UMC and NICE Foundation), de Groot, de Keizer, Cornet, Elbers, Dongelmans, Bakhshi-Raiez, "on behalf of The Dutch ICU Data Sharing Against COVID-19 Collaborators" (Puttmann et al., Int J Med Inform 176 (2023) 105104, https://pure.amsterdamumc.nl/ws/files/172043650/Assessing-the-fairness-of-databases-on-the-ehden-portal.pdf, PDF read in full, read 4 Dec 2026).
- Overlap: the paper itself names "the overlap in their content. Both used Dutch ICU data" as a limitation, and notes the FAIR scores differed "due to choices in the ETL to the OMOP CDM" (same source). So: same domain, partly the same ICUs, but different source types (NICE = registry summary per admission; DIDWC19 = full-admission EHR time series) and two separate ETLs. A shared ETL is not described; shared vocabulary mappings (Dutch ICU concepts to standard concepts) look the more realistic reuse. This last point is an inference.
- The map says the Dutch ICU Data Warehouse is "being mapped" (data holders list). Public sources show the COVID-19 version was mapped by 2023. The in-progress work may be a newer or wider version; to confirm.
- NICE in OMOP: 2022 paper "FAIRifying a Quality Registry Using OMOP CDM: Challenges and Solutions" (Stud Health Technol Inform, doi 10.3233/SHTI220476): 50 of 158 data elements could not be mapped to a standard code (https://pubmed.ncbi.nlm.nih.gov/35612098/, snippet, read 4 Dec 2026). Earlier OHDSI 2020 abstracts by Rowdy de Groot (https://www.ohdsi.org/wp-content/uploads/2020/10/Rowdy-de-Groot-de-Groot-Quality-registry-data-abstract.pdf, snippet, read 4 Dec 2026).
- NICE OMOP is still used: JAMIA Open 8(4):ooaf052, July 2025, "Using the OMOP CDM for a multi-registry ICU benchmarking federated analysis: lessons learned": NICE and a second LOGIC-consortium registry, 7 challenges, 4 from OMOP implementation choices (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12282983/, snippet, read 4 Dec 2026).
- AmsterdamUMCdb in OMOP: the open-source AMSTEL ETL and R package converts AmsterdamUMCdb (23,106 admissions, 2003–2016) to OMOP CDM 5.4. Built by Amsterdam UMC's Center for Critical Care Computational Intelligence (C4i), Amsterdam Medical Data Science, Stichting LaLa, Gaia Scientific and EHDEN (EHDEN listed as funder); maintainer Patrick Thoral, author Paul Elbers; DQD results dated March 2024 (https://amsterdamumc.github.io/AMSTEL, read in full, read 4 Dec 2026).

**Ask:** NICE Foundation (Ferishta Bakhshi-Raiez / Dave Dongelmans are the public authors) on whether the NICE OMOP database is refreshed; Amsterdam UMC C4i (Paul Elbers, Patrick Thoral) on the current state of the ICU Data Warehouse mapping and AMSTEL.

**Map impact:** Update facts on `icu`. Proposed text: "Two Dutch ICU sources were converted to OMOP with separate ETLs and published on the EHDEN portal by 2023: the NICE registry minimal dataset (1.3M ICU admissions, all 80 Dutch ICUs) and the Dutch ICU Data Warehouse for COVID-19 (1,800 patients, 25 ICUs). NICE's OMOP database was used in a federated ICU benchmarking study in 2025. AmsterdamUMCdb also has an open ETL to OMOP CDM 5.4 (AMSTEL, Amsterdam UMC with EHDEN). (Puttmann et al., Int J Med Inform 2023; JAMIA Open 2025; amsterdamumc.github.io/AMSTEL, read 4 Dec 2026)". Add `amc` as a member. Change the status to "Mapped (NICE, ICU DWH COVID-19, AmsterdamUMCdb); update in progress (ICU DWH, to confirm)".

---

## [pcnode] Nivel primary care data node

**Question:** Is it built on OMOP, did it start (target 6 Nov 2026)? Anything public on Nivel Zorgregistraties Eerste Lijn and OMOP?

**Status:** Needs a person

**Findings:**
- No public source on a Nivel primary care data node, its kickoff, or a link to OMOP (web searches in English and Dutch, snippets, read 4 Dec 2026).
- The HMA-EMA catalogue entry for the Nivel Primary Care Database answers "No" to "Has the data source been converted (ETL-ed) to a common data model?" (last updated 22 Jun 2026) (https://catalogues.ema.europa.eu/node/1108/data-flows-and-management, read in full, read 4 Dec 2026).
- Related, not OMOP: Nivel report "Samen werken aan herbruikbare zorgdata" (Overbeek & Bos, July 2026), part of a ZonMw pandemic preparedness FAIR impulse (project 10710462410003). Nivel improved the FAIRness of Nivel Zorgregistraties Eerste Lijn (metadata, FAIR data point, translated request form), then interviewed nine data holders (IVM, SFK, STIZON, Lareb, Vektis, Trimbos, DHD, Palga, NTS) in Feb–Apr 2026. Next steps: two workshops for data teams (the report says "juli en oktober 2027", probably a typo for 2026), a board-level exchange, and results shared with Health-RI and ZonMw. OMOP, OHDSI and "common data model" are not mentioned (https://www.nivel.nl/sites/default/files/bestanden/13483.pdf, PDF read in full, read 4 Dec 2026).

**Ask:** Nivel, team of Nivel Zorgregistraties Eerste Lijn (helpdesk zorgregistraties@nivel.nl is public); the report authors Lucy Overbeek and Isabelle Bos for the FAIR/workshop track.

**Map impact:** Update facts on `nivel`: "The Nivel Primary Care Database is not converted to a common data model (HMA-EMA catalogue, updated 22 Jun 2026, read 4 Dec 2026)." Optionally on `nivelws`: "Part of a ZonMw FAIR impulse; Nivel interviewed nine data holders including DHD and STIZON (Feb–Apr 2026) and shared the results with Health-RI (Nivel report, July 2026, read 4 Dec 2026)."

---

## [openehr] openEHR to OMOP (Maastricht)

**Question:** Who else in NL works on openEHR to OMOP (e.g. Nedap, Code24, UMCs, Nictiz)? Any public projects?

**Status:** Partly answered

**Findings:**
- Maastricht DataHub (Maastricht University) co-authors the main openEHR-to-OMOP paper: "Bridging openEHR and OMOP: Expanded Mappings and Systematic Analysis of Semantic and Structural Limitations in the OMOP CDM" (Kohler et al., arXiv 2607.27208, v2 11 Sep 2026). Author Prabash Galgane Banduge's affiliation is "Maastricht DataHub, Maastricht University". New Eos engine and OMOCL (OMOP Conversion Language); 196 openEHR archetypes mapped (all stable archetypes in the international CKM); 8.65% of primary concepts could not be linked to OMOP standard terminologies (https://arxiv.org/abs/2607.27208 and PDF, read in full for abstract and affiliations, read 4 Dec 2026).
- Health-RI's data station specification (working document, public consultation planned 2026) names openEHR, OMOP and FHIR as converging standards, describes OMOCL (submitted to the openEHR community for consultation in July 2025) and Eos as its Java reference implementation, and says RSO Zuid-Limburg has already moved legacy systems to openEHR in its region, so data stations can be built from openEHR with an ETL pattern (https://health-ri.github.io/data-station-specification/en/informatie/syntactisch, read in full, read 4 Dec 2026).
- HAIDAL (Health AI & Data Alliance Limburg) / DataHub Maastricht: LinkedIn posts describe a Data Station architecture combining openEHR (clinical data), OMOP (research) and Vantage6 (federated analytics), and a demo pipeline moving synthetic IBD data from openEHR (EHRbase) through Eos into OMOP with Achilles and ATLAS (search snippets of LinkedIn profiles https://nl.linkedin.com/in/tweyn, https://nl.linkedin.com/in/robertcmeza, https://nl.linkedin.com/in/mrj-groot, read 4 Dec 2026). Weak evidence: snippets only, no official HAIDAL page found.
- Nedap: uses openEHR as its main storage in Dutch elderly, disability and mental health care (snippet, https://www.computable.nl/?p=69489 and openehr.org industry partners, read 4 Dec 2026). No link to OMOP found.
- Code24 (now Cadasto): openEHR-based EHR; no link to OMOP found (snippet, same search, read 4 Dec 2026).
- Nictiz: its 2023 "Verkenning Standaarden voor informatiemodellen" compared eight standards including openEHR and OMOP CDM; the zibs 2.0 architecture (Nov 2025) names openEHR and FHIR as preferred international standards and says SNOMED and OMOP also apply (https://nictiz.nl/app/uploads/2023/07/Verkenning-Standaarden-voor-informatiemodellen-v1.01-1.pdf, https://nictiz.nl/app/uploads/2025/11/Architectuur-zibs-2.0-v1.0.pdf, snippets, read 4 Dec 2026). No Nictiz openEHR-to-OMOP work found.
- Kapitan et al., JMIR 2025;27:e66616 (TU Eindhoven, Maastricht co-authors): viewpoint on the openEHR/FHIR/OMOP convergence, arguing open-source ecosystems matter when choosing a standard (https://jmir.org/2025/1/e66616, snippet, read 4 Dec 2026).

**Ask:** Maastricht DataHub (Pascal Suppers is publicly named in HAIDAL posts, to confirm his role) on whether the IBD openEHR→OMOP pipeline is the MUMC+ route; Nictiz for the plug-a-thon link.

**Map impact:** Update facts on `openehr`: "Maastricht DataHub co-authors the new Eos/OMOCL openEHR-to-OMOP mappings (196 archetypes; arXiv 2607.27208, Sep 2026), and Health-RI's data station specification names Eos/OMOCL as the route from openEHR (as in South Limburg) to OMOP (health-ri.github.io, read 4 Dec 2026)." Change status from "Wanted" to "Tooling exists; Maastricht building (to confirm)". HAIDAL is a candidate only after confirmation.

---

## [ehden] EHDEN data partners (NL)

**Question:** Which Dutch databases were mapped, and are they still maintained?

**Status:** Partly answered

**Findings:**
- ehden.eu lists 10 Dutch partners but no database names: VieCuri; Equipe Zorgbedrijven; Amsterdam UMC; Lage Landen Foundation; NICE foundation; Stichting VUmc; EBMT; STIZON; IKNL; Ecraid and UMCU (https://www.ehden.eu/datapartners/, read in full, read 4 Dec 2026).
- Per partner (database, latest public sign of use):

| Partner | Database (evidence) | Latest public sign | Source |
|---|---|---|---|
| NICE | NICE registry MDS, 1.3M admissions | Federated benchmarking, JAMIA Open 2025 | Puttmann 2023 (read); PMC12282983 (snippet) |
| Amsterdam UMC / Stichting VUmc | Dutch ICU Data Warehouse COVID-19 (likely); AmsterdamUMCdb (AMSTEL). Which entry is which: to confirm | AMSTEL DQD March 2024 | Puttmann 2023; AMSTEL site (read) |
| Lage Landen Foundation | Probably "Stichting LaLa", a named collaborator on AMSTEL (AmsterdamUMCdb to OMOP). Inference from the name only; to confirm | as above | AMSTEL site (read) |
| IKNL | Netherlands Cancer Registry | DARWIN EU partner, refreshed 2–4 times a year | already in map |
| Equipe | ICHOM Hand and Wrist (Pulse) | OHDSI Global 2025 | already in map |
| EBMT | EBMT registry | OHDSI Europe posters 2023, 2024 | OHDSI-ABSTRACTS-SWEEP.md |
| VieCuri | Hospital EHR (HiX), RA cohort | RA study 2019–2023 data (see `hix`) | snippet |
| STIZON | Trusted third party for PHARMO data; database likely the PHARMO Data Network (inference). HMA-EMA catalogue: ConcepTION CDM 2.2 completed; **OMOP CDM 5.4 ETL "In progress", yearly**; record updated 19 Dec 2025 | 2025 catalogue entry | https://catalogues.ema.europa.eu/node/997/data-flows-and-management (read in full) |
| Ecraid and UMCU | Not found online | — | — |

- No public list of which Dutch EHDEN databases are still refreshed was found. The EHDEN portal (login needed) is the place to check.

**Ask:** EHDEN Foundation (Rotterdam) for the per-partner database list and last CDM refresh; STIZON/PHARMO on the OMOP 5.4 ETL; Ecraid/UMC Utrecht on their database.

**Map impact:** Update facts on `pharmo` (correction): current text says its catalogue entry "shows no common data model"; the catalogue page read 4 Dec 2026 says "PHARMO Data Network: converted to ConcepTION CDM 2.2 (completed); OMOP CDM 5.4 ETL in progress, yearly (HMA-EMA catalogue, updated 19 Dec 2025)". Update `stizon`: "Trusted third party that collects, links and pseudonymises PHARMO data (HMA-EMA catalogue, read 4 Dec 2026)." Update `lagelanden` only after confirming it is Stichting LaLa.

---

## [hix] HiX to OMOP (VieCuri)

**Question:** Anything public on VieCuri, ChipSoft HiX and OMOP; any other Dutch HiX→OMOP ETL work (SEIN, Erasmus MC, Amsterdam UMC, Isala)?

**Status:** Partly answered

**Findings:**
- A study abstract says anonymised EHRs from VieCuri Medical Center (Venlo) were processed with NLP and machine learning into a validated OMOP CDM database; 2,190 rheumatoid arthritis patients diagnosed 2019–2023, mean follow-up 3.3 years, dashboards in Power BI (https://synapsesocial.com/papers/W4399482539, search snippets only, page blocked with HTTP 429, read 4 Dec 2026). Journal, authors and the company doing the NLP not confirmed. This probably matches the OHDSI Europe 2024 poster 46 noted in OHDSI-ABSTRACTS-SWEEP.md.
- The abstract does not name HiX. VieCuri's use of HiX is from the data holders list only.
- No public source on ChipSoft and OMOP, or on a HiX-to-OMOP ETL at SEIN, Erasmus MC or Isala (searches "ChipSoft HiX OMOP ETL", "SEIN epilepsie OMOP HiX", "Erasmus MC HiX OMOP", snippets, read 4 Dec 2026). The Erasmus MC OMOP database vacancy names no source system (https://academictransfer.com/350111, read). Amsterdam UMC runs Epic, not HiX (NESTOR vacancy mentions Epic, snippet).

**Ask:** VieCuri (rheumatology and the data/innovation team behind the RA abstract); Erasmus MC Medical Informatics on whether its OMOP database is built from HiX.

**Map impact:** Update facts on `viecuri`: "Built an OMOP database from its EHR using NLP and machine learning; a study of 2,190 rheumatoid arthritis patients (2019–2023) used it (study abstract, to confirm)". Keep `hix` as is.

---

## [isala] Isala

**Question:** Anything public about Isala and OMOP?

**Status:** Not found online

**Findings:**
- No public source links Isala to OMOP or OHDSI (several searches, snippets, read 4 Dec 2026).
- Isala Zwolle has used CTcue (IQVIA) since 2015 to search structured and unstructured EHR data for quality and research, and has a data warehouse; Joris van Dijk is "kwartiermaker Clinical Data Intelligence". OMOP, FHIR and common data models are not mentioned (ICT&Health magazine 01-2023, https://www.icthealth.nl/magazine/editie-01-2023/isala-hergebruikt-primaire-zorgdata-voor-kwaliteit-en-onderzoek, read in full, read 4 Dec 2026).

**Ask:** Isala Clinical Data Intelligence team; the OKR 1 team (source of "trying out OMOP mappings", 30 Nov 2026).

**Map impact:** None (optionally add context: "Uses CTcue for EHR data reuse since 2015 (ICT&Health, 2023)").

---

## [stopped] Dutch organisations that tried OMOP and stopped (e.g. Santeon)

**Question:** Any public trace of Dutch hospitals or organisations that tried OMOP and stopped?

**Status:** Not found online

**Findings:**
- No public trace of Santeon in EHDEN or of Santeon declining OMOP (searches, snippets, read 4 Dec 2026). Santeon is not on the EHDEN partner list (https://www.ehden.eu/datapartners/, read).
- Santeon's own route: the Health Intelligence Platform (HIPS) on Nictiz zibs extended with Santeon "sibs", and FENIX (FHIR Enabled Node for Information eXchange) with a Dataset Generator that converts data into several standards; OMOP and EHDEN are not mentioned (Zorg & ICT, 10 Apr 2025, https://www.zorg-en-ict.nl/en/artikelen/santeon-ziekenhuizen-delen-blauwdruk-voor-databeschikbaarheid, read in full, read 4 Dec 2026).
- No other Dutch organisation with a public "stopped OMOP" story was found.

**Ask:** The two former Santeon colleagues shared with the OKR 1 team.

**Map impact:** Update facts on `santeon` (optional): "Its own data route is the Health Intelligence Platform on zibs plus Santeon 'sibs', and FENIX, a FHIR node whose Dataset Generator converts data into several standards (Zorg & ICT, Apr 2025, read 4 Dec 2026)." This supports the existing `santeonim` comparison idea (sibs/FHIR to OMOP).

---

## New map candidates

None that are clearly current and confirmed. Two leads, both best folded into existing items rather than added:
- **AMSTEL (AmsterdamUMCdb in OMOP CDM 5.4)**: Amsterdam UMC (C4i), Stichting LaLa, EHDEN; areas etl; status done (DQD 2024); source https://amsterdamumc.github.io/AMSTEL. Fold into `icu`.
- **HAIDAL / DataHub Maastricht data station (openEHR + OMOP + Vantage6)**: MUMC+ / Maastricht University; areas bridge, etl; status demo with synthetic IBD data; LinkedIn snippets only. Fold into `openehr` once confirmed.
