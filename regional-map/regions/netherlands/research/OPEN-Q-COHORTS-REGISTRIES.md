# Open questions: cohorts and registries (researched 4 Dec 2026)

Compiled by a Claude subagent from public online sources only. Every fact has its URL and the date it was read. "Read in full" means the page or PDF text was read; "snippet" means only a search-result summary was seen. Background already in NCC.md, EU-PROJECTS-SWEEP.md and OHDSI-ABSTRACTS-SWEEP.md is not repeated.

## [ncc] Nederlands Cohorten Consortium (NCC)

**Question:** Will the NCDC OMOP tool and mappings be reused; federated or central analysis? Who maps Lifelines, HELIUS, the Twin Register, NEO, EPIC-NL and the Utrecht Health Project? Which PROMs do the cohorts share?

**Status:** Needs a person

**Findings:**
- The NCC page still names no data model and no federated set-up. It speaks of "aligned collection, harmonization, and pooling", and says the earlier pilot gathered the combined data "at a single secure location" (central). Data access is still per cohort, with a "one-stop-shop" planned. The latest dated item is the "Summer 2025 Edition" (a researcher started on 1 Aug 2025). No 2026 update on the infrastructure was found. Source: https://www.demaastrichtstudie.nl/netherlands-cohorts-consortium-ncc, read 4 Dec 2026 (page read in full).
- The NCDC tool can be reused. The OMOP converter (MaastrichtU-CDS/omop-converter, MIT licence) is public. Its last commit was 1 Mar 2026 ("Update smart mappings"); earlier commits in 2025 updated the mappings for the Doetinchem Cohort Study, LASA and the Maastricht Study. Source: https://github.com/MaastrichtU-CDS/omop-converter (GitHub API, read 4 Dec 2026). The Zenodo record (Jan 2026) says the approach can be transferred to other cohort harmonisation efforts. Source: https://zenodo.org/records/18316379 (snippet, read 4 Dec 2026).
- No public source says that NCC will reuse the tool, nor who will map Lifelines, HELIUS, NTR, NEO, EPIC-NL or the Utrecht Health Project. Not found online. Lifelines is still recorded as not converted to any common data model (EMA catalogue, "No", last updated 13/05/2025). Source: https://catalogues.ema.europa.eu/node/4083/data-flows-and-management, read 4 Dec 2026.
- PROMs: there is nothing beyond NCC.md section 7. No list of PROMs shared across the cohorts was found online.

**Ask:** The NCC Management Team at Maastricht UMC+ (main applicant): data model, federated or central analysis, and who does the ETL per cohort. Also LUMC (Leiden Longevity Study and NEO) and the Maastricht University group behind the omop-converter (the NCDC authors).

**Map impact:** None. The current text is accurate. Optionally add: "The NCDC OMOP converter is public on GitHub (MIT licence) and its mappings were still being updated in 2026 (github.com/MaastrichtU-CDS/omop-converter, read 4 Dec 2026)."

## [ncdc] Dementia cohorts in OMOP (NCDC)

**Question:** Does the federated set-up still run; is the OMOP tool public (GitHub)?

**Status:** Partly answered

**Findings:**
- The tool is public: https://github.com/MaastrichtU-CDS/omop-converter (MIT licence, created Sep 2022, last push 1 Mar 2026). Its README says it was "developed within the NCDC ... Memorabel project". It is a CLI that builds and fills an OMOP Postgres database from CSV, SPSS or SAS files. Source: GitHub API and README, read 4 Dec 2026.
- Work on the federated analyses continues. The companion repository https://github.com/MaastrichtU-CDS/ncdc-memorabel describes the Personal Health Train / vantage6 federated set-up across 9 cohorts. Its latest commits (18 Nov 2026) update federated R models for the Doetinchem cohort (for example "RPC_models_doetinchem_CS_mmse_sex.R"). Source: GitHub API and README, read 4 Dec 2026. This shows the analysis code is still being developed in late 2026. It does not prove that the vantage6 nodes run in production.
- A repository named MaastrichtU-CDS/vantage6-node-ncdc exists, last pushed Sep 2022. Source: GitHub search API, read 4 Dec 2026.
- The end of NCDC funding (July 2025) is still unconfirmed (see NCC.md [19]).

**Ask:** Maastricht University, Clinical Data Science (the MaastrichtU-CDS group; Mateus et al. are the paper authors): are the vantage6 nodes still live at the cohorts, and on which vantage6 version?

**Map impact:** Update facts on ncdc: "The OMOP converter is public on GitHub (MIT licence), and the federated analysis code (vantage6 / Personal Health Train) was still being updated in Nov 2026 (github.com/MaastrichtU-CDS/omop-converter and ncdc-memorabel, read 4 Dec 2026)." Status could change from "Done (paper 2024)" to "Paper 2024; analysis code still active 2026".

## [sophia] SOPHIA

**Question:** Does the federated OMOP database live on after Feb 2026? Are there OMOP versions of the Rotterdam Study and The Maastricht Study that NCC can reuse?

**Status:** Partly answered

**Findings:**
- The SOPHIA website has no statement on legacy, sustainability or a successor, and shows no dated news. Source: https://imisophia.eu/, read 4 Dec 2026. No other source on the database after the project was found online.
- Each cohort "set up, maintain[ed], and administer[ed]" its own node. Conversion started from "a minimum list of variables that were required for analysis", so it was probably a harmonised subset, not the whole cohort. Source: Delfin et al., Life 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC10890572/, read 4 Dec 2026 (first 100,000 of 112,000 characters read).
- **Correction:** In Table 1 of the same paper, the Maastricht Study has the footnote "Cohort not yet online in the SOPHIA federated database". For the Rotterdam Study and NOK Discovery, only clinical data is marked as available. Source: as above.
- Whether NCC can reuse these OMOP versions: not found online.

**Ask:** Erasmus MC (Rotterdam Study team) and Maastricht University (Maastricht Study / MaCSBio): is the SOPHIA OMOP node still up, and which variables does it cover?

**Map impact:** Update facts on sophia: replace "as these cohorts already have OMOP versions" with "The Rotterdam Study and NOK Discovery had clinical data online in OMOP; the Maastricht Study was listed but 'not yet online' when the paper was published (Delfin et al., Life 2024, pmc.ncbi.nlm.nih.gov/articles/PMC10890572, read 4 Dec 2026). Whether the database runs on after Feb 2026 is not stated."

## [healthrewired] HealthReWireD and [datanexus] DataNexus (and Hartwig)

**Question:** Do they use OMOP as data model? Which UMCs join next? Does Hartwig Medical Foundation publicly work on OMOP?

**Status:** Needs a person

**Findings:**
- HealthReWireD (Hartwig news, 12 Nov 2026) names no data standard: no OMOP, FHIR or zibs. It names a "minimale klinische dataset" agreed through a Delphi round, and the European Health Data Space as a driver. Partners: Oncomid, Hartwig and IKNL. Work starts in two Oncomid hospitals (not named); "several more centres" have signed up (not named). Hartwig pays for project management; the project manager also works for IKNL. First step 2027; target 2030. The article names no project lead. The main voices are Hilde Nienhuis and Robert Jan Kwakman (both UMC Utrecht); Miriam Koopman appears only in a link to an earlier interview, which was not read. Source: https://hartwigmedicalfoundation.org/health-rewired-versnelt-gepersonaliseerde-zorg-patienten-met-kanker/, read 4 Dec 2026 (read in full).
- DataNexus (Hartwig news, 12 May 2026, by Frank van Wijck) names no data model or standard. It is an NKI-AVL initiative with Hartwig. Clinical variables come from the hospital information systems through "a kind of questionnaire in front of the database" and go to Hartwig monthly. NKI-AVL is "in discussions with several university medical centers" (not named). Next comes better data quality, then national collaboration. Source: https://hartwigmedicalfoundation.org/en/datanexus-connects-clinical-and-genomic-data/, read 4 Dec 2026 (read in full).
- Hartwig and OMOP: no Hartwig page, paper or OHDSI abstract on OMOP was found. The only public link is that "Hartwig Medical Foundation" appears in the "OHDSI Collaborators" list of OHDSI's Our Journey 2026 (p. 15). Source: https://www.ohdsi.org/wp-content/uploads/2026/10/OurJourney-2026.pdf, read 4 Dec 2026. This list names organisations active in the community; it does not say they hold OMOP data, so the evidence is weak. Hartwig's "lerend gezondheidszorgsysteem" article (2 Nov 2026) calls for data standardisation ("We moeten allemaal dezelfde taal spreken") without naming a model. Source: https://hartwigmedicalfoundation.org/een-lerend-gezondheidszorgsysteem-kankeronderzoek/, read 4 Dec 2026.

**Ask:** Hartwig Medical Foundation (data team) and NKI-AVL (DataNexus): is OMOP the target model? IKNL (the HealthReWireD project manager) and Oncomid: which data model, and which hospitals join next?

**Map impact:**
- Update facts on hartwig: "Listed among the OHDSI collaborators in OHDSI's Our Journey 2026 (ohdsi.org, read 4 Dec 2026); no public OMOP project found."
- Update facts on healthrewired: the 12 Nov 2026 article does not name Miriam Koopman as lead. Either cite the earlier interview or change the sentence to "Hartwig funds the project management; the project manager also works at IKNL (Hartwig news, 12 Nov 2026, read 4 Dec 2026)."
- Keep "OMOP (to confirm)" on both initiatives.

## [cancerwatch] CancerWatch

**Question:** What do the OMOP pilots link; do PALGA and DHD (Dutch Hospital Data) data feed them?

**Status:** Partly answered

**Findings:**
- The work page says only that WP6 T6.4 creates "a blueprint for data linking, including a roadmap and technical guidelines", integrates population-based cancer registry data "with other health sources (like screening data)", and "includes pilots using the OMOP Common Data Model to achieve interoperability". No pilot registry or country is named. WP6 lead: Matthijs Sloep (IKNL). Source: https://cancerwatch.eu/our-work/, read 4 Dec 2026.
- The Dutch article names "IKNL en partners DHD en Palga" but gives them no role and does not mention OMOP. Source: https://www.oncologie.nu/nieuws/cancerwatch-wil-kwaliteit-en-actualiteit-van-kankerdata-verbeteren/, read 4 Dec 2026.
- Indirect link: PALGA and DHD data already feed the Netherlands Cancer Registry (NCR), which IKNL keeps in OMOP. New diagnoses come in daily "through PALGA"; patients without a biopsy are found by "a yearly coupling with LBZ" (DHD's national hospital register); "The data in the OMOP-CDM is updated a few times per year." Source: TARGET-EU Deliverable 3, Feasibility Assessment (EMA catalogue file, June 2026), IKNL/NCR entry, about p. 22, https://catalogues.ema.europa.eu/system/files/2026-06/TARGET-EU_Deliverable%203%20-%20Feasibility%20Assessment.pdf, read 4 Dec 2026 (PDF text extracted).
- Whether the CancerWatch OMOP pilots use PALGA or DHD data directly: not found online.

**Ask:** IKNL, WP6 lead Matthijs Sloep (publicly named as WP lead).

**Map impact:** Update facts on palga (and dhd): "PALGA pathology reports (daily) and the DHD hospital register LBZ (yearly) feed the Netherlands Cancer Registry, which IKNL holds in OMOP (TARGET-EU feasibility assessment, EMA catalogue, read 4 Dec 2026)." On cancerwatch, keep the open question. The pilots' scope is not public.

## [studyathon] OHDSI NL breast cancer study-a-thon

**Question:** Which Dutch databases took part (IPCI, Netherlands Cancer Registry/IKNL, others)? Is a second study-a-thon planned?

**Status:** Needs a person

**Findings:**
- OHDSI Europe 2025 booklet, poster 13: "Large scale characterisation of laterality stratified breast cancer patients: a Dutch network study" by Ross D. Williams et al. Poster 46: "Lessons learned from the OHDSI-NL study-a-thon on breast cancer" by Aniek F. Markus et al. "on behalf of OHDSI NL". The booklet gives titles and authors only: no databases, no affiliations, no abstracts. Source: OHDSI Europe 2025 programme booklet, https://drive.google.com/file/d/11Hr9ap8f6GBht_cg5_AtYnFDgsESUdCR/view (linked from https://www.ohdsi-europe.org/index.php/events-past-events-symposium-2025), read 4 Dec 2026 (PDF text extracted). The poster PDFs were not found online.
- Which databases took part: not found online. Searches for the poster title and author names returned nothing.
- Second study-a-thon: not found online. The OHDSI Europe 2026 booklet has no OHDSI NL study-a-thon. Source: https://www.ohdsi-europe.org/images/symposium-2026/Program_Booklet.OHDSI.Europe.2026.pdf, read 4 Dec 2026.

**Ask:** The poster authors at Erasmus MC and the OKR 1 team; IKNL for the NCR side.

**Map impact:** Update facts on studyathon: add the exact poster titles and the full author list as above (OHDSI Europe 2025 booklet, read 4 Dec 2026). Membership is unchanged until the databases are confirmed.

## [registries] Registries not in OMOP (DICA, PALGA, PHARMO, Lifelines)

**Question:** Any public sign of OMOP plans or pilots?

**Status:** Partly answered

**Findings:**
- **PHARMO: yes, an OMOP ETL is in progress. This contradicts the map.** The EMA catalogue entry "PHARMO Data Network" answers "Yes" to conversion to a common data model. It lists ConcepTION CDM v2.2 (ETL "Completed", every 6 months) and **OMOP CDM v5.4 (ETL status "In progress", every 12 months)**; last updated 19/12/2025. Source: https://catalogues.ema.europa.eu/node/997/data-flows-and-management, read 4 Dec 2026 (page read). OHDSI's Our Journey 2025 also lists "Pharmo" among the 17 Netherlands data sources "standardized to the OMOP Common Data Model" (as of Sept 2024), p. 31. Source: https://www.ohdsi.org/wp-content/uploads/2025/10/OurJourney-2025.pdf, read 4 Dec 2026.
- **Lifelines:** no sign. EMA catalogue: not converted ("No"), last updated 13/05/2025. Source: https://catalogues.ema.europa.eu/node/4083/data-flows-and-management, read 4 Dec 2026. Its only OMOP link is through NCC (see ncc).
- **DICA:** no OMOP project found. "DICA" appears in the OHDSI Collaborators list of Our Journey 2026 (p. 15). Source: https://www.ohdsi.org/wp-content/uploads/2026/10/OurJourney-2026.pdf, read 4 Dec 2026. Weak evidence: the list gives no country, so it may not be the Dutch DICA. DHD and Nivel are in the same list.
- **PALGA:** no OMOP project of its own found. It is an affiliated entity in CancerWatch, and its data feeds the OMOP version of the NCR (see cancerwatch).

**Ask:** PHARMO Institute (scope and timing of the OMOP v5.4 ETL); DICA (whether it is active in OHDSI); Lifelines (through the NCC).

**Map impact:**
- Update facts on pharmo, replacing the current fact: "Its HMA-EMA catalogue entry lists an OMOP CDM v5.4 conversion in progress (yearly ETL) next to a completed ConcepTION CDM (catalogue, last updated 19 Dec 2025, read 4 Dec 2026); OHDSI's Our Journey 2025 lists PHARMO among Dutch OMOP data sources." Suggest changing its status from "none" to "planned" or "etl in progress".
- Update facts on dica: "Listed among the OHDSI collaborators in OHDSI's Our Journey 2026 (read 4 Dec 2026); no OMOP project found." Keep status "none".
- Lifelines and PALGA: no change, apart from the PALGA fact under cancerwatch.

## New map candidates

None. No new, clear, current OMOP initiative in the Netherlands was found. The PHARMO OMOP v5.4 ETL is best recorded as a fact and status change on the existing `pharmo` node, not as a new initiative.
