# OHDSI community outputs sweep: Dutch OMOP work, 2023–2026

**What this is:** A sweep of OHDSI community outputs (OHDSI Europe and OHDSI Global symposium programmes, posters and brief reports, the OHDSI forums, and the OHDSI community-call pages) for OMOP/OHDSI work by Dutch organisations, checked against the organisations (ORGS) and initiatives (INITS) in `okr1-landscape/src/mapdata.py`.

Last researched: 3 December 2026
*Compiled by a Claude subagent. Verify before publishing.*

**How to read this note**
- Organisations are recorded, not people. An author is named only where needed to find the work.
- The symposium booklets list authors without affiliations. Where an affiliation is not printed in the source, it is marked "to confirm".
- Erasmus MC (Medical Informatics, IPCI, DARWIN EU coordination) appears in most items. Purely methodological Erasmus MC work (prediction models, NLP methods) is grouped into one row so the table stays readable.

---

## 1. What was searched

| Source | Years | Method | Result |
|---|---|---|---|
| OHDSI Europe Symposium (ohdsi-europe.org past-events pages and programme booklets) | 2023 (Rotterdam), 2024 (Rotterdam), 2025 (Hasselt), 2026 (Rotterdam) | Full text of the four booklets searched for Dutch organisations, places and author names [1][2][3][4]; 2026 ETL tutorial slides [5] | Main source of the findings |
| OHDSI Global Symposium collaborator showcase | 2023–2026 | Showcase list pages [6][7][10], 2023 and 2025 handouts [8][9], brief reports for the Dutch items [11][12] | A few Dutch items; poster lists carry no affiliations |
| OHDSI forums (forums.ohdsi.org) | Mainly 2023–2026 | Discourse search for Z-Index, G-Standaard, ICPC, NHG, DHD thesaurus, Dutch, Netherlands, HiX, ChipSoft, zib, and each Dutch organisation on the map | Forum posts found from ICUdata, Amsterdam UMC, IKNL (vantage6, Python wrapper), the TREAT taskforce and Erasmus MC [13]–[19] |
| OHDSI community-call pages (ohdsi.org/community-calls-2023 to 2026, Europe community calls) | 2023–2026 | Page text searched for Dutch organisations | Publication shout-outs and one poster spotlight [20][21][22] |
| OHDSI workgroups page | 2026 | Searched for Dutch organisations | No affiliations listed; nothing found |

**Nothing found on the forums** for Z-Index, G-Standaard, ICPC, NHG, the DHD diagnosis thesaurus, HiX or ChipSoft in 2023–2026. The only Z-Index hit is a 2017 thread [forum search, 3 Dec 2026]. The Dutch vocabulary work in OKR 3 is not visible in OHDSI community outputs.

---

## 2. All items found

Venue codes: **EU** = OHDSI Europe Symposium; **GL** = OHDSI Global Symposium; **F** = OHDSI forums; **CC** = OHDSI community call.

| # | Title (short) | Year | Venue | Dutch organisations (affiliation) | What it shows about OMOP use | Source |
|---|---|---|---|---|---|---|
| 1 | Harmonizing rare cancer data: lessons learned in EURACAN | 2023 | EU, plenary talk | IKNL | IKNL presents its rare-cancer (EURACAN) OMOP harmonisation work | [1] p.3 |
| 2 | Standardizing European sarcoma registry data to OMOP (poster 15); central ontology platform for an oncology consortium (poster 21); ICD-O-3 mapping lessons from four population-based cancer registries (poster 39) | 2023 | EU, posters | IKNL (authors from IKNL, affiliation to confirm in poster) | IKNL maps sarcoma and cancer-registry data (ICD-O-3) to OMOP with European partners | [1] |
| 3 | The Dutch ICU Data Warehouse: towards a standardized multicenter EHR database | 2023 | EU, poster 3 | Amsterdam UMC (authors from the Amsterdam UMC ICU group; to confirm) | Dutch ICU Data Warehouse built as a multicentre, standardised EHR database | [1] |
| 4 | Transforming EBMT Registry to OMOP | 2023 | EU, poster 28 | EBMT (Leiden/Utrecht office on the map; the authors are with edenceHealth, Belgium; to confirm) | EBMT registry converted to OMOP; a 2024 poster adds an automated pipeline for the new EBMT registry | [1]; [2] poster 26 |
| 5 | DARWIN EU: assessing data quality at data partner onboarding (EU 2023 poster 30; GL 2023); CdmOnboarding R package (EU 2024); Data quality assessment for the DARWIN EU network (EU 2025); The DARWIN EU Data Network (EU 2024, 2025, 2026) | 2023–2026 | EU, GL posters | Erasmus MC, The Hyve (author lists match the DARWIN EU data-partner team; The Hyve affiliation to confirm in poster) | Onboarding and quality checks of DARWIN EU data partners' OMOP databases | [1][2][3][4][6] |
| 6 | Measuring multimorbidity in IPCI (1.8 million patients) | 2023 | EU, poster 58 | Erasmus MC (IPCI) | Study on the IPCI GP database in OMOP | [1] |
| 7 | Comparing concepts extracted from clinical Dutch text to conditions in structured data (EU 2023 poster 84; GL 2023); machine translation to validate Dutch clinical concept extraction (EU 2024 rapid-fire talk); multilingual NER (EU 2025 poster 103); foundation model on primary-care OMOP data (GL 2026 #37) | 2023–2026 | EU, GL | Erasmus MC | NLP on Dutch clinical text feeding OMOP conditions; work on IPCI-type data (data source for #37 to confirm) | [1][2][3][10] |
| 8 | OMOPification of real-world cancer data at Maastricht UMC+ for the Digital Oncology Network for Europe (DigiONE) | 2024 | EU, poster 12 | Maastricht UMC+ (Maastro, Department of Radiation Oncology) | MUMC+ converts its oncology EHR data to OMOP for DigiONE, a federated European cancer network. DigiONE's analyses run over Vantage6 (TU Dresden) | [2]; [29] |
| 9 | Conversion of the Rheumatology Department data to OMOP in a Dutch hospital | 2024 | EU, poster 46; CC poster spotlight ("Implementing OMOP Standardization for Rheumatology Data in a Dutch Hospital") | Hospital not named in the programme. One co-author is a rheumatologist known to work at VieCuri, Venlo, and another at Radboudumc. **The hospital is to confirm** | A Dutch hospital mapped its rheumatology department data to OMOP | [2]; [21] |
| 10 | Real-world hospital data integration and clinical information system architectures across European comprehensive cancer centres (ONCOVALUE) | 2024 | EU, poster 59 | Netherlands Cancer Institute (NKI) (authors from the NKI health-technology-assessment group; to confirm) | ONCOVALUE (EU project) harmonises OMOP mapping across cancer hospitals for HTA use; NKI is a partner | [2]; [30] |
| 11 | Leveraging FHIR for a generic EHR to OMOP ETL: can we make an ETL process reusable? | 2024 | EU, poster 60 | Erasmus MC (co-author); first author's affiliation to confirm | Reusable FHIR-based EHR to OMOP ETL; relevant to OKR 1 "HiX and Epic pipelines" and the Nictiz plug-a-thon | [2] |
| 12 | Standardizing European sarcoma registry data to OMOP: retroperitoneal sarcoma use case | 2024 | EU, poster 85 | IKNL | Continuation of item 2 | [2] |
| 13 | The PHEMS project: new strategies in health data sharing | 2024 | EU, plenary talk | The Hyve | The Hyve presents PHEMS (already on the map) | [2] p.3 |
| 14 | Harmonization of routine care data from hospitals in DigiONE into OMOP | 2024 | GL, poster 86 | Maastricht UMC+ (Maastro) listed as participating institution | Same network as item 8 | [29] |
| 15 | Data harmonization and federated learning for multi-cohort dementia research using OMOP: a Netherlands Consortium of Dementia Cohorts (NCDC) case study | 2024 | CC (24 Sept 2024 publications call); J Biomed Inform 2024 | Maastricht UMC+ (Maastro), Maastricht University, Amsterdam UMC (Alzheimer Center Amsterdam), UMC Utrecht (Julius Center), RIVM, Erasmus MC, LUMC | An ETL to OMOP for **nine Dutch dementia cohorts** and a federated learning infrastructure. OMOP covered the cohort data, with gaps for cohort-specific fields. NCDC is funded through Deltaplan Dementie (ZonMw Memorabel) and Alzheimer Nederland | [21]; [23] |
| 16 | Range measurements / transfusion volumes in OMOP (two threads) | 2024 | F | ICUdata (Stichting ICU data) | ICUdata is building ETL pipelines from its data model (MetaVision EHR source data) to OMOP and asks how to store range measurements | [13][14] |
| 17 | Conversion of an Andromeda table to a pandas DataFrame (IKNL Python wrapper for OHDSI tools) | 2023 | F | IKNL | IKNL builds a Python wrapper for OHDSI tools (DatabaseConnector, FeatureExtraction) | [17] |
| 18 | Feature extraction for vantage6 federated analysis | 2023 | F | vantage6 development team (vantage6 is developed at IKNL; affiliation of the poster to confirm) | Coupling the OMOP CDM to the vantage6 federated infrastructure | [18] |
| 19 | Job posting: clinical data engineer (OMOP) for the INTONATE and OPTIMA projects | 2024 | F | Erasmus MC | Erasmus MC recruits OMOP engineers for INTONATE (multiple sclerosis, federated analysis) and OPTIMA | [19] |
| 20 | Determining characteristics of data element names that affect Usagi annotation; Assessing the FAIRness of databases on the EHDEN portal: two Dutch ICU databases | 2023 | CC publication shout-outs (Int J Med Inform) | Amsterdam UMC (Dutch ICU Data Sharing Against COVID-19 collaborators); the two ICU databases are Dutch (likely NICE and the Dutch ICU Data Warehouse; to confirm) | Usagi mapping of ICU data and a FAIR assessment of two Dutch ICU OMOP databases | [20] |
| 21 | Using OMOP for a multi-registry ICU benchmarking federated analysis: lessons learned | 2025 | CC publication shout-out (JAMIA Open) | Amsterdam UMC; the Dutch National Intensive Care Registry (NICE) | NICE took part in a federated OMOP benchmarking analysis with ICU registries in Asia and Africa | [22] |
| 22 | Large-scale characterisation of laterality-stratified breast cancer patients: a Dutch network study (poster 13) and Lessons learned from the OHDSI-NL study-a-thon on breast cancer (poster 46, "on behalf of OHDSI NL") | 2025 | EU, posters | Erasmus MC (incl. IPCI), The Hyve, IKNL (author lists match; affiliations to confirm) | **The first OHDSI NL study-a-thon**: a Dutch network study on breast cancer across Dutch OMOP databases (which databases is to confirm; likely IPCI and the Netherlands Cancer Registry) | [3] |
| 23 | Achieving consensus on an OMOP CDM for federated automated surveillance of healthcare-associated infections: a Delphi study | 2025 | EU, poster 26 | RIVM (the HAI NL project; author affiliations to confirm) | RIVM maps hospital data to SNOMED CT and the OMOP CDM for federated, automated surveillance of hospital infections (HAI NL) | [3]; [24][25] |
| 24 | Standardization of routine clinical data using OMOP: application in infectious disease research | 2025 | EU, poster 43 | Erasmus MC (incl. Erasmus MC Sophia paediatric co-authors; to confirm) | OMOP for paediatric infectious-disease research data | [3] |
| 25 | PROMOP: integrating patient-reported outcomes into OMOP (EU 2025 poster 50); Mapping PROMs to OMOP: ICHOM Hand and Wrist Set and PROMOP H2O (GL 2025 #139) | 2025 | EU, GL | Erasmus MC, **Xpert Clinics (Eindhoven)**, The Hyve (Utrecht) | Xpert Clinics' ICHOM Hand and Wrist PROMs set was mapped to OMOP **as part of EHDEN**; lessons for PROMs in OMOP. Direct input for OKR 2 | [3]; [9][12] |
| 26 | EORTC source vocabulary for quality-of-life questionnaires in OMOP | 2025 | EU, poster 53 | IKNL (co-author; to confirm) | A source vocabulary for EORTC QoL PROMs in OMOP; relevant to OKR 2 | [3] |
| 27 | Generating population-based cancer registry indicators through OMOP: breast cancer | 2025 | EU, poster 63 | IKNL (co-authors; to confirm) | Cancer-registry quality indicators computed from OMOP data across registries | [3] |
| 28 | DARWIN EU: chondrosarcoma demographics, treatment and survival 2010–2023 | 2025 | EU, poster 81 | IKNL (Netherlands Cancer Registry), LUMC (orthopaedic co-author; to confirm), Erasmus MC | A DARWIN EU study using the Netherlands Cancer Registry in OMOP | [3] |
| 29 | PREPARE-Rehab: personalised rehabilitation with AI stratification on OMOP (EU 2025 poster 97); LLM pipeline for extracting clinical data (EU 2025 poster 104); PREPARE patient-level prediction for thumb-base osteoarthritis (EU 2026 poster 94) | 2025–2026 | EU | Erasmus MC, Xpert Clinics, Radboudumc (co-author; to confirm) (affiliations by author match; to confirm) | Dutch hand and wrist data in PREPARE, with OHDSI patient-level prediction | [3][4] |
| 30 | Transforming clinical data from European cancer precision-medicine projects: PRIME-ROSE | 2025 | EU, poster 98 | Dutch co-author; organisation to confirm (possibly NKI, which runs DRUP) | PRIME-ROSE precision-oncology trial data to OMOP | [3] |
| 31 | Accelerating OMOP adoption for atopic dermatitis research across five European registers (EU 2025 poster 3); OHDSI for atopic dermatitis registries working group (forum) | 2025 | EU, F | TREAT NL/BE registry (Amsterdam UMC, LUMC and Erasmus MC are participating centres) | A TREAT taskforce working group to map AD registries (including TREAT NL) to OMOP. The EMA catalogue still records TREAT NL/BE as **not** converted to a CDM | [3]; [15]; [26] |
| 32 | Amsterdam UMC questions on drug_exposure type concepts and laboratory duplicates | 2025 | F (two threads) | Amsterdam UMC | Amsterdam UMC is **implementing OMOP to provide its researchers with clinical data** (drugs administered and prescribed; lab measurements) | [16a][16b] |
| 33 | DARWIN EU studies presented by IQVIA Netherlands (clozapine and agranulocytosis; cystic fibrosis; terbinafine) | 2026 | EU, rapid-fire talk and posters 23–25; GL 2026 #20, #64 | IQVIA Netherlands | IQVIA staff in the Netherlands run DARWIN EU studies on OMOP data | [4] p.3; [10] |
| 34 | Use of asthma medications in pregnant women: a drug utilisation study in the Netherlands | 2026 | EU, poster 90 | Erasmus MC (co-author); other co-authors probably Utrecht University and/or CBG-MEB (to confirm). A related 2026 ERS abstract uses IPCI | Drug utilisation study on IPCI (OMOP), on pregnancy and asthma | [4]; [28] |
| 35 | INDICATE Data Dictionary: 332 expert-reviewed OMOP concept sets for ICU research | 2026 | EU, software demo | INDICATE (coordinated by Erasmus MC; on the map) | Shared OMOP concept sets for the federated ICU network | [4] |
| 36 | OHDSI tooling by The Hyve: delphyne (Python ETL), Kotobuki (vocabulary updates); "OHDSI vocabulary updates with kotobuki" | 2025–2026 | EU 2025 poster 62; EU 2026 ETL tutorial | The Hyve | Open-source ETL and mapping-maintenance tools from a Dutch service provider | [3]; [5] |
| 37 | UroEvidenceHub: OMOP and OHDSI tools for urological evidence generation | 2026 | GL, poster 10 | **UroEvidenceHub (Arnhem)**, **European Association of Urology (EAU) Guidelines and Policy offices (Arnhem)**, Erasmus MC | A federated research infrastructure built on OMOP. It is the sustainability platform for PIONEER+ and PRAISE-U, and runs **ProReg**, a prospective prostate cancer registry (more than 6,600 patients from 10 sites) being harmonised to the latest OMOP CDM | [11] |
| 38 | Introduction post from a UMCG clinical epidemiologist exploring OMOP for federated learning (neonatal research, with partners in Cork) | 2026 | F | UMCG | Early individual interest at UMCG in OMOP for neonatal research; weak evidence | [19b] |
| 39 | Erasmus MC methods work on OMOP data (prediction models, phenotype tools, DARWIN EU methods, OHDSI packages) | 2023–2026 | EU and GL, many posters | Erasmus MC | Not listed one by one; confirms Erasmus MC as the methods hub | [1]–[4], [6][7][10] |

---

## 3. Organisations NOT yet on the map

| Proposed id | Organisation | Suggested category | Evidence | Confidence |
|---|---|---|---|---|
| `ueh` | **UroEvidenceHub**, Arnhem | reg | A federated OMOP-based infrastructure for urology. It is the sustainability platform of PIONEER+ (more than 65 members from 21 countries) and runs the ProReg prostate cancer registry (more than 6,600 patients, 10 sites), being harmonised to OMOP [11] | High: Dutch address printed in an OHDSI brief report |
| `eau` | **European Association of Urology (EAU)**, Arnhem | umbrella | EAU Guidelines and Policy offices in Arnhem co-author the UroEvidenceHub report [11]. A 2023 OHDSI Europe talk describes PIONEER and OPTIMA as "led by the European Association of Urology" [1] p.3 | High for the Arnhem link. Whether EAU is legally the owner of UroEvidenceHub is to confirm |
| `xpert` | **Xpert Clinics**, Eindhoven (hand and wrist care) | hosp, or a fact under `equipe` | Its ICHOM Hand and Wrist PROMs set was mapped to OMOP in EHDEN; it co-authors PREPARE and PROMOP work [9][12] | High for the OMOP work. That Xpert Clinics is part of Equipe Zorgbedrijven (already on the map) is to confirm. If so, add the facts to Equipe instead of a new node |
| `alzned` | **Alzheimer Nederland** | fund | Co-funds the Netherlands Consortium of Dementia Cohorts, whose cohorts were put into OMOP [23] | Medium (funder only, not an OMOP user) |
| `maastro` / Maastricht University | Maastro (radiotherapy clinic at MUMC+) and Maastricht University | fact under `mumc`, or a new node | Maastro converts MUMC+ oncology data to OMOP for DigiONE [2][29] and built the NCDC OMOP ETL [23] | High. Probably best kept as facts under MUMC+ |
| TREAT NL/BE | TREAT NL/BE atopic eczema registry (participating centres include Amsterdam UMC, LUMC and Erasmus MC) | reg, or a fact under `amc` | Member of the TREAT taskforce OMOP working group [15]; 2025 poster on OMOP across five European AD registers [3]. The EMA catalogue says it is not yet converted to a CDM [26] | Low to medium: OMOP work planned or in progress, not confirmed for the Dutch registry |
| vantage6 | vantage6 (open-source federated platform, developed at IKNL) | infra, or a fact under `iknl` | Forum work on coupling OMOP to vantage6 [18]; DigiONE runs on Vantage6 [29]; the map already notes Vantage6 for Erasmus MC and the IBD pilot | Medium. Suggest a fact under IKNL rather than a node |

Not added (no Dutch organisation, or evidence too weak): edenceHealth (Belgium) for EBMT; VITO (Belgium); Utrecht University (only as a probable co-author of item 34, to confirm).

---

## 4. New facts for organisations already on the map

Each fact below is new compared with `mapdata.py` (read 3 Dec 2026).

**Erasmus MC (`erasmus`)**
- Hosts the OHDSI Europe Symposium in Rotterdam (2023, 2024, 2026) and leads the European chapter and DARWIN EU coordination [1][2][4].
- Recruited OMOP data engineers for INTONATE (multiple sclerosis, federated) and OPTIMA (2024) [19].
- Co-author of the UroEvidenceHub report (urology, PIONEER+) [11] and of the NCDC dementia OMOP paper (Biomedical Imaging Group Rotterdam; Epidemiology) [23].

**IPCI (`ipci`)**
- Studies on IPCI in OMOP presented: multimorbidity in 1.8M patients (EU 2023) [1]; asthma medication in pregnancy (EU 2026 poster; ERS 2026 abstract, IPCI 2010–2023) [4][28]; Dutch breast cancer network study (EU 2025; use of IPCI to confirm) [3].

**IKNL (`iknl`)**
- Presented EURACAN rare-cancer OMOP harmonisation at OHDSI Europe 2023, plus sarcoma registry OMOP posters in 2023 and 2024 [1][2].
- Co-author of OMOP work on EORTC quality-of-life questionnaires (a source vocabulary) and on cancer-registry indicators from OMOP (EU 2025) [3].
- Netherlands Cancer Registry used in a DARWIN EU chondrosarcoma study (EU 2025) [3]; NCR in OMOP findable through the EHDEN catalogue since Oct 2023 [27].
- Builds a Python wrapper for OHDSI tools (forum, 2023) [17]; vantage6 (developed at IKNL) has worked on coupling to OMOP [18].

**The Hyve (`hyve`)**
- Presented PHEMS at OHDSI Europe 2024 [2]; co-author of DARWIN EU data-network and data-quality posters (2023–2026) [1][3][4]; co-author of the OHDSI NL breast cancer study-a-thon posters [3] and of PROMOP [3][12].
- Maintains open-source OHDSI tools Kotobuki (vocabulary-update mapping) and delphyne (Python ETL) [3][5]; staff teach OHDSI Europe tutorials (2026) [4].
- Sponsor of the OHDSI Europe Symposium (2023, 2025, 2026) [1][3][4].

**Amsterdam UMC (`amc`)**
- Implementing OMOP to provide its researchers with clinical data (drug exposure, lab measurements; forum, Sept–Oct 2025) [16a][16b].
- ICU OMOP work: the Dutch ICU Data Warehouse (EU 2023 poster) [1]; Usagi and FAIR-assessment papers on two Dutch ICU databases (2023) [20]; multi-registry federated ICU benchmarking on OMOP with NICE (JAMIA Open, 2025) [22].
- Alzheimer Center Amsterdam takes part in the NCDC dementia cohorts put into OMOP [23].
- A participating centre of TREAT NL/BE, which is in a TREAT taskforce OMOP mapping working group [15][26].

**Maastricht UMC+ (`mumc`)**
- Maastro converts MUMC+ real-world cancer data to OMOP for DigiONE (EU 2024; GL 2024) [2][29].
- Maastro built the ETL and federated learning infrastructure that put nine Dutch dementia cohorts into OMOP (NCDC, 2024) [23].

**UMC Utrecht (`umcu`)**, **LUMC (`lumc`)**, **RIVM (`rivm`)**
- All three are co-authors of the NCDC dementia OMOP paper (UMC Utrecht Julius Center; LUMC Sequencing Analysis Support Core; RIVM Center for Nutrition, Prevention and Health Services) [23].
- RIVM runs HAI NL (Harmonized Automated Surveillance of Hospital Infections on a National Level) and the "federated systems for automated surveillance" project: hospital source data is mapped to SNOMED CT and integrated into the OMOP data model; a connectathon with hospitals showed the federated data flow works; governance talks were planned for spring 2026 [24]. Presented as a Delphi study on an OMOP CDM for HAI surveillance at OHDSI Europe 2025 [3]. This moves RIVM from "engaged" to "active".
- LUMC: an orthopaedic co-author on the DARWIN EU chondrosarcoma poster (to confirm) [3].

**Radboudumc (`radboud`)**
- Co-author of the PREPARE-Rehab OMOP poster (EU 2025) [3] (affiliation to confirm).
- Works with RIVM on Surveillance4NL (text data for SARI surveillance); OMOP link not stated [24].

**NKI (`nki`)**
- Partner in ONCOVALUE, an EU project that harmonises OMOP mapping across cancer hospitals for HTA; NKI authors presented its hospital data architectures at OHDSI Europe 2024 [2][30].

**NICE (`nice`)** and **ICU data (`icudata`)**
- NICE: federated OMOP benchmarking analysis with ICU registries in Asia and Africa (JAMIA Open, 2025) [22].
- ICUdata: building ETL pipelines from its data model to OMOP, with questions on range signals from MetaVision (forum, Feb–Mar 2024) [13][14].

**EBMT (`ebmt`)**
- EBMT registry transformed to OMOP (EU 2023 poster) and an automated OMOP pipeline for the new EBMT registry (EU 2024 poster) [1][2]. The authors appear to be from a Belgian service provider; the Utrecht office's role is to confirm.

**IQVIA (`iqvia`)**
- IQVIA Netherlands staff present DARWIN EU studies on OMOP data (EU 2026 rapid-fire talk; GL 2026 posters) [4][10]. IQVIA is also a sponsor of OHDSI Europe and states that it runs federated OMOP research [4]. Supports moving IQVIA from "engaged" to "active".

**Equipe (`equipe`)** (if Xpert Clinics belongs to Equipe, to confirm)
- Xpert Clinics' ICHOM Hand and Wrist set mapped to OMOP in EHDEN; used in PROMOP and PREPARE [3][9][12]. This matches the "Pulse outcomes in OMOP" initiative on the map.

**VieCuri (`viecuri`)** (to confirm)
- A 2024 OHDSI Europe poster and OHDSI community-call poster spotlight describe converting a Dutch hospital's rheumatology department data to OMOP [2][21]. The hospital is not named. One co-author is a rheumatologist known to work at VieCuri. Confirm before adding.

**UMCG (`umcg`)**
- A UMCG clinical epidemiologist posted on the OHDSI forum (May 2026) about exploring OMOP for federated learning in neonatal research [19b]. Weak evidence; do not add unless confirmed.

**ZonMw (`zonmw`)**
- Funds NCDC (Deltaplan Dementie, ZonMw Memorabel), whose cohort data was put into OMOP [23].

**CBG-MEB (`cbg`)** (to confirm)
- Probably co-author of the 2026 asthma-in-pregnancy drug utilisation poster on IPCI [4]. Not confirmed from the source; the booklet lists only names.

---

## 5. Possible new initiatives

| Proposed id | Initiative | Members (map ids) | Areas | Status | Evidence |
|---|---|---|---|---|---|
| `studyathon` | **OHDSI NL breast cancer study-a-thon** (a Dutch network study on laterality-stratified breast cancer) | erasmus, ipci, hyve, iknl | study, aware | Done; presented April and July 2025 | [3] posters 13 and 46. Which databases took part is to confirm |
| `hainl` | **HAI NL: federated automated surveillance of hospital infections** | rivm (+ hospitals not named), radboud for Surveillance4NL (to confirm) | etl, study | Proof of concept; governance talks spring 2026 | [24][25]; [3] poster 26 |
| `ncdc` | **Netherlands Consortium of Dementia Cohorts (NCDC) in OMOP** | mumc, amc, umcu, rivm, erasmus, lumc, zonmw (+ alzned) | etl, study | Done (paper 2024) | [23]; [21] |
| `ueh` | **UroEvidenceHub / PIONEER+ / ProReg** | ueh, eau, erasmus | etl, study | Running (2026) | [11]; links to OPTIMA on the map (PIONEER and OPTIMA were led by EAU [1]) |
| `digione` | **DigiONE** (Digital Oncology Network for Europe) | mumc (Maastro) | etl, study | First phase ended April 2026 (TU Dresden) | [2][29] |
| `oncovalue` | **ONCOVALUE** | nki | etl, study | Running | [2][30] |
| `euracan` | **IKNL rare-cancer and sarcoma registry OMOP** (EURACAN) | iknl | etl | Presented 2023–2024 | [1][2] |
| `promop` | **PROMs in OMOP: ICHOM Hand and Wrist and PROMOP H2O** | erasmus, xpert/equipe, hyve | etl | Done (EHDEN), lessons published 2025 | [9][12]. Could instead be added to the existing `pulse`, `h2o` or `proms` entries |
| `treat` | **TREAT registry taskforce OMOP working group** (atopic eczema) | amc (TREAT NL/BE) | etl | Planned or in progress | [15]; [3] poster 3; [26] says no CDM yet |
| `intonate` | **INTONATE** (multiple sclerosis, federated) | erasmus | study | Recruiting 2024; current status to confirm | [19] |
| `icudwh` | ICU OMOP work by Amsterdam UMC (Dutch ICU Data Warehouse, FAIR assessment, multi-registry benchmarking) | amc, nice, icudata | etl, study | Ongoing | [1][20][22]; could be merged into the existing `icu` initiative |

---

## 6. Open questions

1. Which hospital is behind "OMOP for rheumatology data in a Dutch hospital" (EU 2024 poster 46)? Is it VieCuri, which is already mapping HiX to OMOP?
2. Which Dutch databases were in the OHDSI NL breast cancer study-a-thon (IPCI, NCR, others)? Will there be a second study-a-thon?
3. HAI NL: which hospitals take part, is the OMOP database hosted per hospital, and does RIVM want to join OHDSI NL?
4. Is Xpert Clinics part of Equipe Zorgbedrijven, and is its OMOP database the same as the "Pulse" data on the map?
5. Is UroEvidenceHub a separate legal entity, or part of EAU? Which Dutch hospitals send data to ProReg?
6. What are the affiliations of the Dutch authors on: the EBMT OMOP posters; the FHIR to OMOP ETL poster (EU 2024 #60); the PRIME-ROSE poster (EU 2025 #98); the asthma-in-pregnancy poster (EU 2026 #90; CBG-MEB? Utrecht University?)?
7. Is TREAT NL/BE being mapped to OMOP now (the EMA catalogue says no)?
8. Does the NCDC federated infrastructure still run, and on which platform (vantage6 is likely but not confirmed)?
9. Does Amsterdam UMC's research OMOP database (forum 2025) cover the whole hospital, and does it serve INDICATE and the cohort work?
10. OHDSI workgroup pages list no affiliations; Dutch leads of workgroups were not checked.

---

## 7. Sources

1. OHDSI Europe Symposium 2023, programme booklet: https://www.ohdsi-europe.org/images/symposium-2023/Materials/booklet.pdf (event page: https://www.ohdsi-europe.org/index.php/events-past-events-symposium-2023)
2. OHDSI Europe Symposium 2024, programme booklet: https://www.ohdsi-europe.org/images/symposium-2024/Materials/booklet.pdf (event page: https://www.ohdsi-europe.org/index.php/events-past-events-symposium-2024)
3. OHDSI Europe Symposium 2025 (Hasselt), event page: https://www.ohdsi-europe.org/index.php/events-past-events-symposium-2025 ; programme booklet (Google Drive, linked from the event page): https://drive.google.com/file/d/11Hr9ap8f6GBht_cg5_AtYnFDgsESUdCR/view
4. OHDSI Europe Symposium 2026, programme booklet: https://www.ohdsi-europe.org/images/symposium-2026/Program_Booklet.OHDSI.Europe.2026.pdf (event page: https://www.ohdsi-europe.org/index.php/events-past-events-symposium-2026)
5. OHDSI Europe 2026 tutorial slides "ETL Development and Updating": https://www.ohdsi-europe.org/images/symposium-2026/presentations/ETL_Development_and_Updating.pdf
6. OHDSI 2023 Global Collaborator Showcase: https://www.ohdsi.org/2023-collaborator-showcase/ ; 2023 posters handout: https://www.ohdsi.org/wp-content/uploads/2023/10/2023-Posters-Handout.pdf
7. OHDSI 2024 Global Collaborator Showcase: https://www.ohdsi.org/2024-collaborator-showcase/
8. OHDSI 2025 Global Collaborator Showcase: https://ohdsi.org/2025-collaborator-showcase/
9. OHDSI 2025 Collaborator Showcase handout: https://www.ohdsi.org/wp-content/uploads/2025/09/2025-Collaborator-Showcase-Handout.pdf
10. OHDSI 2026 Global Symposium Collaborator Showcase: https://www.ohdsi.org/ohdsi2026-showcase/
11. UroEvidenceHub brief report, OHDSI 2026 showcase #10: https://ohdsi.org/2026showcase-10 ; PDF: https://www.ohdsi.org/wp-content/uploads/2026/10/10-De-Meulder-UroEvidenceHub-brief-report-Bertrand-De-Meulder.pdf
12. "Mapping PROMs to the OMOP-CDM: ICHOM Hand and Wrist Set and PROMOP H2O", OHDSI 2025 showcase #139: https://www.ohdsi.org/2025showcase-139 ; PDF: https://www.ohdsi.org/wp-content/uploads/2025/10/139-hoogendam-Mapping-PROMs-to-the-OMOP-CDM-Insights-and-Lessons-from-the-ICHOM-Hand-and-Wrist-Conditions-Standard-Set-and-the-PROMOP-H2O-Project_report-Aniek-Markus.pdf
13. OHDSI forum, "mapping range measurements to OMOP" (ICUdata, Feb 2024): https://forums.ohdsi.org/t/mapping-range-measurements-to-omop/21046
14. OHDSI forum, "Storing a measurement with a time range in OMOP Measurements" (ICUdata, Mar 2024): https://forums.ohdsi.org/t/storing-a-measurement-with-a-time-range-in-omop-measurements/21311
15. OHDSI forum, "OHDSI for atopic dermatitis registries" (Jan 2025): https://forums.ohdsi.org/t/ohdsi-for-atopic-dermatitis-registries/23093
16. (a) OHDSI forum, "Non-standard drug type concepts" (Amsterdam UMC, Oct 2025): https://forums.ohdsi.org/t/non-standard-drug-type-concepts/24430 ; (b) "Laboratory measurement - duplicates from different measurement samples" (Amsterdam UMC, Sept 2025): https://forums.ohdsi.org/t/laboratory-measurement-duplicates-from-different-measurement-samples/24301
17. OHDSI forum, "Conversion of Andromeda Table to data.frame to pandas.DataFrame" (IKNL, Aug 2023): https://forums.ohdsi.org/t/conversion-of-andromea-table-to-data-frame-to-pandas-dataframe/19590
18. OHDSI forum, "Feature Extraction for vantage6 Federated Analysis" (May 2023): https://forums.ohdsi.org/t/feature-extraction-for-vantage6-federated-analysis/19075
19. (a) OHDSI forum, "JOB POSTING: Clinical Data Engineer at Erasmus MC" (June 2024): https://forums.ohdsi.org/t/job-posting-clinical-data-engineer-at-erasmus-mc-rotterdam-the-netherlands/21912 ; (b) OHDSI forum introduction post from UMCG (May 2026): https://forums.ohdsi.org/t/introduction-erik-koning/25432
20. OHDSI community calls 2023 (publication shout-outs, Dutch ICU papers): https://www.ohdsi.org/community-calls-2023/
21. OHDSI community calls 2024 (24 Sept 2024 publications call; poster spotlight on rheumatology OMOP in a Dutch hospital): https://www.ohdsi.org/community-calls-2024/
22. OHDSI community calls 2025 (JAMIA Open multi-registry ICU benchmarking shout-out): https://www.ohdsi.org/community-calls-2025/
23. Mateus et al., "Data harmonization and federated learning for multi-cohort dementia research using the OMOP common data model: A Netherlands consortium of dementia cohorts case study", J Biomed Inform 155 (2024) 104661, open-access PDF: https://pure.amsterdamumc.nl/ws/files/150102839/Data-harmonization-and-federated-learning-for-multi-cohort-dementia-research-using-the-omop-common-data-model.pdf (DOI 10.1016/j.jbi.2024.104661)
24. RIVM, "Onderzoek gefedereerde geautomatiseerde surveillance met hergebruik van bestaande zorgdata" (HAI NL, Surveillance4NL), read 3 Dec 2026: https://www.rivm.nl/infectieziektebestrijding/surveillance/federatieve-geautomatiseerde-surveillance
25. van Rooden et al., perspective on federated automated surveillance, Antimicrobial Resistance and Infection Control (2024): https://aricjournal.biomedcentral.com/articles/10.1186/s13756-024-01464-8 (full text not read; affiliations not checked)
26. HMA-EMA catalogue, TREAT NL/BE registry, data flows and management (CDM mapping: "No"): https://catalogues.ema.europa.eu/node/4009/data-flows-and-management
27. IKNL news, "Findable standardized data at scale in OMOP-CDM" (16 Oct 2023): https://iknl.nl/en/news/ncr-data-in-omop-cdm
28. ERS Congress 2026 abstract PA5848 (asthma medication use in pregnancy, IPCI 2010–2023), seen only as a search-result summary (page returned 403): https://publications.ersnet.org/content/erj/68/suppl70/pa5848
29. DigiONE: OHDSI 2024 Global poster #86 (Maastro listed as participating institution): https://ohdsi.org/wp-content/uploads/2024/10/86-Theophanous-Harmonization-of-routine-care-data-from-hospitals-in-the-Digital-Oncology-Network-for-Europe-Jie-Yeap.pdf ; TU Dresden news on DigiONE completion (Vantage6): https://tu-dresden.de/med/mf/imb/das-institut/news/projekt-erfolgreich-abgeschlossen-digione-i3-es-entstand-eine-digitale-infrastruktur-fuer-europaweite-forschung-mit-onkologischen-gesundheitsdaten (both seen through search-result summaries; not read in full)
30. ONCOVALUE: CORDIS project 101095245: https://cordis.europa.eu/project/id/101095245 ; ISPOR Europe 2025 abstract with NKI affiliation: https://www.ispor.org/heor-resources/presentations-database/presentation-cti/ispor-europe-2025/poster-session-4-2/one-research-objective-many-realities-mapping-data-availability-and-governance-diversity-in-oncology-research (both seen through search-result summaries; not read in full)

---

## 8. Summary

**Most important new organisations**
- **UroEvidenceHub and the European Association of Urology (both Arnhem):** an OMOP-based federated urology infrastructure (PIONEER+, ProReg prostate cancer registry) with a Dutch address. This is the clearest new Dutch OMOP organisation in the sweep [11].
- **Xpert Clinics (Eindhoven):** ICHOM Hand and Wrist PROMs mapped to OMOP in EHDEN. Probably part of Equipe, which is already on the map (to confirm) [12].
- **Alzheimer Nederland** (funder of NCDC) [23]. TREAT NL/BE and vantage6 are better added as facts than as new nodes.

**Most important new initiatives**
- **NCDC:** nine Dutch dementia cohorts put into OMOP with a federated learning set-up, involving MUMC+/Maastro, Amsterdam UMC, UMC Utrecht, RIVM, Erasmus MC and LUMC, funded by ZonMw and Alzheimer Nederland [23].
- **HAI NL (RIVM):** a national federated surveillance of hospital infections built on the OMOP data model [24]. RIVM can move from "engaged" to "active".
- **The OHDSI NL breast cancer study-a-thon (2025):** OHDSI NL's own network study [3].
- **DigiONE (MUMC+/Maastro), ONCOVALUE (NKI) and UroEvidenceHub:** EU or European cancer networks on OMOP with Dutch partners [2][11][29][30].

**Suggested map changes**
- Add nodes `ueh`, `eau` and `alzned`, and possibly `xpert` (or put it under Equipe).
- Add initiatives `ncdc`, `hainl`, `studyathon`, `ueh`, `digione` and `oncovalue`. Optionally add `promop`, `treat` and `intonate`, or merge them into `pulse`, `h2o`, `proms` and `icu`.
- Change status: RIVM to "active"; IQVIA to "active" (DARWIN EU studies run by IQVIA Netherlands).
- Add facts listed in section 4 to IKNL, The Hyve, Amsterdam UMC, MUMC+, NICE, ICU data, NKI and IPCI.

**What stayed unverified**
- Symposium booklets carry no affiliations. The affiliations marked "to confirm" are inferred from author names: the rheumatology hospital (possibly VieCuri), CBG-MEB on the asthma study, PRIME-ROSE, EBMT, and Radboudumc in PREPARE-Rehab.
- The databases used in the OHDSI NL study-a-thon.
- Whether TREAT NL/BE is in OMOP (the EMA catalogue says no).
- The ERS asthma abstract, the van Rooden 2024 paper, DigiONE and ONCOVALUE pages were seen only through search summaries, not read in full.
- OHDSI workgroup leadership by Dutch organisations was not checked.
- No forum posts were found on Dutch vocabularies (Z-Index, G-Standaard, ICPC, NHG, DHD thesaurus) for 2023–2026.
