# INDICATE

**Full title:** A federated INfrastructure for Data of Intensive CAre uniTs in Europe [5]
(also given as "A Federated Infrastructure for ICU Data across Europe" [4])

**In one line:** An EU Digital Europe project, coordinated by Erasmus MC, that builds a federated
European infrastructure for intensive care (ICU) data, with OMOP CDM as the target data model at
every participating hospital. [1][5]

- Last researched: 2026-12-03
- Researcher note: compiled by Claude subagent; verify before publishing.

**How the right "INDICATE" was confirmed.** Several unrelated projects share the name. This one
was identified by three independent matches: (a) the project site and deliverables carry Digital
Europe grant agreement 101167778 and call DIGITAL-2023-CLOUD-AI-04-ICU-DATA [1][5]; (b) Erasmus MC
is named as coordinator (Michel van Genderen) by the project site, a partner news item and Dutch
press [2][3][7]; (c) deliverable D2.1 states that OMOP CDM is the target format for all sites [5].
A CORDIS record that turned up in search (ID 101220027) is a different ICU project and is not used
here.

---

## 1. Key facts

| Item | Value | Source |
|---|---|---|
| Programme | EU Digital Europe Programme (DIGITAL-2023), call DIGITAL-2023-CLOUD-AI-04-ICU-DATA | [1][5] |
| Grant agreement | 101167778 | [1][5] |
| Start date | 1 December 2024 (public launch 2 December 2024) | [4][5][2] |
| End date | 31 May 2028 (42 months) | [4][5] |
| Budget / EU contribution | About EUR 10 million, per Dutch press; official EU figure **to confirm** | [3] |
| Coordinator | Erasmus MC, Rotterdam; Dr Michel van Genderen (coordinator, WP1 lead) | [2][3][9] |
| Co-coordinator | Prof. Christian Jung, Heinrich-Heine-Universität / University Hospital Düsseldorf (WP6 lead) | [2][9] |
| Consortium size | 33 partner organisations listed on the site; 15 data providers listed in D2.1 | [8][5] |
| Website | https://indicate-europe.eu/ | [1] |
| CORDIS | No CORDIS record found (cordis.europa.eu/project/id/101167778 returns 404; Digital Europe grants may not be on CORDIS). EU Funding & Tenders page **to confirm** | [21] |
| Status | Running. EU review held 19 November 2026; datathon and consortium meeting (Barcelona) planned for 2027 | [10][11] |

## 2. What it does

ICU datasets at single hospitals are often too small to train and test AI models. INDICATE is
building a shared, secure infrastructure so that ICU data from hospitals across Europe can be
analysed without the data leaving each hospital: software goes to the data, and only results
(aggregates or model parameters) come back [4][6][5]. It covers common data models, governance and
a business model to keep the infrastructure running after the project, the technical platform, and
education and training [4][9]. Six clinical use cases test the infrastructure [1][12]:

1. European ICU Data Space (formerly "MIMIC-EU"), an atlas of anonymised acute care cases (lead: UDUS, Düsseldorf) [13]
2. Early detection of organ failure (lead: AP-HP, Paris) [12]
3. Virtual digital twin of mechanical ventilation (lead: Paul Elbers, **Amsterdam UMC**) [14]
4. Prediction of neonatal and paediatric sepsis (lead: Rob Taal, **Erasmus MC**) [15]
5. Quality benchmarking dashboards (lead: Universitätsmedizin Greifswald) [16]
6. Grand Rounds Workspace, a shared workspace for ICU case reviews (lead: University Hospital Düsseldorf) [12]

The project says it supports the European Health Data Space (EHDS) and follows GDPR and FAIR
principles [4][17].

## 3. How it uses OMOP / OHDSI

**Stated in sources**

- OMOP CDM is the target format for harmonisation across all sites; all local ICU data are mapped
  to OMOP during ETL [5]. The data management plan in D2.1 says the project will primarily use the
  OHDSI OMOP CDM, with HL7 FHIR alongside it [5].
- FHIR is used two ways: as ETL input where hospitals already expose FHIR, and as an output layer so
  AI tools and dashboards can reach OMOP-transformed data [5][9].
- CDM version: OMOP CDM v5.4. The project's ICU data space paper (Intensive Care Medicine, Dec 2026)
  says participation requires OMOP v5.4 and standard vocabularies (SNOMED CT, LOINC, RxNorm, UCUM)
  [18]. WP2 describes v5.4 as the current baseline and notes its limited support for time series [9].
- Vocabularies in the minimal dataset: SNOMED CT, LOINC, RxNorm, ICD-10, UCUM, plus DICOM and
  HealthDCAT-AP for images and metadata [5].
- ETL is done locally by each data provider, following the OHDSI and IMI EHDEN approach; data
  quality is reported before metadata are published to a central catalogue [9]. Data quality and
  audits are based on OHDSI and EHDEN practice and the Book of OHDSI [9][5].
- WP2 plans to propose an OMOP CDM extension for high-frequency time-series (bedside monitor) data
  and to engage the OHDSI CDM working group [9].
- The INDICATE Data Dictionary: open-source, browser-based, over 300 ICU concept sets with ETL
  guidance, linked to the OHDSI Athena vocabulary browser; presented with a live demo at the OHDSI
  Europe Symposium 2026 in Rotterdam (20 April 2026) [19][5].
- Federated architecture: only aggregated study results go to the INDICATE Portal; no patient-level
  data leave the hospital [6]. Federated learning uses the Flower framework (agreement with Flower
  Labs, Nov 2026) [20].
- OMOP training for data providers: an April 2026 session on the OMOP CDM was led by Maxim Moinat
  (**Erasmus MC**), with an ETL session planned next; a further "OMOP Practitioner" expert training
  followed in June 2026 [22][11].

**Inferred (not stated directly)**

- That this is an OHDSI-style federated network (OMOP v5.4 + standard vocabularies + local ETL +
  central aggregation) comparable to EHDEN. Sources do not name specific OHDSI analytics tools
  (ATLAS, HADES, Achilles, Data Quality Dashboard); whether these are used is **to confirm** [9][19].
- The central platform is Azure-based (Entra ID, App Service, API Management) with local "landing
  zones"; WP4 references the DARWIN EU safe processing environment as a model [23]. How OMOP
  analyses are actually executed at nodes is **to confirm**.
- Number of sites already converted to OMOP: not stated in any source read. **To confirm.**

## 4. Dutch partners

| Organisation | City | Role in INDICATE | Source | Already on the map? |
|---|---|---|---|---|
| Erasmus MC (Erasmus Universitair Medisch Centrum Rotterdam) | Rotterdam | Coordinator (WP1, Michel van Genderen); technical lead Jan van den Brand (WP2/WP3/WP4 task lead, author of D3.1); OMOP training (Maxim Moinat, WP2 task lead); sepsis use case lead (Rob Taal); data provider (EHR from 2017, about 2,500 ICU patients/year) | [2][3][9][24][15][22][5] | Yes (UMC) |
| Amsterdam UMC (Stichting Amsterdam UMC) | Amsterdam | Data provider (EHR from 2016, about 3,300 patients/year; AmsterdamUMCdb 2003–2023); leads the mechanical ventilation digital twin use case (Paul Elbers); WP6 task lead | [5][14][12] | Yes (UMC) |
| UMC Utrecht (Universitair Medisch Centrum Utrecht) | Utrecht | Data provider (EHR from 2011, about 2,400 adult ICU patients/year). Other role not found | [5][8] | Yes (UMC) |
| KPMG Advisory NV | NL (city **to confirm**) | WP3 governance and business model (task leads Mark Driessen, Anouk Kruiswijk; co-author D3.2); WP4 technical infrastructure contributors; hosted a design workshop in Rotterdam (Sept 2025) | [24][23][11] | Probably not (**to check**) |
| Cradeq B.V. | NL (city **to confirm**) | WP5 task lead (Maarten Ligtenberg); author of D5.2 knowledge transfer platform MVP; co-author D4.1; the INDICATE Wiki login runs on a Cradeq domain | [25][23][1] | Probably not |
| Stichting Family and Patient Centered Intensive Care (FCIC) | **to confirm** | Listed as partner; role not found in sources read | [8] | Probably not |
| Philogirl | NL (inferred from .nl site; **to confirm**) | WP5 communication (Maaike van Zuilen, co-author D5.1); builds the project website | [25][23][8] | No |
| Philips | **to confirm** | Partner list shows "Philips France Commercial"; WP2 page links philips.nl. Philips MDIP is the planned platform for high-frequency monitor data (task 2.3). Whether a Dutch Philips entity is a partner is **to confirm** | [8][9] | Yes (Philips) |

Notes: countries in the partner list [8] are inferred from names and web domains; the site gives
no cities or roles. The three Dutch UMCs are the only Dutch data providers in D2.1 [5].

## 5. Other partners (summary)

33 organisations are listed [8]. Beyond the Netherlands: Germany (UKD/Heinrich-Heine-Universität
Düsseldorf, Charité Berlin, Universitätsmedizin Greifswald, Fraunhofer), France (AP-HP, CHU Rennes,
Université de Rennes, INSERM, Sorbonne Université, Philips France), Spain (Vall d'Hebron/VHIR,
Institut Català de la Salut, Servicio Andaluz de Salud, Servicio Madrileño de Salud), Austria
(Medical University Innsbruck, Medical University Vienna, Paracelsus Medical University Salzburg),
Belgium (Ghent University Hospital, WP4 lead), Italy (Humanitas University), Sweden (Region
Stockholm/Karolinska), Greece (Hellenic Society of Intensive Care Medicine, WP5 lead), Latvia
(Children's Clinical University Hospital Riga), Romania (Timișoara county hospital), plus the
European Federation of Critical Care Nursing Associations and Flower. WP2 (common data models) is
led by Servicio Andaluz de Salud (Carlos L. Parra-Calderón) [9]. Trinity College Dublin/St James's
Hospital appears as a data provider in D2.1 though not on the partner page [5][8]. ESICM endorses
the project [8][25].

## 6. Links to other initiatives

- **OHDSI / OHDSI Europe:** OMOP CDM v5.4 and OHDSI vocabularies; plans to work with the OHDSI CDM
  working group; Data Dictionary presented at the OHDSI Europe Symposium 2026 [9][18][19].
- **EHDEN:** ETL and audit approach explicitly follows IMI EHDEN [9]. Erasmus MC's Health Data
  Science group (which coordinated EHDEN and leads the European OHDSI community) supplies OMOP
  trainer Maxim Moinat [26][22]. A formal EHDEN link is not stated.
- **DARWIN EU:** WP4 cites the DARWIN EU safe processing environment as a reference [23]; DARWIN EU
  is also mentioned in the OMOP training article [22]. No formal collaboration found.
- **EHDS:** project states it contributes to / works within the European Health Data Space [4][6][17].
- **Other EU / infrastructure links:** Flower Labs (federated learning) [20]; BBMRI-ERIC broker
  (metadata catalogue), Gaia-X trust framework, possible European Digital Infrastructure Consortium
  (EDIC) [23][24]; EUCAIM imaging standard (future) [13]; EIT Health and Data Space Support Centre
  (outreach) [25].
- **Dutch ICU data initiatives:** an Amsterdam UMC presentation lists INDICATE next to ICUdata4EU
  and ICUdata.nl as separate federated ICU networks, and describes an OMOP release of AmsterdamUMCdb
  [27]. **Health-RI:** no link found.

## 7. Suggested map entry

- **Name:** INDICATE
- **Description (proposed):** EU Digital Europe project (Dec 2024 – May 2028), coordinated by
  Erasmus MC, building a federated European infrastructure for intensive care data. Each hospital
  converts its ICU data to OMOP CDM v5.4 locally; only aggregated results or model updates leave the
  hospital. Six clinical use cases test it, two of them led from the Netherlands.
- **Members (Dutch organisations):** Erasmus MC (coordinator, data provider), Amsterdam UMC (data
  provider, use case lead), UMC Utrecht (data provider), KPMG Advisory, Cradeq, Philogirl, Stichting
  Family and Patient Centered Intensive Care (role **to confirm**). Philips **to confirm** (partner
  entity is listed as Philips France).
- **Support areas:**
  - *Mapping & ETL* — every data provider runs a local ETL to OMOP v5.4; the project produces a data
    provider handbook, a minimal dataset and an OMOP concept-set data dictionary [5][9][19].
  - *Studies & study-a-thons* — six clinical use cases, a hackathon (Feb 2026) and a datathon (2027)
    [12][11].
  - *Awareness & education* — WP5 education tracks and OMOP training for data providers, delivered
    by Erasmus MC [25][22].
  - *Primary–secondary data use* — reuses routine ICU EHR data (secondary use) and plans FHIR-based
    deployment of AI decision support back into hospitals [5][9]. (Weaker fit; **to confirm** with
    the map owners whether this counts.)
- **Status:** Running (until 31 May 2028).
- **Open questions:** How many Dutch sites have finished their OMOP conversion? Which OHDSI tools run
  at the nodes? Role of Stichting FCIC and whether a Dutch Philips entity is involved?

## 8. Open questions / gaps

1. Official EU contribution and total budget (only Dutch press figure of EUR 10 million found) [3].
2. EU Funding & Tenders project page not read (portal page did not render); no CORDIS record.
3. OMOP conversion progress per site, including the three Dutch UMCs; D2.1 data volumes were
   initial estimates pending ethics approval [5].
4. Specific OHDSI tools (ATLAS, HADES, Achilles, DQD) in use: not named in any source read.
5. Roles of Stichting FCIC and Philips; cities of KPMG Advisory, Cradeq and Philogirl.
6. Supplementary table S2 of the Intensive Care Medicine paper (current data providers) not read;
   the Springer page needed a login [18].
7. Whether Amsterdam UMC's OMOP version of AmsterdamUMCdb feeds INDICATE: not stated [27].
8. Any link with Health-RI or the Dutch national EHDS route: none found.

## 9. Sources

All accessed 2026-12-03.

1. INDICATE home page — https://indicate-europe.eu/ (grant no., use cases, news list)
2. Vall d'Hebron, "Vall d'Hebron is participating in the INDICATE project…" — https://vhir.vallhebron.com/en/society/news/vall-dhebron-participating-indicate-project-improve-access-and-exchange-data-between-intensive-care-units-throughout-europe — published 3 Dec 2024
3. Skipr, "Europa steekt 10 miljoen in uitwisseling IC-data" — https://www.skipr.nl/nieuws/europa-steekt-10-miljoen-in-uitwisseling-ic-data/ — published 12 Dec 2024
4. FFG project database (Austria), INDICATE — https://projekte.ffg.at/projekt/5132165
5. INDICATE Deliverable D2.1, Minimal dataset description for all clinical use cases (Université de Rennes, final 29 Jul 2025) — https://indicate-europe.eu/wp-content/uploads/2026/01/INDICATE_D2.1_Minimal_Dataset_Description_UNIVREN_v1.0_29072025.pdf
6. Parra Rodriguez-Armijo M. et al., "Design of a Privacy-Preserving ETL Dataflow for Federated ICU Data Reuse in INDICATE", Stud Health Technol Inform 336 (DOI 10.3233/SHTI260424) — https://pure.eur.nl/en/publications/design-of-a-privacy-preserving-etl-dataflow-for-federated-icu-dat/ — published 21 May 2026
7. INDICATE, About — https://indicate-europe.eu/about/
8. INDICATE, Our Partners — https://indicate-europe.eu/our-partners/
9. INDICATE, Work packages overview and WP2 page — https://indicate-europe.eu/about/work-packages/ and https://indicate-europe.eu/about/work-package-2/
10. INDICATE, "INDICATE presents project progress during EU Review" — https://indicate-europe.eu/news/indicate-presents-project-progress-during-eu-review/ — published 23 Nov 2026
11. INDICATE, News list — https://indicate-europe.eu/news/
12. INDICATE, WP6 and use case pages — https://indicate-europe.eu/about/work-package-6/ ; https://indicate-europe.eu/use-cases/early-detection-of-organ-failure/ ; https://indicate-europe.eu/use-cases/grand-rounds-workspace/
13. INDICATE, Use case European ICU Data Space (MIMIC-EU) — https://indicate-europe.eu/use-cases/european-icu-data-space-mimic-eu/
14. INDICATE, Use case Virtual digital twin of mechanical ventilation — https://indicate-europe.eu/use-cases/virtual-digital-twin-of-mechanical-ventilation/
15. INDICATE, Use case Prediction of neonatal and paediatric sepsis — https://indicate-europe.eu/use-cases/prediction-of-neonatal-and-pediatric-sepsis/
16. INDICATE, Use case Quality benchmarking dashboards — https://indicate-europe.eu/use-cases/quality-benchmarking-dashboards/
17. (same as 6, EHDS statement in abstract)
18. INDICATE, "New Publication: The European ICU Data Space" (Giemsa, van Genderen, Jung et al., Intensive Care Medicine, DOI 10.1007/s00134-026-08642-9) — https://indicate-europe.eu/news/new-publication-the-european-icu-data-space/ — published 2 Dec 2026
19. INDICATE, "Towards a standard concept recommendation for Federated Intensive Care research: The INDICATE Data Dictionary" — https://indicate-europe.eu/news/towards-a-standard-concept-recommendation-for-federated-intensive-care-research-the-indicate-data-dictionary/ — published 19 May 2026
20. INDICATE, "INDICATE and Flower Labs join forces…" — https://indicate-europe.eu/news/indicate-and-flower-labs-join-forces-to-advance-federated-learning-in-intensive-care-research/ — published 3 Nov 2026
21. CORDIS lookup for 101167778 — https://cordis.europa.eu/project/id/101167778 — returned HTTP 404
22. INDICATE, "The OMOP Common Data Model explained…" — https://indicate-europe.eu/news/the-omop-common-data-model-explained-speaking-the-language-of-health-data/ — published 22 Apr 2026
23. INDICATE, WP4 Technical infrastructure — https://indicate-europe.eu/about/work-package-4/
24. INDICATE, WP3 Governance, business models, legal and ethical framework — https://indicate-europe.eu/about/work-package3/
25. INDICATE, WP5 Dissemination, exploitation and communication — https://indicate-europe.eu/about/work-package-5/
26. Erasmus MC, Health Data Science research group — https://www.erasmusmc.nl/en/research/group/health-data-science
27. Elbers P. (Amsterdam UMC), "How to reuse data: use case Amsterdam UMC", DANS Open Day 2026 slides — https://dans.knaw.nl/wp-content/uploads/2026/06/How-to-reuse-data_Use-case-Amsterdam-UMC_DANS-Open-Day-2026.pdf
