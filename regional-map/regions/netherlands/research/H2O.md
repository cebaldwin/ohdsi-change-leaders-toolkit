# H2O: Health Outcomes Observatory

**Full title:** H2O Health Outcomes Observatory [1]

**In one line:** An IMI2 public-private project (Oct 2020 to Mar 2026) that set up patient-centred, non-profit "observatories" in Austria, Germany, the Netherlands and Spain, plus a pan-European umbrella in Denmark, to collect standardised patient-reported outcomes (PROs) alongside clinical data; the observatories use the OMOP CDM, and PROMs were mapped to OMOP in the project's PROMOP work [1][3][7][8].

**Last researched:** 3 December 2026

> Compiled by a Claude subagent; verify before publishing.

---

## 1. Key facts

| Item | Value |
|---|---|
| Programme | Horizon 2020, Innovative Medicines Initiative 2 (IMI2), call H2020-JTI-IMI2-2019-18 (two-stage), topic IMI2-2019-18-02 "Health Outcomes Observatories"; Research and Innovation Action [1] |
| Grant number | 945345 (DOI 10.3030/945345) [1] |
| Start date | 1 October 2020 [1][2] |
| End date | 31 March 2026 [1][2][3]. Earlier documents gave 30 September 2025 (60 months) [9]; the end date was extended (inferred from [1] vs [9]). |
| Budget | Total EUR 22,741,031; EU contribution EUR 10,476,687; EFPIA in-kind EUR 11,940,094; associated partners EUR 168,000; other EUR 156,250 [1][2] |
| Coordinator | Medizinische Universität Wien (Medical University of Vienna), Austria; coordinator Tanja Stamm [1][2] |
| Project leader (industry) | Takeda (Meni Styliadou) [2][9] |
| Website | https://health-outcomes-observatory.eu (now a project archive and academic collaboration site) [3] |
| CORDIS | https://cordis.europa.eu/project/id/945345 [1] |
| IHI factsheet | https://www.ihi.europa.eu/projects-results/project-factsheets/h2o [2] |
| Status | Project closed (CORDIS) [1]. The IHI factsheet still says "ongoing" [2]; CORDIS is the more recent record. The legal entities it created (national observatories, pan-European observatory) continue to exist as of Oct 2026 [8]. |

## 2. What it does

- H2O built "health outcomes observatories": independent, not-for-profit organisations in which patients report their health outcomes through digital tools (including an app) in a standardised way, and keep control over who uses their data [2][3][8].
- Patient-reported data are combined with clinical data and shown back to patients and clinicians in dashboards, to support shared decision-making; aggregated data can be made available for research, regulatory and HTA use [4][8][12].
- Starting disease areas: diabetes, inflammatory bowel disease (IBD) and cancer (metastatic breast cancer and lung cancer) [2][5][8].
- Core outcome sets were agreed per disease through Delphi studies; ICHOM accredited the H2O metastatic breast cancer set [5]. A generic patient agreement (consent) was developed [5].
- National observatories were founded in Spain (May 2022), the Netherlands (July/Aug 2022), Austria (Sept 2022) and Germany (Sept 2023); a pan-European observatory based in Denmark was launched in June 2024 [9][11].
- The H2O Insights Centre (launched Oct 2024) publishes an aggregated snapshot of patient demographics from the national observatories [5][11].
- About 2,000 patients took part from 2023 onward, around 77% of them in Austria [8].

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- The observatories use common data standards, including the OMOP Common Data Model, together with shared outcome sets and interoperable platforms [8].
- Within H2O, the **PROMOP** initiative tested whether the H2O core outcome set could be mapped to the OMOP CDM [7]. The core set had 207 PROM questions, 147 PROM answers and 108 clinical variables [7].
- A shared mapping document (H2O outcomes to OMOP concepts, found with Athena) was drawn up peer-review style by all H2O partners "that have OMOP data", and was used as the ETL guide at all sites [7].
- Mapping choices recorded in [7]: re-use existing vocabularies (OMOP Extension, LOINC, SNOMED); qualifier concepts for timing and laterality; observation type "patient filled survey"; actual answers rather than Likert grades; an H2O-specific coding system linking disease to questionnaire (e.g. lung cancer to EORTC), questions and answer sets; and a proposal to link questionnaires to visits by time via visit_occurrence_id.
- Exact Athena matches were found only for EQ-5D-5L, PROMIS and EORTC [7].
- This work was presented as a report by Erasmus MC (Lisa Hoogendam, Aniek Markus, Ruud Selles and others), MedUni Vienna, Vall d'Hebron, ITTM (Luxembourg) and The Hyve, comparing it with the Xpert Clinics ICHOM Hand and Wrist mapping done in EHDEN [7]. It calls on the OHDSI community to agree a preferred way to link questions to questionnaires and care pathways, and to add more PROMs to the vocabularies [7].
- Next steps named in Oct 2026: validate the PROM-to-OMOP mappings across observatories and share reusable specifications combining PRO and clinical data [8].
- Architecture: a hybrid federated and centralised model; data stay in country-specific platforms under national law, and the pan-European observatory coordinates standards and compliant sharing [1][5][8][18].

**Inferred / not confirmed:**
- The PDF of [7] sits in the OHDSI website's 2025 upload folder, so it was most likely a 2025 OHDSI Global Symposium contribution (inferred from the URL; to confirm).
- OMOP CDM version used by the observatories: not stated in any source read (to confirm).
- No source read mentions use of OHDSI analytics tools (ATLAS, HADES, Achilles, DQD) or an OHDSI network study run on H2O data.
- CORDIS reporting and deliverable titles do not mention OMOP at all [5][6]; OMOP use is documented only in [7] and [8].

## 4. The Dutch observatory (H2O Nederland, H2O-NL)

- **Legal form:** independent non-profit association (vereniging zonder winstoogmerk), based in Rotterdam; founding deed signed 22 July 2022 [4][8][12][13].
- **Initiators:** Erasmus MC and Takeda Nederland [4][12][13][14].
- **Governance (2022):** board members from Erasmus MC (Linetta Koppert, Anouk Neureiter di Torrero) and Takeda Nederland (Jolanda Koenders and Marc Broeren per [12][13]; the current H2O page lists Aarnoud Overkamp and Marc Broeren [4]). Supervisory board chaired by Prof. Mieke Hazes (Erasmus MC), with Dr. Cor Oosterwijk (VSOP, Dutch patient alliance for rare and genetic disorders) as a member [4][12][15]. Structure: General Assembly, Board, Supervisory Board [8].
- **H2O-NL as a project partner:** listed on CORDIS as a beneficiary (Rotterdam, activity type "Other", EU contribution EUR 4,687.50) [1][2].
- **Scope:** project-wide areas were diabetes, IBD and cancer [12][13]; Dutch-specific disease areas are not stated in any source read (to confirm). Dutch sites are reported as roughly 3 clinics, 1 registry and 1 patient organisation (table layout in [8] is unclear; to confirm). Medical professionals are the largest stakeholder group in the Dutch observatory [8].
- **Data / platform:** an EHR-linked, country-specific PRO platform with local storage and patient consent [8]; vendor not named. Whether the Dutch observatory holds data in OMOP is not stated specifically (to confirm; [8] says observatories in general use OMOP).
- **Hospitals:** none named besides Erasmus MC [13]. Erasmus MC was a collaborator on the planned H2O-F multi-country feasibility study, which was withdrawn after an Italian ethics committee refusal [16].
- **Status after March 2026:** H2O-NL is described in Oct 2026 as an existing not-for-profit entity with its own board, and national observatories are said to run local projects applying the H2O approach [8]. No source read names its funding after the project, its current activity level or patient numbers (to confirm). A search snippet claimed the Dutch observatory must be financed by members and data users after IMI funding ends, but the pages read did not confirm this [12][13][14][15].
- **Contact:** a generic observatory mailbox is listed on the H2O-NL page [4].

## 5. Dutch partners

| Organisation | City | Role in H2O | Source | On the map already? |
|---|---|---|---|---|
| Erasmus MC (Erasmus Universitair Medisch Centrum Rotterdam) | Rotterdam | Beneficiary (EU contribution EUR 1,279,661); Executive Committee member; co-initiator of H2O-NL; Medical Informatics and Plastic Surgery/Rehabilitation staff led the PROMOP OMOP mapping report | [1][7][9][12] | Yes |
| Stichting Integraal Kankercentrum Nederland (IKNL) | Utrecht | Beneficiary, research organisation (EUR 563,812.50); IKNL researchers led the H2O lung cancer core outcome set | [1][17b] | Yes |
| The Hyve BV | Utrecht | Beneficiary, SME (EUR 536,250); co-author of the PROMOP OMOP mapping report | [1][7] | Yes |
| Health Outcomes Observatory Nederland (H2O-NL) | Rotterdam | Beneficiary ("Other", EUR 4,687.50); the Dutch national observatory | [1][4] | No (to consider) |
| Takeda Nederland | (not stated) | Co-initiator and board of H2O-NL. Not a beneficiary itself; Takeda Pharmaceuticals International AG (Switzerland) is the EFPIA project leader | [1][12][14] | No |
| VSOP | (not stated) | Director on H2O-NL supervisory board | [15] | No |
| Radboudumc, Amsterdam UMC, Longkanker Nederland | Nijmegen, Amsterdam, Utrecht | Co-authors of the H2O lung cancer core outcome set only; not project partners | [17b] | Radboudumc / Amsterdam UMC: check map |

Not found as partners: Health-RI, other UMCs (as beneficiaries), Zorginstituut Nederland (a 2022 news item says it helped set up the pan-European observatory, but the page could not be loaded; to confirm).

## 6. After the project: sustainability and follow-up

- All four national observatories and the pan-European observatory were set up as not-for-profit legal entities with independent boards, designed to be self-sustaining and attract further funding [5][8].
- **Pan-European Health Outcomes Observatory (PEO):** based in Denmark (Copenhagen/Nordhavn), launched June 2024, set up under a collaboration agreement with Aarhus University Hospital; board includes the chair of the Danish Medicines Council [1][5][9]. It coordinates governance, standardisation and new observatories, and is developing a business strategy for members' financial sustainability [8].
- The Pan-European H2O is a partner in a **new IHI project** (name not given) [8] (to confirm which).
- Collaboration with the European Medicines Agency on using routine PROs as regulatory evidence (lung cancer and diabetes case studies) and with HTA bodies on Joint Clinical Assessment [8].
- The consortium decided to launch an "H2O Forum" to guide future innovation [5]; no later source confirms it exists.
- Industry partnership: H2O and Elekta Kaiku (Oct 2025) on standardised real-world cancer outcomes [3][11].
- Deliverables on sustainability exist ("H2O Exploitation and sustainability strategy"; "Stakeholder value propositions and sustainability success factors") but only titles were visible [6].
- Netherlands: nothing found on a hand-over to a national body (e.g. Health-RI, Zorginstituut) or on dedicated post-2026 funding for H2O-NL.

## 7. Links to other initiatives

- **OKR 2 (PROMs in OMOP):** strongest link. PROMOP is a worked PROM-to-OMOP mapping with documented design choices and an open request to the OHDSI community for conventions [7]. Erasmus MC Medical Informatics and The Hyve are the Dutch people who did it [7].
- **EHDEN:** the PROMOP report compares H2O with the Xpert Clinics ICHOM Hand and Wrist set mapped to OMOP in EHDEN [7]. Xpert Clinics (Eindhoven) is a Dutch data source with OMOP PROMs.
- **ICHOM:** collaboration agreement (July 2022) and accreditation of the metastatic breast cancer set [5][11].
- **EORTC:** collaboration on PRO standardisation (Apr 2024) [11].
- **EHDS:** H2O presents itself as a test case or forerunner for the European Health Data Space [5][9]; EP roundtable June 2025 [11].
- **DARWIN EU:** no link found. EMA collaboration is on PROs for regulatory evidence [8], not via DARWIN EU (to confirm).
- **Health-RI / Dutch national programmes:** no link found.

## 8. Suggested map entry

- **Name:** H2O (Health Outcomes Observatory)
- **Description (proposed):** EU (IMI2) project, October 2020 to March 2026, that set up non-profit observatories in four countries, including H2O Nederland in Rotterdam, to collect patient-reported outcomes alongside clinical data. The observatories use the OMOP CDM, and H2O's PROMOP work mapped its PROM core outcome set to OMOP as a shared ETL guide.
- **Members (Dutch):** Erasmus MC, IKNL, The Hyve; add H2O Nederland (H2O-NL) as the Dutch observatory (to confirm with the map owners whether entities, not only partners, go on the map).
- **Support areas:**
  - *Mapping & ETL*: add. PROMOP produced a shared PROM-to-OMOP mapping used as the ETL guide at all sites [7].
  - *Primary–secondary data use*: add. PROs gathered in routine care for patients and clinicians are reused for research, regulatory and HTA evidence [8].
  - *Studies & study-a-thons*: keep only if confirmed. No OMOP-based network study or study-a-thon was found; the H2O-F feasibility study was withdrawn [16] (to confirm).
  - *Awareness & education*: optional. The project produced education and clinical implementation material [6], but not OMOP-specific.
- **Status:** EU project ended 31 March 2026; Dutch observatory (H2O-NL) and pan-European observatory continue as legal entities [1][8].
- **Revised open question:** Is H2O Nederland still collecting PROs after March 2026, is the data held in OMOP, and could its PROMOP mapping become the Dutch convention for PROMs in OMOP (OKR 2)?

## 9. Open questions / gaps

1. Current activity, funding and patient numbers of H2O-NL after March 2026; which Dutch hospitals contribute data.
2. Dutch disease areas (diabetes, IBD, breast and lung cancer all, or a subset?).
3. Whether H2O-NL data is actually stored in OMOP, and which CDM version and vocabulary version.
4. Whether the PROMOP mapping document (and custom H2O codes) is public, e.g. on Zenodo or GitHub.
5. Name of the new IHI project the pan-European H2O joined [8].
6. The roles of IKNL and The Hyve beyond the items above (The Hyve possibly technical platform; not confirmed).
7. Zorginstituut Nederland's role in the pan-European observatory (2022 page returned 404).
8. Venue of the PROMOP report [7] (likely OHDSI Global Symposium 2025).
9. Exact current H2O-NL board (sources differ on the Takeda member).

## 10. Sources

All accessed 3 December 2026.

1. CORDIS, "H2O Health Outcomes Observatory", project 945345. https://cordis.europa.eu/project/id/945345
2. IHI, project factsheet H2O. https://www.ihi.europa.eu/projects-results/project-factsheets/h2o
3. H2O project website, home page. https://health-outcomes-observatory.eu/
4. H2O website, "H2O Nederland". https://health-outcomes-observatory.eu/h2o-nederland/
5. CORDIS, periodic reporting, period 4 (1 Oct 2023 to 30 Sep 2024; page updated 26 May 2025). https://cordis.europa.eu/project/id/945345/reporting
6. CORDIS, project results and deliverables list (page updated 7 Nov 2026). https://cordis.europa.eu/project/id/945345/results
7. Hoogendam L, Verbeij L, Markus A, et al., "Mapping PROMs to the OMOP-CDM: Insights and Lessons from the ICHOM Hand and Wrist Conditions Standard Set and the PROMOP H2O Project" (OHDSI, uploaded Oct 2025). https://www.ohdsi.org/wp-content/uploads/2025/10/139-hoogendam-Mapping-PROMs-to-the-OMOP-CDM-Insights-and-Lessons-from-the-ICHOM-Hand-and-Wrist-Conditions-Standard-Set-and-the-PROMOP-H2O-Project_report-Aniek-Markus.pdf
8. "Embedding patient voice within European healthcare: achievements and future directions of the health outcomes observatory", Journal of Patient-Reported Outcomes 10:184, published 8 Oct 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC13650199/ (also https://link.springer.com/article/10.1186/s41687-026-01221-y)
9. H2O press release, "H2O launches pan-European Observatory and shows how the EHDS can work in practice", 5 June 2024. https://health-outcomes-observatory.eu/wp-content/uploads/2024/06/20240605_H2O-launches-pan-European-Observatory-.pdf
10. H2O website, "Partners". https://health-outcomes-observatory.eu/partners/
11. H2O website, "News" (list of items 2020 to Oct 2025). https://health-outcomes-observatory.eu/news/
12. H2O website, "H2O Observatory Launched in the Netherlands", 16 Aug 2022. https://health-outcomes-observatory.eu/2022/08/16/announcing-h2o-netherlands/
13. Skipr, "Platform voor Europese uitwisseling zorgdata nu ook in Nederland gelanceerd", 15 Aug 2022. https://www.skipr.nl/nieuws/platform-voor-europese-uitwisseling-zorgdata-nu-ook-in-nederland-gelanceerd
14. Takeda Nederland, "Takeda ondertekent oprichtingsakte van het eerste Nederlandse observatorium", 17 Aug 2022. https://www.takeda.com/nl-nl/nieuws/2022/takeda-ondertekent-oprichtingsakte-van-het-eerste-nederlandse-observatorium/
15. VSOP, "Eerste 'observatorium' voor uitwisseling zorgdata op Europees niveau in Nederland", 15 Aug 2022 (posted 8 Sep 2022). https://vsop.nl/actueel/eerste-observatorium-voor-uitwisseling-zorgdata-op-europees-niveau-in-nederland/
16. ClinicalTrials.gov, NCT06833892 "H2O-F" feasibility study (status: withdrawn). https://clinicaltrials.gov/study/NCT06833892
17. Health Outcomes Observatory, "An exploration into Predictors of Sustained Engagement in the Health Outcomes Observatories (H2O)", Zenodo preprint, 31 Mar 2026 (abstract not visible). https://zenodo.org/records/19692977
17b. de Rooij B, van den Hurk C, et al., "Development of an updated, standardized, patient-centered outcome set for lung cancer", Zenodo, 15 Jun 2022. https://zenodo.org/records/6645769
18. i-HD, "H2O" project page. https://www.i-hd.eu/rd-and-collaborative-projects/h2o/

Not loadable: Zorginstituut Nederland news item of 9 Feb 2022 on the pan-European observatory (HTTP 404), https://english.zorginstituutnederland.nl/latest/news/2022/02/09/pan-european-h2o-health-outcomes-observatory
