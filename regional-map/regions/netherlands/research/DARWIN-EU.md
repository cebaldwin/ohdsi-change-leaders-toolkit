# DARWIN EU

**Full title:** Data Analysis and Real World Interrogation Network (DARWIN EU®) [1]

**In one line:** EMA's federated network of real-world data sources in the OMOP CDM. A Coordination Centre run by Erasmus MC carries out non-interventional studies for EU medicines regulators. Data stays with each data partner, and only aggregated results are shared [1][4][14].

Last researched: 2026-12-03
Compiled by Claude subagent; verify before publishing.

**Name check:** The map entry is correct. EMA set up DARWIN EU in 2022 and Erasmus MC runs its Coordination Centre [1][4][12]. The network has exactly two Dutch data partners: IPCI and the Netherlands Cancer Registry (NCR, run by IKNL) [2][3].

## 1. Key facts

| Item | Value | Source |
|---|---|---|
| Owner / funder | European Medicines Agency (EMA) with the European medicines regulatory network | [1][18] |
| Coordination Centre | Erasmus MC (Department of Medical Informatics, Health Data Science group). Awarded after an EMA call for tender published in June 2021; selected February 2022 | [1][4][12][21] |
| Subcontractors | University of Oxford, Synapse Research Management Partners, IQVIA, Odysseus Data Services and The Hyve | [4][12] |
| Data partners | About 40 data partners since 2022 (EMA key figures 2026). The EMA list dated 16 June 2026 has 40 entries in 19 countries | [1][2][18] |
| Data sources | About 49 data source entries on darwin-eu.org (my count of the page's rows) | [3] |
| Patients | About 250 million (EMA key figures, 2026) | [1] |
| Studies | About 110 studies delivered since 2022 (EMA key figures, 2026) | [1] |
| Data model | OMOP CDM. Data partners standardise their data to OMOP so that the same analysis code runs everywhere | [1][6][14] |
| Status (Dec 2026) | Running. Onboarding is closed: "complete with 40 data partners as foreseen". EMA and the Coordination Centre will announce new onboarding opportunities in 2027 | [5][8] |
| Next contract | EMA tender "DARWIN EU® Coordination Centre 2" (EMA/2025/CPN/0009), published 15 May 2026. Scope: run the Coordination Centre, onboard and maintain data partners, and run studies. Up to 60 months (1+2+2 years), estimated €65M excluding VAT. Requests to participate were due 15 June 2026. Award not found (to confirm) | [1][13] |
| Website | https://www.darwin-eu.org/ | [18] |

## 2. What it is

- EMA set up DARWIN EU in 2022, on the recommendation of the HMA-EMA Big Data Task Force. It gives EMA and national medicines authorities real-world evidence for regulatory decisions [1].
- The Coordination Centre runs studies of four kinds: off-the-shelf, complex, routine repeated analyses and very complex [20].
- Data partners keep their data and run the analysis code locally, then return aggregated results to the Coordination Centre. A data partner can join directly or through a data permit authority [6][14].
- Milestones [1][9][10][11]:
  - February 2022: Coordination Centre starts.
  - 23 November 2022: first data partners onboarded.
  - March 2023: first ten data partners in place and four studies started. The call for expressions of interest opens.
  - March 2024: 20 data partners from 13 countries. Target is ten more partners in 2024 and ten more in 2025.
  - 2026: about 40 partners and onboarding closed.
- DARWIN EU calls itself a "pathfinder" for the European Health Data Space (EHDS). EMA's thrombosis use case in the HealthData@EU (EHDS2) pilot ran on DARWIN EU [19].

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- Data sources should already be in the OMOP CDM, or have a plan to convert. Being in OMOP is a prioritisation criterion, and the first partners had to be in OMOP already [6][9].
- The Coordination Centre's training covers data standardisation, quality control and analytics, and it works with experts in OMOP-based evidence generation. Partners can audit and visualise their data with open-source tools [7].
- The Coordination Centre built on EHDEN (also coordinated by Erasmus MC) and on the OHDSI community [12].
- Both Dutch sources are in OMOP CDM 5.4 in the HMA-EMA catalogue. IPCI is refreshed every six months. NCR is refreshed monthly, with a six-monthly OMOP ETL [15][16].

**Not found (to confirm):**
- The darwin-eu.org Methods pages (standardised analytics, phenotype library) were not read. They would name the OHDSI and DARWIN EU R packages used.

## 4. Dutch partners

### 4a. Data partners (all onboarding years)

| Data source | Data holder | Type | Size | Onboarded | Source |
|---|---|---|---|---|---|
| IPCI (Integrated Primary Care Information) | Erasmus MC, Department of Medical Informatics, Health Data Science (HMA-EMA catalogue). The EMA partner list names the legal party as "Mieur Implementation and Exploitation B.V.", whose link to Erasmus MC is to confirm | Primary care (GP) electronic records | 3,104,400 persons (darwin-eu.org). The catalogue gives 3,361,096 in total and 1,318,501 active. Data from 1992 (catalogue) or 2006 (darwin-eu.org); OMOP CDM 5.4 | Year I, 2022: inferred, to confirm. IPCI's catalogue entry lists the first DARWIN EU studies (rare blood cancers, valproate, WHO Watch antibiotics) | [2][3][15] |
| NCR (Netherlands Cancer Registry) | IKNL (Integraal Kankercentrum Nederland) | Disease registry (cancer); hospital inpatient and outpatient care | 2,761,500 persons (darwin-eu.org). The catalogue gives 4,153,091 in total and 1,547,332 active, with more than 95% coverage of the Dutch population. Data from 1989 (catalogue) or 1993 (darwin-eu.org); OMOP CDM 5.4 | Year I, 2022. IKNL's news of 5 December 2022 calls it one of the first partners EMA selected, approached through Erasmus MC | [2][3][14][16] |

**No other Dutch data partner** is on the EMA list for Years I–V (16 June 2026) or on the darwin-eu.org data network page [2][3]. Specifically:
- **PHARMO:** It is in the HMA-EMA catalogue (PHARMO Data Network, holder PHARMO Institute), but the catalogue gives no CDM and no DARWIN EU link [17]. It is not a DARWIN EU partner [2].
- **Nivel:** The Nivel Primary Care Database is in the HMA-EMA catalogue. A search snippet says its CDM mapping is "No" (to confirm: the page was not read, rate-limited). It is not a DARWIN EU partner [2].
- **Hospital EHR sources:** No Dutch hospital is a data partner. The hospital sources in the network are in other countries, for example Belgium (UZA), France, Spain, Portugal and Germany [2][3].

### 4b. Coordination Centre and contractors

| Organisation | Role | Source |
|---|---|---|
| Erasmus MC | Runs the Coordination Centre. Its Department of Medical Informatics leads the set-up and operations. Leadership: Peter Rijnbeek (Executive Director and Technology lead), Daniel Prieto Alhambra (Deputy Director and Development lead, Erasmus MC and Oxford), Katia Verhamme (Deputy Director and Study Operations lead), Maxim Moinat (Network Operations lead) | [4][12] |
| The Hyve (Utrecht) | Subcontractor to the Coordination Centre. Its role is not described | [4][12] |
| EMA (Amsterdam) | Commissions and oversees DARWIN EU. Seated in the Netherlands, but an EU agency | [1] |

Synapse (Management Pillar lead), the University of Oxford, IQVIA and Odysseus Data Services are the other subcontractors [4][12]. Their countries are not stated on the page.

**Contract period:** Erasmus MC was selected in February 2022 after the June 2021 tender [1][12]. No source read gives the duration, value or any renewal of that first contract (to confirm). EMA published a new tender for "Coordination Centre 2" in May 2026 [13]. Whether Erasmus MC applied or won is not public in the sources read (to confirm).

## 5. Dutch-relevant studies

- **IPCI** contributes to many DARWIN EU studies. Its HMA-EMA catalogue entry lists about 50 DARWIN EU studies (my count). Examples: the first studies on rare blood cancers, valproate and WHO Watch antibiotics; opioids; GLP-1 receptor agonists; ADHD medicines; antipsychotics; suicidality after doxycycline; and medicinal cannabis flos [15].
- **NCR** is a source mainly for oncology studies. Its catalogue entry lists studies on multiple myeloma, chondrosarcoma, acute myeloid leukaemia, prevalence of selected cancers, ovarian cancer treatment, overall survival with first-line immunotherapy in NSCLC, and DARWIN OncoNet (network preparedness for oncology questions). It also lists three TARGET-EU studies (target trial emulation in NSCLC and colorectal cancer) [16].
- A search snippet shows that the NSCLC final report (P2-C3-003, May 2025) lists NCR staff among its epidemiologists (to confirm: report not opened) [22].
- The darwin-eu.org Studies page shows ten highlighted studies with visual abstracts, but none names a data source [20].

## 6. How new data holders join

- **Current status:** Onboarding is closed at 40 data partners. New opportunities are to be announced in 2027. Interested holders can use the Contact page now [5][8].
- **Process** [5][8]:
  1. Create an entry for each data source in the HMA-EMA Catalogue of Real-World Data Sources (EU Login), complete all fields and submit.
  2. Send an expression of interest to the Coordination Centre, with the catalogue PDF, the persistent link and a one-paragraph motivation.
  3. If shortlisted, go through onboarding: quality and technical checks, terms and conditions, and the legal agreement. This usually takes one to two months.
  4. Sign the Data Partner Framework Agreement (v4.3, published 11 May 2026). Only then is the holder a data partner.
- **Requirements** [6]:
  - Routinely collected, patient-level data with a unique patient identifier.
  - Prescribing or dispensing records with quantities and dates.
  - Formally coded clinical events with accurate dates.
  - Data in a common data model, or a plan to convert.
- **Prioritisation** [6][9]:
  - Already in OMOP.
  - Continuous collection, updated at least once a year.
  - Less than six months' lag before data are available.
  - Variety of care settings and geographic spread across the network.
- **Benefits stated** [7]:
  - Co-authorship of publications and visibility of the data.
  - Freedom to decline a study.
  - Training on data standardisation, quality control and analytics, plus a community of partners.
- **Payment:** No page read says whether data partners are paid for onboarding or per study (to confirm, possibly in the Framework Agreement).
- **What this means for OHDSI NL (inferred):** A Dutch holder that wants to join in 2027 needs a complete HMA-EMA catalogue entry and an OMOP CDM 5.4 instance refreshed at least yearly. The network is weak on hospital EHR data from the Netherlands: no Dutch hospital is a partner. OHDSI NL could help candidates such as Nivel, PHARMO, DHD or a UMC with the OMOP conversion and the catalogue entry before the 2027 call.

## 7. Suggested map entry

- **Description:** EMA's network for real-world evidence on medicines (since 2022). About 40 data partners in 19 countries, about 250 million patients and about 110 studies, all on data in the OMOP CDM. Erasmus MC runs the Coordination Centre, with The Hyve among its subcontractors. The two Dutch data sources are IPCI (GP records, Erasmus MC) and the Netherlands Cancer Registry (IKNL), both in the network since 2022. Onboarding is closed; new rounds are expected in 2027. EMA tendered the next Coordination Centre contract in 2026.
- **Members (Dutch):** Add `ipci` (data source) and `hyve` (subcontractor) to the current `erasmus`, `iknl` and `ema`.
- **Support areas:** *Studies & study-a-thons* (existing). Add *Mapping & ETL* only if the map counts onboarding quality checks and training as ETL support (to confirm).
- **Status:** "Running; onboarding closed until 2027".
- **Open question (replace):** "Which Dutch data holders could join when onboarding reopens in 2027 (for example Nivel, PHARMO, a hospital source), and can OHDSI NL help them get into OMOP and the HMA-EMA catalogue? Who runs the Coordination Centre after the 2026 tender?"
- **Org facts to update:**
  - `ipci`: "DARWIN EU data partner since 2022 (EMA list); about 3.1M persons on darwin-eu.org; OMOP CDM 5.4". The map's "2.8M patients" differs from DARWIN EU's 3,104,400 and the catalogue's 3,361,096 total / 1,318,501 active.
  - `iknl`: "NCR is a DARWIN EU data partner since 2022, mainly for oncology studies; OMOP CDM 5.4". The map's "2.5M patients" differs from DARWIN EU's 2,761,500 and the catalogue's 4,153,091 total / 1,547,332 active.
  - `hyve`: "Subcontractor to the DARWIN EU Coordination Centre".
  - `pharmo` and `nivel`: "Not DARWIN EU data partners (EMA list, June 2026)".

## 8. Open questions / gaps

1. **IPCI's legal holder.** The EMA list says "Mieur Implementation and Exploitation B.V."; the catalogue says Erasmus MC. No source found explains the link.
2. **IPCI's onboarding year.** Year I (2022) is inferred from its study list. The per-phase EMA PDFs could not be downloaded (404 and bot check).
3. **First contract.** Duration, value and renewals not found.
4. **2026 tender.** Outcome of "Coordination Centre 2" not found.
5. **Payment.** Whether data partners are paid, and how much.
6. **Nivel's CDM status.** Seen only in a search snippet.
7. **Size figures.** They differ between darwin-eu.org and the HMA-EMA catalogue (total vs active population, different reference dates).
8. **The Hyve's role.** Its role in the Coordination Centre is not described.

## 9. Sources

1. EMA, "Data Analysis and Real World Interrogation Network (DARWIN EU)" (update log to 21 Sep 2026). https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu. Accessed 2026-12-03.
2. EMA, "DARWIN EU® Data Partners onboarded in Year I, II, III, IV, and V", EMA/136956/2026, 16 June 2026. https://www.ema.europa.eu/system/files/documents/other/data-partners-onboarded-darwin-eu-en.pdf. Accessed 2026-12-03.
3. DARWIN EU, "Data network". https://www.darwin-eu.org/index.php/data/data-network. Accessed 2026-12-03.
4. DARWIN EU, "Coordination Centre". https://www.darwin-eu.org/index.php/about/coordination-centre. Accessed 2026-12-03.
5. DARWIN EU, "How to join the network". https://www.darwin-eu.org/index.php/data/how-to-join-the-network. Accessed 2026-12-03.
6. DARWIN EU, "Network requirements". https://www.darwin-eu.org/index.php/data/network-requirements. Accessed 2026-12-03.
7. DARWIN EU, "Why join the network". https://www.darwin-eu.org/index.php/data/why-join-the-network. Accessed 2026-12-03.
8. DARWIN EU, "FAQs". https://www.darwin-eu.org/index.php/faqs. Accessed 2026-12-03.
9. EMA news, "DARWIN EU® welcomes first data partners", 23 Nov 2022. https://www.ema.europa.eu/en/news/darwin-eur-welcomes-first-data-partners. Accessed 2026-12-03.
10. EMA news, "DARWIN EU® has completed its first studies and is calling for new data partners", 28 Mar 2023. https://www.ema.europa.eu/en/news/darwin-eur-has-completed-its-first-studies-and-calling-new-data-partners. Accessed 2026-12-03.
11. EMA news, "DARWIN EU® continues expanding its capacity to deliver real-world data studies", 6 Mar 2024. https://www.ema.europa.eu/en/news/darwin-eur-continues-expanding-its-capacity-deliver-real-world-data-studies. Accessed 2026-12-03.
12. EHDEN, "Erasmus MC, EHDEN Coordinator, contracted to establish DARWIN EU® Coordination Centre for the European Medicines Agency", 10 Feb 2022. https://www.ehden.eu/darwin-eu-emc/. Accessed 2026-12-03.
13. TED, contract notice 330958-2026, "DARWIN EU® Coordination Centre 2" (EMA/2025/CPN/0009), OJ S 93/2026, 15 May 2026. https://ted.europa.eu/en/notice/330958-2026/html. Accessed 2026-12-03.
14. IKNL, "IKNL data partner in DARWIN EU® network of the EMA", 5 Dec 2022. https://iknl.nl/en/news/iknl-data-partner-in-darwin-eu%C2%AE-network-of-the-(1). Accessed 2026-12-03.
15. HMA-EMA Catalogue of RWD sources, "Integrated Primary Care Information (IPCI)", data source 42618, last updated 22 May 2026. https://catalogues.ema.europa.eu/node/994 (full print: https://catalogues.ema.europa.eu/print/pdf/node/994). Accessed 2026-12-03.
16. HMA-EMA Catalogue of RWD sources, "Netherlands Cancer Registry", data source 1111117, last updated 27 Nov 2026. https://catalogues.ema.europa.eu/print/pdf/node/952. Accessed 2026-12-03.
17. HMA-EMA Catalogue of RWD sources, "PHARMO Data Network", last updated 19 Dec 2025. https://catalogues.ema.europa.eu/node/997. Accessed 2026-12-03.
18. DARWIN EU home page (key figures). https://www.darwin-eu.org/. Accessed 2026-12-03.
19. DARWIN EU, "EHDS" (page dated 27 Mar 2023). https://www.darwin-eu.org/index.php/about/ehds. Accessed 2026-12-03.
20. DARWIN EU, "Studies". https://www.darwin-eu.org/index.php/studies. Accessed 2026-12-03.
21. ENCePP news, "Call for tender to establish the Coordination Center of DARWIN EU launched", 4 Jun 2021. https://encepp.europa.eu/newsroom/news/call-tender-establish-coordination-center-darwin-eu-launched-2021-06-04_en. Accessed 2026-12-03.
22. DARWIN EU, Final Report P2-C3-003 (NSCLC immunotherapy survival), v5, May 2025. https://catalogues.ema.europa.eu/system/files/2025-06/DARWIN%20EU_Final%20Report_P2-C3-003_NSCLC_V5.pdf. Seen only as a search result, not opened.

Also seen but not cited for facts: the Nivel Primary Care Database entry in the HMA-EMA catalogue (https://catalogues.ema.europa.eu/node/1108; the page was rate-limited, so only a search snippet was seen).
