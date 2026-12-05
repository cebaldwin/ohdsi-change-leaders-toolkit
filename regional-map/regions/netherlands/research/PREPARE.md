# PREPARE (PREPARE-REHAB)

**Full title:** Personalised REhabilitation via Novel AI PAtient StRatification StratEgies [1][2]

**In one line:** A Horizon Europe project (2023–2027) that maps nine European rehabilitation datasets to the OMOP CDM and uses a federated, OHDSI-based setup to build AI prediction and stratification models and a clinical decision support tool for rehabilitation [2][4][5].

Last researched: 3 December 2026
*Compiled by a Claude subagent. Verify before publishing.*

---

## How we confirmed this is the right "PREPARE"

Many EU projects are called "PREPARE", including pandemic-preparedness projects. We did not research those here. This document covers the rehabilitation project PREPARE / PREPARE-REHAB (grant 101080288). We confirmed it is the right one in four ways:
- Erasmus MC (Erasmus Universitair Medisch Centrum Rotterdam) is a funded participant on CORDIS [2] and is listed on the project's partner page [3].
- The CORDIS periodic report says the project set up OMOP CDM infrastructure and a federated learning setup based on OHDSI tools [4].
- Erasmus MC researchers (Lisa Hoogendam, Ruud Selles) presented PREPARE as an OMOP project on the OHDSI EU community call of January 2026 [5].
- The OHDSI Rehabilitation Workgroup (led by Ruud Selles and Esther Janssen) names PREPARE as one of two ongoing projects in which the OMOP CDM is central [6].

## 1. Key facts

| Item | Value |
|---|---|
| Programme | Horizon Europe, Cluster Health (HORIZON.2.1.5, Tools, technologies and digital solutions). Research and Innovation Action [2] |
| Topic | HORIZON-HLTH-2022-TOOL-12-01 (two-stage), computational models for new patient stratification strategies [2] |
| Grant number | 101080288 [1][2] |
| Funding agency | HaDEA (EU). UK partner funded by UKRI grant 10086219 [1] |
| Start / end | 1 June 2023 to 31 May 2027 [2] |
| Budget | Total cost EUR 5,774,112.50, all of it EU contribution [2]. The OHDSI workgroup slides round this to about EUR 7 million across nine countries; use the CORDIS figure [6] |
| Coordinator | Aristotle University of Thessaloniki (AUTH), Greece. Contact: Prof. Petros Patias [1][2] |
| Consortium | 15 funded participants plus 4 non-funded partners [2] |
| Website | https://prepare-rehab.eu/ [1] |
| CORDIS | https://cordis.europa.eu/project/id/101080288 [2] |
| Status | Running. In its final year (ends May 2027). The project's own news describes it as entering its "final stretch" (Sept 2026) [2][10] |

## 2. What it does

PREPARE aims to improve rehabilitation for people with chronic non-communicable diseases [1][2]. It combines real-world clinical data with data on living conditions, socio-demographics and behaviour [2][7]. On these data it uses machine learning to:
- group patients by their expected outcome, and
- find which factors predict how well rehabilitation works [2][7].

The resulting models will feed an AI-based clinical decision support tool for shared decision-making between clinician and patient. The tool is being designed with regulatory requirements in mind, and the project is writing a certification roadmap [2][5].

The project tests this approach in nine pilot cases [2][7]:
- hand and wrist disorders
- hip and knee arthroplasty
- intermittent claudication
- lower limb loss
- Parkinson's disease
- scoliosis
- spine disorders
- temporo-mandibular disorders
- hypertension

Other work streams [4][8]:
- language-model tools that turn unstructured clinical notes into structured data
- a bias assessment tool for stratification models
- a patient analysis engine

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- The project brings together nine rehabilitation datasets from several European countries. These are being mapped to the OMOP CDM and analysed in a federated infrastructure [5].
- OMOP is used for harmonised cohort definitions, for reusing outcome measures (including patient-reported outcomes), and for building models across sites [5].
- The CORDIS periodic report (period 1 Dec 2024 to 31 May 2026) lists this work [4]:
  - infrastructure to assess multiple observational data sources with the OMOP CDM
  - data mapping for the clinical cases
  - an interim federated learning infrastructure based on OHDSI tools
- The CORDIS objective says model results will be shared through the open-science EHDEN platform [2].
- At OHDSI Europe 2026 (Rotterdam, 18–20 April 2026), PREPARE showed several posters and a software demo [8][9]:
  - a poster on a single ETL strategy for "OMOPping" nine distinct rehabilitation datasets
  - patient-level prediction models for non-surgical treatment of thumb-base osteoarthritis
  - the PREPARE Extraction Tool, which pulls concepts from medical records and maps them to OHDSI vocabularies via Athena
- The OHDSI Rehabilitation Workgroup describes PREPARE and UMBRELLA as building federated platforms for sharing ML models with the OMOP CDM and OHDSI tools [6]. The workgroup also works on mapping rehabilitation data to OMOP, in particular [6]:
  - PROMs
  - complex and multidisciplinary treatments
  - ICF and ICHI concepts, which are not yet in Athena

**Not found / inferred:**
- No source we read gives the CDM version (to confirm; probably v5.4, but this is not stated).
- No source names the specific OHDSI tools. The use of HADES or PatientLevelPrediction is inferred from the "patient-level prediction" wording [9]; to confirm.
- We found no list of which datasets come from which site.

## 4. Dutch partners

| Organisation | City | Role (what sources show) | Source |
|---|---|---|---|
| Erasmus MC (Erasmus Universitair Medisch Centrum Rotterdam) | Rotterdam | Funded participant with the second-largest EU share (EUR 634,375) [2]. Rehabilitation Medicine researchers Ruud Selles and Lisa Hoogendam present PREPARE's OMOP work [5][9]. The hand and wrist pilot appears to be in Rotterdam: a search summary says so, but we did not read the underlying page, so this is to confirm. Prof. Peter Rijnbeek (Erasmus MC; EHDEN, DARWIN EU Coordination Centre, OHDSI Europe chapter) sits on the advisory board [3]. | [2][3][5][9] |
| Stichting Radboud Universitair Medisch Centrum (Radboudumc) | Nijmegen | Funded participant (EUR 343,750) [2]. Specific role not found; to confirm. | [2][3] |
| Stichting Hogeschool van Arnhem en Nijmegen (HAN University of Applied Sciences) | Arnhem / Nijmegen | Funded participant (EUR 343,750) [2]. Specific role not found; to confirm. | [2][3] |
| NAALA BV | Netherlands (city not found) | Funded participant (EUR 166,250) [2]. We could not find out what the company does or its role. | [2][3] |
| Stichting European Society of Physical and Rehabilitation Medicine (ESPRM) | Registered in NL (city not found) | Non-funded partner. A European professional society with a Dutch legal seat, not a Dutch data partner. | [2][3] |

**Match with organisations likely already on the map:**
- Erasmus MC and Radboudumc are UMCs, so they are already on the map.
- HAN, NAALA BV and the ESPRM foundation are probably not on the map yet.

**Possible further Dutch link (unconfirmed):** A PREPARE news post names Krijn Polder among the OHDSI Europe presenters [9]. A search snippet linked him to Bravis ziekenhuis and the Hand Wrist Study Group (Erasmus MC with Xpert Clinics / Xpert Handtherapie). We did not verify this from a primary source. Treat it as to confirm: Xpert Clinics may supply the hand and wrist data.

## 5. Other partners

The funded participants are spread across eight countries [2]:

| Country | Funded participants |
|---|---|
| Greece | AUTH (coordinator), a geoinformatics SME (KIKLO), CERTH |
| Italy | ISICO, Ospedale Galeazzi, Università Politecnica delle Marche, Università degli Studi di Milano |
| Slovenia | Jožef Stefan Institute, URI Soča |
| Cyprus | Cellock Ltd |
| Ireland / UK | Trilateral Research |
| Sweden | Linköping University |
| Netherlands | the four listed in section 4 |

Non-funded partners: UEMS-PRM Section, ESPRM and EUROSPINE [2][3].

## 6. Links to other initiatives

- **EHDEN:** The CORDIS objective names the EHDEN platform as the means for sharing model results [2]. Peter Rijnbeek (EHDEN lead) is on the advisory board [3].
- **OHDSI Europe:** PREPARE presented at the OHDSI Europe Symposium 2026 [8][9] and on the OHDSI EU community call in January 2026 [5]. It drives the OHDSI Rehabilitation Workgroup [6].
- **DARWIN EU:** Linked only through the advisory board member [3]. No operational link found.
- **UMBRELLA (IHI, stroke):** A sister OMOP project in the same workgroup [5][6]. Its Dutch partners include Erasmus MC, Amsterdam UMC, Philips, Nico-Lab, EATRIS and Trianect [6].
- **EHDS / Health-RI:** No link found in the sources we read.

## 7. Suggested map entry

- **Name:** PREPARE (PREPARE-REHAB)
- **Description:** EU Horizon Europe project (2023–2027, coordinated by Aristotle University of Thessaloniki) that maps nine rehabilitation datasets from across Europe to OMOP and uses a federated OHDSI setup to build AI models that predict rehabilitation outcomes. Its pilots cover conditions such as hand and wrist disorders, hip and knee replacement, Parkinson's disease and scoliosis. The models feed a decision support tool for shared decision-making.
- **Members (Dutch):**
  - Erasmus MC
  - Radboudumc
  - HAN University of Applied Sciences
  - NAALA BV (role to confirm)
- **Support areas:**

| Support area | Fit | Reason |
|---|---|---|
| Mapping & ETL | Yes (add) | Nine rehabilitation datasets mapped to OMOP with a shared ETL strategy; work on mapping PROMs and treatment vocabularies [4][6][8] |
| Studies & study-a-thons | Yes (keep) | Federated prediction and stratification studies across sites [4][5][9] |
| Primary–secondary data use | Probably (to confirm) | Models go into a clinical decision support tool for use in care [2][5] |
| Awareness & education | Optional | Leads the OHDSI Rehabilitation Workgroup; training materials and webinars planned [6][10] |

- **Status:** Running (ends 31 May 2027).
- **Open questions:**
  - Which datasets and pilots are Dutch?
  - What exactly do Radboudumc, HAN and NAALA do in the project?
  - Will the federated network or tools continue after 2027?

## 8. Open questions / gaps

- We found no source that states the role of Radboudumc, HAN or NAALA BV. We also could not find out what NAALA BV is.
- Which of the nine datasets and pilots sit in the Netherlands? Rotterdam for hand and wrist is likely but not verified from a primary source. Intermittent claudication may be Dutch, given Radboudumc and HAN, but that is pure inference.
- No source gives the CDM version or the exact OHDSI tools.
- The federated platform's host and its sustainability after May 2027 are unknown.
- The budget differs between sources: about EUR 5.77M on CORDIS versus "7 million" in the workgroup slides. Use CORDIS.
- We found no Erasmus MC web page about PREPARE.
- We did not read the PDFs of PREPARE papers that might list dataset sites. Two attempts were blocked (HTTP 403).

## 9. Sources

1. PREPARE project website, home page. https://prepare-rehab.eu/ (accessed 3 Dec 2026)
2. CORDIS, "Personalized Rehabilitation via Novel AI Patient Stratification Strategies" (101080288), project page, last updated 16 Nov 2026. https://cordis.europa.eu/project/id/101080288 (accessed 3 Dec 2026)
3. PREPARE website, Consortium (partners, advisory board). https://prepare-rehab.eu/consortium/ (accessed 3 Dec 2026)
4. CORDIS, PREPARE periodic reporting (period 1 Dec 2024 to 31 May 2026), page updated 10 Nov 2026. https://cordis.europa.eu/project/id/101080288/reporting (accessed 3 Dec 2026)
5. OHDSI, "Executive summary – OHDSI EU Community Calls Jan 2026" (call of 8 Jan 2026, PDF). https://www.ohdsi.org/wp-content/uploads/2026/01/20260108_OHDSI-EU-Community-Call_Summary.pdf (accessed 3 Dec 2026)
6. OHDSI, "OHDSI Workgroup Rehabilitation" slides, R. Selles and E. Janssen, OHDSI community call, 18 Aug 2026 (PDF). https://www.ohdsi.org/wp-content/uploads/2026/08/OHDSI-Workgroup-Rehabilitation-presentation-OHDSI-Community-Call-18082026.pdf (accessed 3 Dec 2026)
7. PREPARE website, About. https://prepare-rehab.eu/about/ (accessed 3 Dec 2026)
8. PREPARE news, "PREPARE-REHAB at the OHDSI Europe Symposium 2026", posted 12 May 2026. https://prepare-rehab.eu/prepare-rehab-at-the-ohdsi-europe-symposium-2026/ (accessed 3 Dec 2026)
9. PREPARE news, "Still Talking About PREPARE at OHDSI Europe 2026 and for Good Reason", posted 17 Aug 2026. https://prepare-rehab.eu/more-about-prepare-at-ohdsi-europe-2026still-talking-about-prepare-at-ohdsi-europe-2026-and-for-good-reason/ (accessed 3 Dec 2026)
10. PREPARE news, "How Far We Have Come: PREPARE-REHAB Enters Its Final Stretch", posted 14 Sep 2026. https://prepare-rehab.eu/how-far-we-have-come-prepare-rehab-enters-its-final-stretch/ (accessed 3 Dec 2026)
11. PREPARE website, Publications & Deliverables (page 1). https://prepare-rehab.eu/publications-deliverables/ (accessed 3 Dec 2026). Lists 2026 papers, for example a comparison of seven large European rehabilitation datasets (23 Mar 2026) and a GUIDE-CDSS framework paper (22 Jun 2026). None of the listings mention OMOP.
