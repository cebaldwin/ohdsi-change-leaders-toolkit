# PHEMS

**Full title:** Pediatric Hospitals as European drivers for multi-party computation and synthetic data generation capabilities across clinical specialties and data types [1]

**In one line:** A Horizon Europe project in which European children's hospitals build a federated network on OMOP-mapped data, with anonymised and synthetic data services. It is the first version of a "Paediatric Health Data Space" (PHDS) [1][2][3].

Last researched: 2026-12-03
Compiled by Claude subagent; verify before publishing.

**Name check:** The project with this acronym and Erasmus MC as a partner is CORDIS grant 101094195. CORDIS gives the full title above, lists Erasmus MC (Rotterdam) and The Hyve as Dutch participants, and tags the project with the keyword "OMOP CDM" [1]. The project website phems.eu shows the same partners and describes OMOP work [3][4][5]. This confirms the title the map assumed. No other OMOP-related project with this name was found.

## 1. Key facts

| Item | Value | Source |
|---|---|---|
| Programme | Horizon Europe, Cluster Health (HORIZON.2.1.5, tools and digital solutions); Research and Innovation Action | [1] |
| Call / topic | HORIZON-HLTH-2022-IND-13-02: scaling up multi-party computation, anonymisation and synthetic data generation | [1] |
| Grant number | 101094195 (DOI 10.3030/101094195) | [1] |
| Start date | 1 October 2023 | [1] |
| End date | 31 December 2026 on CORDIS. A January 2024 GOSH news item said September 2026, so the end date was probably extended (to confirm) | [1][6] |
| Budget | EU contribution €5,535,951.25 (same as the total cost). GOSH reports about €7m in total when UK Research and Innovation (UKRI) funding for the UK partners is included | [1][6] |
| Coordinator | HUS Helsinki University Hospital (HUS-YHTYMA), Finland | [1][4] |
| Website | https://phems.eu/ | [3] |
| CORDIS | https://cordis.europa.eu/project/id/101094195 | [1] |
| Status (Dec 2026) | Running, in its final month. The successor, the Paediatric Health Data Space (PHDS), was presented in October 2026. The FAQ expects PHDS to launch in late 2026 or early 2027 | [1][7][8] |

## 2. What it does

- Builds a decentralised health data ecosystem for European children's hospitals. Data stays at each hospital, analyses run across the hospitals as a federated network, and only aggregated results leave [1][2][8].
- Offers on-demand anonymised and synthetic datasets that researchers, SMEs and industry can share and use [1][4].
- Writes shared governance, contracts and a "Playbook" so other hospitals can join. The long-term vehicle is the PHDS, linked to the European Children's Hospitals Organisation (ECHO) [2][5][9].
- Tests all of this in three clinical use cases [2][5]:
  - UC1: cardiology benchmarking (lead: GOSH)
  - UC2: sepsis prediction in paediatric intensive care (lead: SJD Barcelona)
  - UC3: haemophilia/haematology (lead: Erasmus MC)

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- The federated network in WP2 is designed for distributed analytics and federated machine learning on data "OMOP modeled" at the four data controllers [5].
- The project set OMOP guidelines for harmonisation, ETL and variable mapping. Data controllers mapped their sepsis use case data to the OMOP CDM to meet the federated node's requirements [2].
- The cardiology benchmarking use case uses the OMOP CDM [4][6]. A 2026 BMJ Paediatrics Open abstract and poster from GOSH covers adopting the OMOP CDM for cross-centre cardiac benchmarking [10].
- The Hyve helps the data controllers build their OMOP databases and checks data and quality standards [4]. The Hyve also wrote D4.1, the report on mapping each use case's variables [11].
- Anonymisation and synthetic data generation by VEIL.AI are applied to OMOP CDM clinical datasets inside the data controllers' environments (D3.2). D3.6 discusses federated learning frameworks built for OMOP [12].
- PHEMS presented a poster and plenary talk at the 5th European OHDSI Symposium (Rotterdam, June 2024). Sofia Bazakou of The Hyve presented. The authors included Jan Willem Kuiper of Erasmus MC [13].
- The project FAQ says OMOP was chosen for its vocabulary and its use by other bodies, including the EMA. It points to OHDSI for learning resources, and asks hospitals that want to join to start by mapping their data to OMOP [8].

**Not found (to confirm):**
- Which OMOP CDM version is used.
- Whether OHDSI tools are used (WhiteRabbit, Usagi, ATLAS, HADES, the Data Quality Dashboard). None is named in the pages read.
- Which federated software is used. The sources name Tietoevry (lead of the platform work package) and Aridhia (secure research environment and the network MVP) as technology partners, but do not name a product [4][5][14].
- Multi-party computation is in the title, but no MPC tool is named in the pages read. The nearest terms are federated learning, differential privacy and privacy-enhancing technologies [2][12].

**Inferred:** PHEMS is an OMOP-based federated network of hospitals. It is separate from the EHDEN and DARWIN EU networks, but it uses the same data model.

## 4. Dutch partners

| Organisation | City | Role in PHEMS | Source |
|---|---|---|---|
| Erasmus MC (Erasmus University Medical Center Rotterdam) | Rotterdam | Beneficiary (net EU contribution €874,375). Leads WP3 (data processing functions: tool requirements, statistical support to the use cases, validation of anonymised and synthetic data). One of the four data controllers in the federated network. Leads UC3 (haemophilia) and contributes to all the use cases. Erasmus MC lists the department as IC Neonatologie, with Jan Willem Kuiper as principal investigator. Bruno de Brito Robalo (Erasmus MC) is named as a work package leader on deliverables | [1][4][5][15][16] |
| The Hyve B.V. | Utrecht (to confirm: city not stated in the sources read) | Beneficiary (SME, net EU contribution €126,312.50). Professional services partner. Supports data controllers in building their OMOP databases and in meeting quality standards. Wrote D4.1 on data requirements and mapping. Presented PHEMS at OHDSI Europe 2024 | [1][4][6][11][13] |

**Matches with the map:** Erasmus MC and The Hyve are both already on the map. No other Dutch organisation is a PHEMS partner on CORDIS or phems.eu [1][3][4]. UMC Utrecht appears only as an author affiliation on a joint paper about synthetic data across seven projects (the HealthData4EU cluster), not as a PHEMS partner [17].

## 5. Other partners

The consortium has 14 organisations [1][3][4]:
- **Children's hospitals:** HUS (Finland, coordinator), GOSH with UCL (UK), Sant Joan de Déu hospital and research foundation (Spain), Meyer Children's Hospital IRCCS (Italy) and Children's Clinical University Hospital (BKUS, Latvia).
- **Network:** ECHO, the European Children's Hospitals Organisation.
- **Technology partners:** Tietoevry (Finland), Aridhia (UK) and VEIL.AI (Finland; CORDIS shows its participation as ended).
- **Business and services partners:** Genesis Biomed (Spain) and The Hyve (Netherlands).

The four hospitals that act as data controllers are HUS, GOSH, Erasmus MC and HSJD [5]. The UK partners (Aridhia, UCL, GOSH) take no EU money and are funded by UKRI [1][6].

## 6. Links to other initiatives

- **OHDSI Europe:** PHEMS was presented at the 2024 European OHDSI Symposium in Rotterdam [13]. The FAQ refers hospitals to OHDSI [8].
- **EHDS:** The FAQ calls the EHDS the wider legal framework under which the PHDS operates. It contrasts EHDS secure processing environments, which pool individual records, with the PHDS federated model, which pools only aggregated results [8].
- **HealthData4EU cluster:** PHEMS is one of seven Horizon projects on synthetic data in this cluster, with SECURED, SYNTHIA, PHASE IV AI, FLUTE, SYNTHEMA and AISym4MED. Together they wrote a 2026 JMIR viewpoint on trust in synthetic health data [17].
- **EHDEN, DARWIN EU, Health-RI:** No link was found in the sources read (to confirm).

## 7. Suggested map entry

- **Description:** Horizon Europe project (2023–2026, coordinated by HUS Helsinki) in which six European children's hospitals build a federated network on OMOP-mapped data, with anonymised and synthetic data services. Use cases are cardiology, paediatric ICU sepsis and haemophilia. It continues as the Paediatric Health Data Space (PHDS).
- **Members (Dutch):** Erasmus MC (WP3 lead, data controller, haemophilia use case lead); The Hyve (OMOP mapping and data quality support).
- **Support areas:**
  - *Mapping & ETL:* data controllers mapped hospital data to the OMOP CDM, with The Hyve supporting the mapping [2][4][11].
  - *Studies & study-a-thons:* the three federated clinical use cases and the sepsis prediction hackathon [2][5][16].
  - *Primary–secondary data use:* reuse of hospital EHR data for research through a federated network with shared governance and a playbook, aligned with the EHDS [5][8]. To confirm whether this fits the map's definition of this area.
  - *Awareness & education:* optional and weaker. The project runs meet-up sessions on paediatric data science and presented at OHDSI Europe 2024 [7][13].
- **Status:** Running until 31 Dec 2026, then continues as the PHDS. Suggest updating the map to "Ending Dec 2026; continues as PHDS" (to confirm).
- **Open questions:** Does Erasmus MC's OMOP instance for PHEMS belong to the Sophia Children's Hospital / IC Neonatologie, or reuse the existing Erasmus MC OMOP work? Will Erasmus MC join the PHDS after 2026? Which CDM version and tools are used?

## 8. Open questions / gaps

1. End date: CORDIS says 31 Dec 2026, the 2024 GOSH news said September 2026. Probably an extension (to confirm).
2. The OMOP CDM version and the OHDSI tools used are not stated in any page read. The deliverable PDFs (D2.3, D3.2, D4.1) were not opened and may answer this.
3. The federated platform product and any multi-party computation tooling are not named.
4. Erasmus MC's internal set-up (department, data source, link to the Erasmus MC Medical Informatics OHDSI team) is not confirmed. The Erasmus MC research office page names IC Neonatologie [15].
5. The Hyve's city is not stated in the sources read.
6. How the PHDS will be run and governed after 2026, and whether Dutch hospitals other than Erasmus MC will join. The FAQ says only consortium members can take part for now [8].
7. The OHDSI Europe 2024 symposium booklet could not be read (binary PDF). The presentation details come from the Zenodo poster record [13].

## 9. Sources

1. CORDIS, "PHEMS: Pediatric Hospitals as European drivers for multi-party computation and synthetic data generation…", project fact sheet, grant 101094195. https://cordis.europa.eu/project/id/101094195. Accessed 2026-12-03.
2. CORDIS, PHEMS periodic reporting, period 1 (1 Oct 2023 – 31 Mar 2025); page last updated 27 Oct 2025. https://cordis.europa.eu/project/id/101094195/reporting. Accessed 2026-12-03.
3. PHEMS project website, home page. https://phems.eu/. Accessed 2026-12-03.
4. PHEMS, "Partners". https://phems.eu/partners/. Accessed 2026-12-03.
5. PHEMS, "The Project: Work Packages". https://phems.eu/the-project/work-packages/. Accessed 2026-12-03.
6. Great Ormond Street Hospital, "GOSH collaborating in pioneering PHEMS project to revolutionise use of health data across Europe", 18 Jan 2024. https://gosh.nhs.uk/news/gosh-collaborating-in-pioneering-phems-project-to-revolutionise-use-of-health-data-across-europe. Accessed 2026-12-03.
7. PHEMS, "News" (items Feb–Oct 2026, including the 5 Oct 2026 PHDS launch video and the spring 2026 meet-ups). https://phems.eu/news/. Accessed 2026-12-03.
8. PHEMS, "FAQs". https://phems.eu/faq/ (FAQ publication dated 21 Jan 2026). Accessed 2026-12-03.
9. Great Ormond Street Hospital, "GOSH joins European health leaders to shape the future of paediatric data sharing", 9 Apr 2026. https://gosh.nhs.uk/news/gosh-joins-european-health-leaders-to-shape-the-future-of-paediatric-data-sharing/. Accessed 2026-12-03.
10. Briggs L et al., "The power of standardisation: Adopting the OMOP CDM to enable insights from cardiac benchmarking across multiple European paediatric centres", BMJ Paediatrics Open 10(Suppl 1), 2026; Zenodo record published 26 Jan 2026. https://zenodo.org/records/18711195 (also https://phems.eu/publication/the-power-of-standardisation-adopting-the-omop-cdm-to-enable-insights-from-cardiac-benchmarking-across-multiple-european-paediatric-centres/). Accessed 2026-12-03.
11. PHEMS D4.1, "Report on Data Requirements and Available Data Mapping" (The Hyve), Zenodo, published 16 Jul 2025. https://doi.org/10.5281/zenodo.15960607. Accessed 2026-12-03.
12. PHEMS, "Public Deliverables" (list with descriptions of D2.2–D6.4). https://phems.eu/deliverables/. Accessed 2026-12-03.
13. PHEMS poster, "PHEMS: validating novel federated ecosystems for analytics and synthetic data generation methods…", 5th European OHDSI Symposium, Rotterdam, June 2024; Zenodo, published 1 Jun 2024. https://zenodo.org/records/16843335. Accessed 2026-12-03.
14. PHEMS D2.3, "PHEMS Network MVP" (Aridhia), Zenodo v2, published 8 Oct 2026. https://zenodo.org/records/23239655. Accessed 2026-12-03.
15. Erasmus MC Research Development Office, "PHEMS" project page (no date shown). https://www.erasmusmc-rdo.nl/project/phems/. Accessed 2026-12-03.
16. PHEMS, "Pediatric Sepsis Prediction Hackathon: Results and Lessons Learned", Zenodo, published 15 Aug 2025. https://zenodo.org/records/16892744. Accessed 2026-12-03.
17. Declerck J et al., "Rethinking Trust in Synthetic Health Data: Lessons From 7 European Research Initiatives", JMIR 28:e83369, 2026; Zenodo, published 29 Apr 2026. https://zenodo.org/records/20149243. Accessed 2026-12-03.

Also read but not cited for facts above: PHEMS D2.2 on Zenodo (https://zenodo.org/doi/10.5281/zenodo.15879722, Tietoevry, 30 Sep 2024: readiness assessment of the four data controllers), PHEMS "Data Ecosystem" and "Publications" pages.
