# NCC (Nederlands Cohorten Consortium)

**Full title:** Netherlands Cohorts Consortium (NCC); in Dutch, Nederlands Cohorten Consortium [1][2][5]

**In one line:** A national partnership of eleven Dutch prospective population cohorts (about 440,000 to 500,000 participants), led from Maastricht UMC+. In November 2025 it won more than €17 million from the NWO National Roadmap for Large-Scale Research Infrastructure to build a shared, harmonised cohort data infrastructure [1][2][3][4][6].

Last researched: 2026-12-03
Compiled by Claude subagent; verify before publishing.

**Name check:** The map uses "Nederlandse Cohorten Consortium". The sources use "Nederlands Cohorten Consortium" in Dutch (RIVM, the NCC flyer) and "Netherlands Cohorts Consortium" in English (NWO, the NCC page). Some press releases write "Netherlands Cohort Consortium" or "Dutch Cohorts Consortium" [1][3][5][6][7]. The 2021 NWO Roadmap lists it as "National Cohort Consortium (NCC)" [12]. All of these refer to the same consortium. Suggest using "Nederlands Cohorten Consortium (NCC)" on the map. Do not confuse it with the **Netherlands Consortium of Dementia Cohorts (NCDC)**, a separate, earlier dementia consortium that shares several cohorts and has already mapped its cohorts to OMOP (section 3) [15][18].

## 1. Key facts

| Item | Value | Source |
|---|---|---|
| Funder / programme | NWO, National Roadmap for Large-Scale Research Infrastructure (GWI/LSRI), 2025 round (the second round of Roadmap 2021). NWO funded eleven infrastructures for €197M in total in this round | [1][8][11] |
| Amount | More than €17 million for NCC | [4][6][7][10] |
| Announced | 3 November 2025. The plans were presented at an NCC symposium on 7 November 2025 | [1][6][7] |
| Lead | Maastricht UMC+ is the main applicant and hosts the NCC page and contact. NWO lists the main applicant's affiliation as Maastricht University / Erasmus MC | [1][2][4][13] |
| Partners named by NWO | Amsterdam UMC, LUMC, Maastricht UMC, RIVM, UMC Groningen, UMC Utrecht, VU Amsterdam | [1] |
| Governance | Consortium agreement signed in summer 2025, with a General Assembly, Strategic Board and Management Team | [2] |
| Duration | Not stated for NCC. Utrecht University says the roadmap funding covers "the next ten years". NWO's LSRI minimum is €10M over five years. Start date to confirm | [8][11] |
| Size | Flyer: more than 440,000 participants and over 50 years of data. MOLGENIS catalogue: 472,292 participants, 197,000 with samples. Press: "nearly 500,000" | [3][13][6] |
| Website | No stand-alone website. NCC page on the Maastricht Study site; NCC variable catalogue at Maastricht University; NCC entry in the MOLGENIS catalogue | [2][13][14] |
| Status (Dec 2026) | Funded and building. No public 2026 news on the infrastructure was found (to confirm start of the LSRI grant) | [1][2] |

**History:** NCC appears in the 2021 NWO Roadmap (Group Health Sciences, "Federated Dutch Cohort Infrastructure"), with Maastricht UMC+ as lead. EPIC-NL, NTR, HELIUS, ERGO (Rotterdam Study), Health-RI, BBMRI.nl and the Personal Health Train (PHT, Maastricht University) are listed alongside it there [12]. The NCC flyer (file in a 2024-09 folder) calls NCC a "new national collaboration structure" building on BBMRI-NL [3]. Before the grant NCC ran four pilots (COVID-19 and obesity history, sex-specific obesity trends, job-related health risks, national diabetes figures with the Diabetes Fonds) [2]. The COVID-19 pilot was published: nine NCC cohorts, 99,570 participants [28].

## 2. What it does

- Sets agreements between cohorts and institutions on new harmonised data collection, harmonising existing data for national analysis, and FAIR and GDPR-compliant data sharing [3].
- Builds a "state-of-the-art infrastructure, also for future data collection", with IT facilities for joint data analysis and privacy and security safeguards [1][8].
- Plans a "one-stop-shop" for data access across all cohorts. Today each cohort has its own access procedure [2].
- Research focus: chronic disease prevention and healthy ageing, multimorbidity (diabetes, cardiovascular disease, dementia, depression) and new health threats such as emerging infectious diseases [1][5][6].
- Plans linkage with CBS, PALGA, the Netherlands Cancer Registry (NKR) and other registries [2][13].
- Keeps a variable-level data catalogue across the 11 cohorts. Its domains so far: alcohol, anthropometry/body composition, depression, diabetes, diet, physical activity, sociodemographics [14].

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- No public NCC document names a data model. The NCC page talks only about "aligned collection, harmonization, and pooling" and "a technical infrastructure that enables advanced joint data analysis". An earlier pilot pooled data centrally at "a single secure location" [2]. The NCC catalogue and MOLGENIS entry name no CDM [13][14].
- The 2021 Roadmap vision for the Federated Dutch Cohort Infrastructure includes FAIRification, harmonisation, and an IT layer for "federated access, federated learning (AI), modelling and simulation", in alignment with Health-RI [12].
- **Strong precedent (NCDC):** The Netherlands Consortium of Dementia Cohorts mapped nine Dutch cohorts to the OMOP CDM with a Python ETL tool (MaastrichtU-CDS/omop-converter, MIT licence; PostgreSQL target; input CSV/SPSS/SAS). It ran federated analyses on the Personal Health Train [15][16][17][18]. Five of those nine are NCC cohorts: **Doetinchem Cohort Study, LASA, Leiden Longevity Study, The Maastricht Study, Rotterdam Study** [16]. The BMC Neurology paper also lists a Lifelines substudy (Memolife) among the NCDC cohorts, while the Zenodo record lists SMART and two EMIF-AD studies instead (to confirm which list is right) [16][18].
- NCDC findings: OMOP covered all the cohort data, but there were limits for cohort-specific fields and vocabulary scope. Harmonisation was done on a consortium-selected variable set (demographics, mortality, comorbidities, dementia/MCI diagnosis, cognitive tests, plasma biomarkers) [15][17].
- NCDC authors came from Maastricht University, MAASTRO, Maastricht UMC+, Amsterdam UMC, RIVM, Erasmus MC and LUMC. These overlap heavily with NCC partners [16]. The NCDC lead author presented the work on an OHDSI community call (24 Sep 2024) [17].
- NCDC was funded by ZonMw (Memorabel, Deltaplan Dementie) and Alzheimer Nederland, running from Sept 2018 to July 2025 (to confirm: from a search summary of the PMC full text, which could not be opened) [19].

**Not found (to confirm):**
- The "about 90% for OMOP" choice and LUMC's conversion of the Leiden Longevity Study come only from the OHDSI NL meeting of 1 Dec 2026. No public source confirms either. The LLS was already in OMOP for NCDC, so the LUMC work may extend that mapping (to confirm).
- No OMOP work was found for Lifelines. The EMA catalogue entry (May 2025) says Lifelines has **not** been converted to a common data model [20].
- No OMOP work was found for HELIUS, EPIC-NL, NEO, NTR or the Utrecht Health Project.
- Which federated platform NCC will use (PHT/vantage6, Health-RI services, or central pooling) is not stated.

**Inferred:** NCC's choice of OMOP would build on the NCDC pipeline from the same Maastricht group. Half of NCC's cohorts have already been through an OMOP ETL for NCDC, which explains why the consortium leans towards OMOP.

## 4. Dutch partners (member cohorts)

| Cohort | Host organisation | Start | Size | OMOP status | Source |
|---|---|---|---|---|---|
| Lifelines | Lifelines (Northern Netherlands; UMCG ethics and research office) | 2006 | 167,729 at baseline, three generations | Not converted (EMA catalogue, 2025); Memolife substudy possibly in NCDC (to confirm) | [2][20][21][18] |
| Rotterdam Study (ERGO) | Erasmus MC | 1989/1990 | 17,931 (2024 update) | Mapped to OMOP in NCDC | [2][22][16] |
| The Maastricht Study | Maastricht UMC+ (with Maastricht University) | 2010/2011 | about 9,200 | Mapped to OMOP in NCDC | [2][16] |
| HELIUS | Amsterdam UMC and GGD Amsterdam | 2011 | about 24,800 at baseline (six ethnic groups) | None found | [2][23][10] |
| LASA (Longitudinal Aging Study Amsterdam) | Amsterdam UMC (location VUmc) | 1992 | more than 5,000 | Mapped to OMOP in NCDC | [2][27][16][10] |
| EPIC-NL | UMC Utrecht (Julius Center; Prospect) and RIVM (MORGEN) | 1993 | about 40,000 | None found | [2][24][7] |
| NEO (Netherlands Epidemiology of Obesity) | LUMC (Clinical Epidemiology) | 2008 | 6,671 | None found | [2][26][9] |
| Netherlands Twin Register (NTR) | Vrije Universiteit Amsterdam | 1987/1990 | about 150,000 twins plus 120,000 relatives | None found | [2][6] |
| Leiden Longevity Study | LUMC (Molecular Epidemiology) | 2003 | about 944 nonagenarian siblings plus 2,415 offspring and partners | Mapped to OMOP in NCDC; LUMC converting for NCC (OHDSI NL meeting, 1 Dec 2026; to confirm) | [2][9][16] |
| Utrecht Health Project / Leidsche Rijn Gezondheidsproject (LRGP) | UMC Utrecht (Julius Center) with the Leidsche Rijn Julius health centres | 2000/2003 | more than 10,000 | None found. Note: it links cohort data to routine GP records, a natural OMOP candidate | [2][25][7] |
| Doetinchem Cohort Study | RIVM | 1987 | more than 7,500 | Mapped to OMOP in NCDC | [2][5][16] |

**Matches with the map:** Map members are LUMC, Amsterdam UMC, UMC Utrecht, UMCG, MUMC+, Erasmus MC and RIVM. All seven host cohorts [1][2]. Differences:
- **VU Amsterdam** (NTR host, named partner by NWO) is **not on the map** [1][6].
- **GGD Amsterdam** (HELIUS co-host) is **not on the map** [23].
- **Maastricht University** (co-host of the Maastricht Study; home of the NCDC OMOP converter and the Personal Health Train) is **not on the map** as an organisation [12][16].
- **Lifelines** is on the map with status "none" and no facts. It should be linked to NCC; there is no OMOP conversion yet [20].
- Erasmus MC is not in NWO's partner list, but it hosts the Rotterdam Study and NWO links the main applicant to it, so keeping it is right [1][22].
- The map text "at the UMCs (… Doetinchem …)" is inaccurate: the Doetinchem Cohort Study is run by RIVM, and NTR by VU Amsterdam [5][6].

## 5. Other partners

- **Diabetes Fonds:** partner in the NCC national diabetes pilot [2].
- **Alzheimer Nederland and ZonMw:** funders of NCDC, the OMOP precedent (to confirm) [19]. ZonMw is on the map.
- **MAASTRO (Maastro Clinic):** affiliation of the NCDC OMOP converter developers [16][17].
- No commercial partners were found.

## 6. Links to other initiatives

- **Health-RI:** The 2021 Roadmap says the national cohort infrastructure "will be set up with support from Health-RI" and that the federated IT layer will be organised "in cooperation and alignment with Health-RI" [12]. No current joint activity was found (to confirm).
- **BBMRI-NL / BBMRI-ERIC:** The flyer says NCC builds on BBMRI-NL [3]. The NCC page lists collaboration with BBMRI-ERIC [2].
- **ODISSEI:** listed as a collaborator on the NCC page [2]. The Roadmap aligns the cohort infrastructure with ODISSEI and CLARIAH [12]. ODISSEI's sister LSRI project in the same round, The Macroscope (Erasmus University Rotterdam), builds on ODISSEI [31].
- **EIRENE RI** (European exposome infrastructure) and **GECCO:** listed as collaborators on the NCC page [2]. The GECCO link is not explained (to confirm).
- **Personal Health Train (Maastricht University):** on the 2021 Roadmap next to NCC, and used for NCDC federated analyses [12][18].
- **MOLGENIS catalogue (UMCG):** NCC is registered there as a network [13].
- **EU cohort networks** (for example EUCAN-Connect, LifeCycle, EHDS): no NCC link was found (to confirm).
- **OHDSI:** The NCDC OMOP work was presented to the OHDSI community in 2024 [17]. No direct NCC–OHDSI link was found beyond the OHDSI NL meeting of 1 Dec 2026.

## 7. PROMs and questionnaire instruments (link to OKR 2)

- The NCC variable catalogue names these instruments: food frequency questionnaires (including a 178-item semi-quantitative FFQ), SQUASH, LAPAQ (LASA Physical Activity Questionnaire), CHAMPS and the Cambridge Physical Activity Index. Depression is listed as a "standardized questionnaire" without a name [14].
- The Maastricht Study used PHQ-9 and GAD-7 (with the MINI interview, DS14 and Big Five) [29].
- The Doetinchem Cohort Study round 8 questionnaire contains items that match RAND-36/SF-36 (general health, the mental health and vitality items), CES-D, the De Jong Gierveld loneliness scale and MOS sleep items. The questionnaire does not name the instruments; this identification is ours (to confirm) [30].
- The Maastricht Study site has a "Vragenlijsten Fase 2" page that was not read (to confirm its contents) [2].
- No list of PROMs shared across all 11 cohorts was found. Harmonised domains so far are lifestyle and phenotype variables (diet, physical activity, alcohol, depression, diabetes, anthropometry, sociodemographics) rather than classic clinical PROMs [14].
- **For OKR 2:** CES-D, PHQ-9, RAND-36/SF-36, SQUASH and the loneliness scale are survey instruments in OMOP's survey/measurement domain. They overlap with PROMOP and FAIR PROMs work only partly; that work focuses on clinical outcome PROMs (to confirm overlap).

## 8. Suggested map entry

- **Name:** Nederlands Cohorten Consortium (NCC)
- **Description:** National partnership of eleven population cohorts (Lifelines, Rotterdam Study, Maastricht Study, HELIUS, LASA, EPIC-NL, NEO, Netherlands Twin Register, Leiden Longevity Study, Utrecht Health Project, Doetinchem Cohort Study), about 470,000 participants, led by Maastricht UMC+. Funded in Nov 2025 with more than €17M from the NWO National Roadmap (LSRI) to build a shared, harmonised cohort data infrastructure with one-stop data access. About 90% set on OMOP as the base model (OHDSI NL meeting, 1 Dec 2026). Five member cohorts were already mapped to OMOP in the earlier dementia consortium NCDC; LUMC is converting the Leiden Longevity Study.
- **Members:** add VU Amsterdam (NTR) and, if added to the map, Maastricht University and GGD Amsterdam. Link Lifelines.
- **Support areas:** keep *Mapping & ETL* and *Studies* (pilots, including the COVID-19/obesity paper [28]). Add *Primary–secondary data use* only if the Utrecht Health Project's GP-record link counts (to confirm).
- **Status:** "Funded (NWO roadmap, Nov 2025); deciding on data model (about 90% OMOP)".
- **Open questions:** Will the NCDC OMOP converter and mappings be reused? Federated (PHT/vantage6) or central pooling? Will Lifelines, HELIUS, NTR, NEO, EPIC-NL and UHP get OMOP ETLs, and who builds them? Which questionnaire instruments should be standard concepts (OKR 2)?

## 9. Open questions / gaps

1. No public source for the OMOP decision; it rests on the OHDSI NL meeting of 1 Dec 2026.
2. Grant start date, duration and work packages are not public. The NWO page does not give the NCC amount; €17M comes from partner press releases.
3. Main applicant affiliation: Maastricht UMC+ in most sources, "Maastricht University/Erasmus MC" on NWO.
4. NCDC cohort list differs between Zenodo and BMC Neurology (Lifelines Memolife vs SMART); the NCDC funding and dates are from a search summary only.
5. Participant total varies (440,000 / 472,292 / nearly 500,000).
6. The Maastricht University news pages returned HTTP 503; their content (the "main applicant" claim) was taken from search snippets and confirmed by the MOLGENIS catalogue [13].
7. Shared PROM/questionnaire instruments across all cohorts not established; the Doetinchem identification is inferred.
8. No link found to EU cohort networks or to Health-RI activity after 2021.

## 10. Sources

1. NWO, "National Roadmap: NWO invests 197 million euro in eleven Large-Scale Research Infrastructures", 3 Nov 2025. https://www.nwo.nl/en/news/national-roadmap-nwo-invests-197-million-euro-in-eleven-large-scale-research-infrastructures. Accessed 2026-12-03.
2. De Maastricht Studie, "Netherlands Cohorts Consortium (NCC)" page (cohort table, pilots, summer 2025 update, collaborations). https://www.demaastrichtstudie.nl/netherlands-cohorts-consortium-ncc. Accessed 2026-12-03.
3. NCC flyer, "Nederlandse cohortstudies verenigen zich in Nationaal consortium" (PDF). https://www.demaastrichtstudie.nl/sites/maastrichtstudie/files/2024-09/folder%20drieluik%20Nederlands%20Cohorten%20Consortium%20-%20final.pdf. Accessed 2026-12-03.
4. Maastricht University, "17 million for Dutch mega cohort: working together to build healthier ageing", Nov 2025 (page returned 503; content from search results). https://www.maastrichtuniversity.nl/news/17-million-dutch-mega-cohort-working-together-build-healthier-ageing. Accessed 2026-12-03.
5. RIVM, "Millions of euros in subsidy for cooperative cohort studies into healthy ageing", 7 Nov 2025; Dutch version: https://www.rivm.nl/nieuws/miljoenensubsidie-voor-samenwerking-cohortonderzoeken-naar-gezond-ouder-worden. https://www.rivm.nl/en/news/millions-of-euros-in-subsidy-for-cooperative-cohort-studies-into-healthy-ageing. Accessed 2026-12-03.
6. Vrije Universiteit Amsterdam, "Dutch mega-cohort study on healthy aging", 3 Nov 2025. https://vu.nl/en/news/2025/dutch-mega-cohort-study-on-healthy-aging. Accessed 2026-12-03.
7. UMC Utrecht Research, "Dutch mega cohort: building together for healthier aging", 6 Nov 2025. https://research.umcutrecht.nl/news/dutch-mega-cohort-building-together-for-healthier-aging/. Accessed 2026-12-03.
8. Utrecht University, "Ten large-scale projects with Utrecht researchers receive multi-million euro investment from NWO-GWI grant", 3 Nov 2025. https://www.uu.nl/en/news/ten-large-scale-projects-with-utrecht-researchers-receive-multi-million-euro-investment-from-nwo-gwi. Accessed 2026-12-03.
9. LUMC, "From healthy ageing to electron microscopy" (five flagship projects), 4 Nov 2025. https://www.lumc.nl/en/news/2025/five-flagship-projects/. Accessed 2026-12-03.
10. Amsterdam UMC / Amsterdam Public Health, "€17 million for the Dutch mega cohort NCC: joining forces for healthier ageing", 4 Nov 2025. https://www.amsterdamumc.org/en/research/institutes/amsterdam-public-health/news/17-million-for-the-dutch-mega-cohort-ncc-joining-forces-for-healthier-ageing.htm. Accessed 2026-12-03.
11. University of Groningen, NWO science consortia news, 3 Nov 2025. https://www.rug.nl/about-ug/latest-news/news/archief2025/nieuwsberichten/1103-nwowetenschapsconsortia?lang=en. Accessed 2026-12-03.
12. NWO, "National Roadmap for Large-scale Research Infrastructure 2021", section 5.4 Group Health Sciences, "Federated Dutch Cohort Infrastructure" (pp. 48–50). https://www.nwo.nl/sites/nwo/files/media-files/National%20Roadmap%20for%20Large-scale%20Research%20Infrastructure%202021_0.pdf. Accessed 2026-12-03.
13. MOLGENIS catalogue, "NCC – Netherlands Cohorts Consortium" (home and About pages). https://molgeniscatalogue.org/NCC and https://molgeniscatalogue.org/NCC/about/NCC. Accessed 2026-12-03.
14. Maastricht University, "Data catalogue of the Netherlands Cohorts Consortium (NCC)". https://software.memic.maastrichtuniversity.nl/ncc. Accessed 2026-12-03.
15. Mateus P et al., "Data harmonization and federated learning for multi-cohort dementia research using the OMOP common data model: A Netherlands consortium of dementia cohorts case study", J Biomed Inform 155:104661, 2024, doi:10.1016/j.jbi.2024.104661. https://cris.maastrichtuniversity.nl/en/publications/data-harmonization-and-federated-learning-for-multi-cohort-dement/. Accessed 2026-12-03.
16. Zenodo, "Scripts and mappings to harmonise dementia cohorts into the OMOP Common Data Model", v1, 20 Jan 2026. https://zenodo.org/records/18316379 (code: https://github.com/MaastrichtU-CDS/omop-converter/). Accessed 2026-12-03.
17. Mateus P, NCDC presentation, OHDSI community call, 24 Sep 2024 (PDF). https://ohdsi.org/wp-content/uploads/2024/09/Mateus_OHDSI_call_20240924.pdf. Accessed 2026-12-03.
18. Oomens JE et al., "Identifying pathways to the prevention of dementia: the Netherlands consortium of dementia cohorts", BMC Neurology 25:59, 2025, doi:10.1186/s12883-024-03995-4. https://pure.eur.nl/en/publications/identifying-pathways-to-the-prevention-of-dementia-the-netherland/. Accessed 2026-12-03.
19. Same paper, PMC full text (not readable by fetch; funding and dates from a search summary, to confirm). https://pmc.ncbi.nlm.nih.gov/articles/PMC11816548/. Accessed 2026-12-03.
20. EMA catalogues (RWD), "Lifelines Data and Biobank" – data flows and management, last updated 13 May 2025. https://catalogues.ema.europa.eu/node/4083/data-flows-and-management. Accessed 2026-12-03.
21. Scholtens S et al., "Cohort Profile: LifeLines, a three-generation cohort study and biobank", Int J Epidemiol, 2015. https://pubmed.ncbi.nlm.nih.gov/25502107/. Accessed 2026-12-03.
22. Ikram MA et al., "The Rotterdam Study. Design update and major findings between 2020 and 2024", Eur J Epidemiol 39:183–206, 2024. https://pubmed.ncbi.nlm.nih.gov/38324224/. Accessed 2026-12-03.
23. Galenkamp H et al., "The HELIUS study in Amsterdam: cohort update 2024 and key findings" (medRxiv preprint). https://medrxiv.org/content/10.1101/2024.07.16.24310494v1.full.pdf. Accessed 2026-12-03.
24. Julius Center, UMC Utrecht, "EPIC-NL". https://juliuscentrum.umcutrecht.nl/en/studies-and-cohorts/epic-nl. Accessed 2026-12-03.
25. Julius Center, UMC Utrecht, "Utrecht Health Project (LRGP)". https://juliuscentrum.umcutrecht.nl/en/studies-and-cohorts/utrecht-health-project-lrgp. Accessed 2026-12-03.
26. de Mutsert R et al., "The Netherlands Epidemiology of Obesity (NEO) study: study design and data collection", Eur J Epidemiol 28:513–23, 2013. https://pubmed.ncbi.nlm.nih.gov/23576214/. Accessed 2026-12-03.
27. "The Longitudinal Aging Study Amsterdam: design and cohort update 2025", Eur J Epidemiol, 2025. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12263719/. Accessed 2026-12-03.
28. Loef B et al., "The association of overweight, obesity, and long-term obesity with SARS-CoV-2 infection: a meta-analysis of 9 population-based cohorts from the Netherlands Cohorts Consortium", Int J Obesity, 2025. https://cris.maastrichtuniversity.nl/en/publications/the-association-of-overweight-obesity-and-long-term-obesity-with-/. Accessed 2026-12-03.
29. BMC Psychiatry 16:17, 2016 (Maastricht Study, PHQ-9/GAD-7/MINI in the first 864 participants). https://www.biomedcentral.com/1471-244X/16/17. Accessed 2026-12-03.
30. RIVM, "Vragenlijst Doetinchem Studie Ronde 8" (PDF, 28 pp.). https://www.rivm.nl/sites/default/files/2025-03/Vragenlijst%20Doetinchem%20Studie%20Ronde%208.pdf. Accessed 2026-12-03.
31. Erasmus University Rotterdam, "NWO funds three large-scale research infrastructure projects involving EUR and Erasmus MC", 3 Nov 2025. https://www.eur.nl/en/news/nwo-funds-three-large-scale-research-infrastructure-projects-involving-erasmus-university-rotterdam. Accessed 2026-12-03.
