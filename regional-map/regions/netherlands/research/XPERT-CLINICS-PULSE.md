# Pulse outcomes in OMOP (Equipe Zorgbedrijven / Xpert Clinics)

**Full title:** Mapping of the Xpert Clinics ICHOM Hand and Wrist Set (Pulse outcome data) to the OMOP CDM, done as part of EHDEN [1]

**In one line:** Equipe Zorgbedrijven, the Eindhoven-based group behind the Xpert Clinics brand, has collected routine outcome data for hand and wrist care since 2011 in its quality registration system Pulse, together with Erasmus MC. As an EHDEN data partner (open call 5, December 2021) it mapped the ICHOM Hand and Wrist set (1,033 questions, 5,381 answers) to OMOP, and the lessons were presented at the OHDSI Global Symposium 2025 [1][2][3][4][5][6].

**Last researched:** 3 December 2026

> Compiled by a Claude subagent; verify before publishing.

---

## 1. Key facts

| Item | Value |
|---|---|
| Data holder | Equipe Zorgbedrijven (Equipe Zorgbedrijven Nederland B.V.), Eindhoven. It is the EHDEN data partner [4][5]; Xpert Clinics is one of its brands, not a separate data partner [5][7][8]. |
| Name "Pulse" | Equipe's quality registration system ("kwaliteitsregistratiesysteem genaamd PULSE") [9], and the name of the software platform and dataset used by the Hand Wrist Study Group ("Pulse is the software platform which we use to collect our data") [10]. |
| Pulse partners | A Pulse support page names Equipe Zorgbedrijven as initiator, Equipe Research as research arm, several Xpert Clinics entities, EVA Kliniek, MagnaFacta (management and development), Theta Studie (research) and Erasmus MC Rehabilitation and Plastic Surgery as a founding member [11] (page is a JavaScript app; content seen only via search snippets, to confirm). |
| Software underneath | GemsTracker (GEneric Medical Survey Tracker), open source under the BSD-3 licence, copyright Erasmus MC [12][13]. The Pulse support page points to the GemsTracker documentation [11]. |
| Data since | 2011 (routine outcome measurement at all practice sites) [6][14] |
| Size | Hand and wrist cohort: about 52,000 patients and 85,000 measurement tracks at the time of the 2020 design paper; over 16,500 new tracks in 2018 [6]. The PREPARE overview (2026) lists the "Pulse" hand and wrist database with 150,000 patients, start 2011 [14]. The map's figure of 600,000 patients (data holders list) was not found in any public source (to confirm; it may cover all Equipe specialties). |
| ICHOM set | ICHOM Hand and Wrist Conditions Standard Set, published 2021 and implemented at Xpert Clinics [1][15]. |
| OMOP mapping | Done "as part of the EHDEN project" [1]. Equipe joined EHDEN in open call 5, announced 17 December 2021 [4]. |
| Venue | OHDSI Global Symposium 2025, Collaborator Showcase (posters, demos and talks), listed in "Our Journey 2025" [2][3]. The OHDSI organisations list there includes "Equipe Zorgbedrijven & Erasmus MC" [2]. |
| Public mapping files | None found. No GitHub repository for the ETL or the mapping was found (GitHub search, 3 Dec 2026) [16]. |

## 2. How Equipe, Xpert Clinics and Pulse relate

- **Equipe Zorgbedrijven** is a Dutch provider of specialist outpatient care, headquartered in Eindhoven, owned with Nordic Capital since 2021 (earlier Gimv, 2015–2021) [7][8]. It works under the brands Xpert Clinics, Xpert Handtherapie, Velthuis Kliniek, Andros Clinics and Cosmedic, at more than 40 locations [17].
- **Xpert Clinics** covers orthopaedics, hand and wrist, ophthalmology, proctology, gynaecology and urology; Velthuis Kliniek covers plastic and aesthetic surgery [7]. The group grew from three clinics, one of which was Xpert Clinic (hand and wrist surgery) [8]. In 2026 Xpert Clinics took over Andros Clinics (urology) and announced eye-care cooperation with Máxima MC [18].
- **Pulse** is Equipe's outcome registration system across treatments (pain, satisfaction with appearance, quality of life, daily activities and work) [9]. For hand and wrist care, the "Pulse dataset" has 8 measurement tracks with PROMs at baseline, 6 weeks, 3, 6 and 12 months, plus PREMs, collected in routine care at Xpert Clinics Hand- en Polszorg and Xpert Handtherapie [10].
- **Hand Wrist Study Group** is the research collaboration of Xpert Clinics and Erasmus MC that analyses the data [10][19]. A 2026 report, "From Data to Impact (2020–2025)", counts 247 peer-reviewed publications and more than 15 PhD theses from Equipe's research, covering hand and wrist, orthopaedics, eye care and cosmetic surgery [19].
- **Who holds the data:** the data are collected in Equipe's clinics and Equipe is the registered EHDEN data partner [4][5][10], so Equipe is the data holder. The PREPARE paper lists the Pulse database under "Erasmus MC, Rotterdam", "collected in collaboration with Xpert Clinics" [14]; this suggests a research copy or joint governance at Erasmus MC (to confirm).

## 3. The OMOP mapping (EHDEN)

**Stated in sources:**
- The Xpert Clinics ICHOM Hand and Wrist Set ("XC") was mapped to the OMOP CDM as part of EHDEN [1].
- Besides PROMs, the set contained 3 medical surveys (e.g. pre-anaesthesia screening), 3 clinician-reported outcome measures (CROMs) and 2 patient-reported experience measures (PREMs). In total: 1,033 questions and 5,381 answers, of which 477 answers were unique [1].
- Usagi and Athena were used to find standard concepts for questionnaires, questions and answers [1].
- Design choices [1]:
  - re-use of existing vocabularies, borrowing concepts outside the observation domain where needed;
  - observation_type_concept_id "patient filled survey" for PROMs and PREMs, "healthcare professional filled survey" for CROMs;
  - qualifier concepts for timing ("in the last 7 days") and laterality ("left hand");
  - negative answers as the question concept with "No" (45878245) in value_as_concept_id;
  - most Likert answers mapped to "Grade X on a scale of 1 to 5" concepts (H2O instead mapped the actual answers);
  - the first version mapped all questions of every sent questionnaire; the next iteration will add the token status (completed, missed, open) and keep only answered questions.
- Exact Athena matches existed only for EQ-5D-5L, PROMIS and EORTC [1].
- The work was compared with H2O's PROMOP mapping in a joint report by Erasmus MC (Plastic, Reconstructive and Hand Surgery; Rehabilitation Medicine; Quality and Patient Care; Medical Informatics), Xpert Clinics, Medical University of Vienna, Ludwig Boltzmann Institutes, Vall d'Hebron, ITTM (Luxembourg) and The Hyve [1]. See H2O.md.
- The report asks the OHDSI community for a preferred way to link questions to questionnaires and to care pathways, and for more PROMs in the vocabularies [1].

**Inferred / not confirmed:**
- **Who did the ETL:** the report does not say which EHDEN-certified SME helped Equipe (The Hyve is a co-author, but for its H2O role) [1][4] (to confirm).
- **Years mapped:** the map's "2021–23, possible extension to 2011–21" comes from the internal data holders list; no public source gives the mapped period (to confirm). It fits the ICHOM set being introduced in 2021 [1].
- **CDM version, data in the EHDEN portal, DQD results:** not found (to confirm).
- **Earlier OHDSI talk:** an Erasmus MC/Xpert researcher presented "PROMs in OHDSI vocabulary" in the OHDSI Rehabilitation Workgroup in 2024 [20]; content not seen.

## 4. Use in studies

- **PREPARE-REHAB:** the hand and wrist pilot uses the "Pulse" database (Erasmus MC with Xpert Clinics, since 2011, 150,000 patients) [14]. PREPARE maps its datasets to OMOP and builds federated models with OHDSI tools (see PREPARE.md). The overview paper does not say whether the PREPARE hand and wrist data reuses the EHDEN mapping [14] (to confirm). It does note that structuring PROMs and PREMs in OMOP is still limited [14].
- **OHDSI network studies:** none found that use the Equipe/Xpert OMOP database.
- **Publications using the OMOP version:** none found. PubMed search "OMOP AND (hand wrist OR Xpert)" returned 0 hits [21]. A 2025 review in the Journal of Hand Surgery (with an Erasmus MC co-author) promotes OHDSI for hand surgery research [22]; whether it mentions the Xpert OMOP database was not checked (paywalled; to confirm).
- **Follow-on paper on PROMs in OMOP:** "Integration of Patient-Reported Outcomes into the OMOP CDM" (Stud Health Technol Inform 2026) by Medical University of Vienna, Erasmus MC and Vall d'Hebron; this is the H2O side, not the Xpert data [23].
- The non-OMOP Pulse data support many studies (comparative effectiveness, prediction models, clinimetrics) [6][19].

## 5. Status and plans

- The XC mapping is described as completed, with a next iteration planned to add questionnaire token status [1].
- No public source mentions extending the OMOP mapping to 2011–21 or to orthopaedics (to confirm; source is the internal data holders list).
- Equipe is still listed as an EHDEN data partner [5].
- Equipe is expanding (urology, eye care, women's health in 2026) [18], so Pulse may cover more specialties; whether those are OMOP-mapped is unknown.

## 6. Relevance to OKR 2 (PROMs analytics in OMOP)

- This is one of very few real, routine-care PROM datasets in OMOP in the Netherlands, with a large ICHOM set and repeated measures at fixed time points [1][10].
- Its choices differ from H2O on one key point: XC maps Likert answers to "Grade X on a scale of 1 to 5", H2O maps the actual answer text [1]. A standard PROMs analytics package would need to handle both, or the node could propose one convention.
- EQ-5D-5L and PROMIS are the PROMs with exact vocabulary matches [1]; whether they are in the Xpert set (ICHOM hand and wrist uses e.g. MHQ, PRWHE, BCTQ) is to confirm against the ICHOM set [15].
- The response-rate / token-status approach [1] is directly useful for an OKR 2 analytics standard.

## 7. Dutch organisations involved

| Organisation | City | Role | Source | On the map already? |
|---|---|---|---|---|
| Equipe Zorgbedrijven (Xpert Clinics, Xpert Handtherapie, Velthuis Kliniek) | Eindhoven | Data holder; EHDEN data partner (call 5); runs Pulse | [4][5][7][9] | Yes (as "Equipe") |
| Erasmus MC | Rotterdam | Founding member of Pulse; GemsTracker copyright holder; co-runs Hand Wrist Study Group; led the mapping report; lists the Pulse database in PREPARE | [1][11][12][14] | Yes |
| The Hyve | Utrecht | Co-author of the joint report (H2O side) | [1] | Yes |
| MagnaFacta | (not stated) | Management and development of Pulse | [11] (to confirm) | No |
| EVA Kliniek, Theta Studie | (not stated) | Listed Pulse participants | [11] (to confirm) | No |

## 8. Suggested map entry

- **Name:** Pulse outcomes in OMOP (keep).
- **Description (proposed):** Equipe Zorgbedrijven (Xpert Clinics) has collected PROMs in routine hand and wrist care since 2011 in its Pulse registration system, together with Erasmus MC. As an EHDEN data partner (2021) it mapped the ICHOM Hand and Wrist set (1,033 questions, 5,381 answers) to OMOP, and compared the approach with H2O's PROM mapping at the OHDSI Symposium 2025. The Pulse hand and wrist database is also one of the PREPARE-REHAB datasets.
- **Members:** Equipe; add Erasmus MC.
- **Support areas:** *Mapping & ETL*: keep [1]. *Studies*: keep only as "PREPARE pilot" if the PREPARE data uses OMOP; no OHDSI network study found (to confirm).
- **Status:** "Mapped (ICHOM set, EHDEN); next iteration planned" [1].
- **Revised open question:** Which years are in OMOP and is the mapping maintained? Can the XC and H2O PROM conventions be aligned as a test case for OKR 2?

## 9. Open questions / gaps

1. The 600,000-patient figure and the mapped years (2021–23) come only from the internal list.
2. Which SME did the EHDEN ETL, which CDM version, and is the database live in the EHDEN portal?
3. Whether the PREPARE hand and wrist dataset reuses the EHDEN mapping, and whether it sits at Equipe or Erasmus MC.
4. Whether the mapping tables (source-to-concept maps) can be shared.
5. Contents of the Pulse support page [11] and the "From Data to Impact" PDF [19] (could not be loaded).
6. Plans for orthopaedics and other specialties.

## 10. Sources

All accessed 3 December 2026.

1. Hoogendam L, Verbeij L, Markus A, et al., "Mapping PROMs to the OMOP-CDM: Insights and Lessons from the ICHOM Hand and Wrist Conditions Standard Set and the PROMOP H2O Project" (OHDSI, uploaded Oct 2025). https://www.ohdsi.org/wp-content/uploads/2025/10/139-hoogendam-Mapping-PROMs-to-the-OMOP-CDM-Insights-and-Lessons-from-the-ICHOM-Hand-and-Wrist-Conditions-Standard-Set-and-the-PROMOP-H2O-Project_report-Aniek-Markus.pdf
2. OHDSI, "Our Journey 2025" (Collaborator Showcase list, p. 36–37; organisations list, p. 22–23). https://www.ohdsi.org/wp-content/uploads/2025/10/OurJourney-2025.pdf
3. Same as [1]: file sits in the OHDSI October 2025 upload folder, consistent with the Global Symposium 2025.
4. EHDEN, "EHDEN expands its federated network by 50% adding 49 new Data Partners", 17 Dec 2021 (open call 5). https://www.ehden.eu/ehden-grows-its-federated-network-by-adding-49/
5. EHDEN, Data Partners list (Netherlands, Noord-Brabant). https://ehden.eu/datapartners/
6. Selles RW, et al., "Routine Health Outcome Measurement: Development, Design, and Implementation of the Hand and Wrist Cohort", Plast Reconstr Surg 2020;146(2):343–354. https://repub.eur.nl/pub/129360
7. Nordic Capital, portfolio page Equipe Zorgbedrijven. https://www.nordiccapital.com/portfolio-cases/investments/equipe-zorgbedrijven/
8. Gimv, portfolio page Equipe Zorgbedrijven. https://www.gimv.com/en/node/4076
9. Equipe Zorgbedrijven, "Kwaliteit". https://www.equipezorgbedrijven.nl/kwaliteit/
10. Hand Wrist Study Group, "Dataset" and "Data content". https://www.handwriststudygroup.org/dataset ; https://www.handwriststudygroup.org/data-content
11. Pulse support page (Velthuis Kliniek / Xpert Clinics patient portal). https://mijn.velthuiskliniek.nl/contact/support (content seen via web search only)
12. GemsTracker library, README and LICENSE (BSD-3, "Copyright (c) 2016, Erasmus MC"). https://github.com/GemsTracker/gemstracker-library
13. GemsTracker project site. https://gemstracker.org (certificate error when fetched)
14. Kiekens C, et al., and the PREPARE Group, "Commonalities in Rehabilitation Data Across Diverse Health Conditions: A Comparison of Seven Large European Databases", J Rehabil Med 2026;58:jrm45495. https://medicaljournalssweden.se/jrm/article/download/45495/53353?inline=1
15. ICHOM, Hand and Wrist Conditions standard set. https://www.ichom.org/portfolio/hand-and-wrist-conditions/
16. GitHub repository search for "xpert omop", "hand wrist omop", "ichom hand wrist omop", "pulse omop etl" (no results). https://github.com/search?q=hand+wrist+omop&type=repositories
17. Equipe Zorgbedrijven, home page. https://www.equipezorgbedrijven.nl/
18. Equipe Zorgbedrijven, news. https://www.equipezorgbedrijven.nl/nieuws/
19. Hand Wrist Study Group, "From Data to Impact: Five Years of Scientific Research at Equipe Zorgbedrijven", 17 Nov 2026. https://www.handwriststudygroup.org/post/from-data-to-impact-five-years-of-scientific-research-at-equipe-zorgbedrijven
20. OHDSI Rehabilitation Workgroup, OKR slides, 4 Feb 2025. https://ohdsi.org/wp-content/uploads/2025/02/Rehabilitation-2025.pdf
21. PubMed search "OMOP AND (hand wrist OR Xpert)", 0 results. https://pubmed.ncbi.nlm.nih.gov/?term=OMOP+AND+%28hand+wrist+OR+Xpert%29
22. Hum R, et al., "Observational Health Data Science and Informatics and Hand Surgery Research: Past, Present, and Future", J Hand Surg Am 2025;50(3):363–367. https://pubmed.ncbi.nlm.nih.gov/39425718/
23. Jouned A, et al., "Integration of Patient-Reported Outcomes into the OMOP Common Data Model", Stud Health Technol Inform 2026;336:1937–1938. https://pubmed.ncbi.nlm.nih.gov/42175250/
