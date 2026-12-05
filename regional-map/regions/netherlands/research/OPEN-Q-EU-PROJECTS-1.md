# Open questions: EU projects, part 1 (researched 4 Dec 2026)

Compiled by a Claude subagent from public online sources only; verify before publishing. Builds on
INDICATE.md, PHEMS.md, PREPARE.md, H2O.md, XPERT-CLINICS-PULSE.md and EU-PROJECTS-SWEEP.md (read
first; facts already there are not repeated). "Search snippet" means the fact came from a search
result summary, not from reading the page itself: treat it as weak evidence.

---

## [indicate] INDICATE

**Question:** How far are Amsterdam UMC, Erasmus MC and UMC Utrecht with OMOP conversion; which
OHDSI tools run at the nodes? Does AmsterdamUMCdb's OMOP version feed it? Role of Stichting FCIC?

**Status:** Needs a person (small additions only)

**Findings:**
- No public source gives per-site OMOP conversion progress. The EU review news item (23 Nov 2026)
  lists the topics reviewed ("common data models and interoperability", etc.) but gives no
  progress figures or site names.
  https://indicate-europe.eu/news/indicate-presents-project-progress-during-eu-review/ (read 4 Dec 2026)
- The INDICATE Minimal Data Dictionary paper (Stud Health Technol Inform 336, 21 May 2026; authors
  include Maxim Moinat and Michel van Genderen of Erasmus MC) defines OHDSI concept sets in nine
  domains, meant to support harmonisation "across 15 data providers in 12 countries". It does not
  name the providers or their conversion status.
  https://pure.eur.nl/en/publications/standardizing-icu-data-across-europe-development-of-the-indicate-/ (read 4 Dec 2026)
- The privacy-preserving ETL paper (same volume) names OMOP CDM and HL7 FHIR but no OHDSI tool
  (no Achilles, DQD, WhiteRabbit or Usagi) and no pilot site.
  https://pure.eur.nl/en/publications/design-of-a-privacy-preserving-etl-dataflow-for-federated-icu-dat/ (read 4 Dec 2026)
- The INDICATE Wiki, which might hold the technical details, sits behind a login (redirects to a
  Cradeq login page). https://wiki.indicate-europe.eu/ (read 4 Dec 2026)
- AmsterdamUMCdb in OMOP: the AMSTEL repository converts AmsterdamUMCdb v1.0.2 to OMOP CDM 5.4 and
  uses Achilles and the Data Quality Dashboard; it names the EHDEN Foundation as collaborator and
  funder. It does not mention INDICATE. https://amsterdamumc.github.io/AMSTEL (read 4 Dec 2026)
- Amsterdam UMC's DANS Open Day 2026 slides list INDICATE ("15+ centers, federated, EU") alongside a
  2026 OMOP release of AmsterdamUMCdb, but (per search snippet; the deck was read for INDICATE.md
  too) do not say that the OMOP release is Amsterdam UMC's INDICATE input.
  https://dans.knaw.nl/wp-content/uploads/2026/06/How-to-reuse-data_Use-case-Amsterdam-UMC_DANS-Open-Day-2026.pdf (search snippet, 4 Dec 2026)
- Related Dutch ICU OMOP work (context, not INDICATE): the NICE registry was converted to OMOP CDM
  v5.3 (vocabulary v20220510), checked with Achilles and DQD, and used in a federated benchmarking
  study with a second registry (Rashan, Püttmann et al., JAMIA Open, 22 Jul 2025; Amsterdam UMC /
  NICE Foundation authors). https://pmc.ncbi.nlm.nih.gov/articles/PMC12282983 (read 4 Dec 2026).
  NICE is already on the map.
- UMC Utrecht: no public source found on its INDICATE ETL status.
- Stichting FCIC: the INDICATE partners page only shows its logo and a link to fcic.nl; no role.
  https://indicate-europe.eu/our-partners/ (read 4 Dec 2026). FCIC's own site describes it as a
  partnership of ICU professionals, researchers and "ervaringsdeskundigen" (people with lived
  experience), with a patient-driven research agenda and work on family participation; it does not
  mention INDICATE or any EU project. https://www.fcic.nl/ (read 4 Dec 2026). So FCIC is most
  likely the patient/family voice in INDICATE, but that is **inferred, not stated**.

**Ask:** Erasmus MC (INDICATE coordinator, Michel van Genderen; OMOP training led by Maxim Moinat)
for site progress and tools; Amsterdam UMC (Paul Elbers, digital twin use-case lead) on whether the
AmsterdamUMCdb OMOP release is its INDICATE node; UMC Utrecht intensive care; Stichting FCIC for its
role.

**Map impact:** Update facts on fcic (optional, marked as inference): "Dutch foundation of ICU
professionals, researchers and former patients and relatives, working on patient- and
family-centred intensive care; its INDICATE role is not stated publicly but is likely the
patient and family perspective (fcic.nl, indicate-europe.eu/our-partners, read 4 Dec 2026)."
Otherwise none.

---

## [phems] PHEMS

**Question:** Will Erasmus MC join the Paediatric Health Data Space (PHDS); does PHEMS reuse Erasmus
MC OMOP work; CDM version and tools?

**Status:** Needs a person

**Findings:**
- PHDS membership: the PHEMS FAQ says the project network is open only to consortium members for
  now, that legal agreements and a Playbook are being prepared so others can join, and that "the
  PHDS aims to launch in late 2026 or early 2027". It does not say whether partner hospitals become
  members automatically, and does not name Erasmus MC. https://phems.eu/faq/ (read 4 Dec 2026)
- A call for expression of interest (16 Feb 2026) asks additional ECHO member hospitals to prepare
  to join the PHDS; the PHDS launch video post (5 Oct 2026) names no members.
  https://phems.eu/news/ ; https://phems.eu/2026/10/05/phds-launch-video-bringing-the-paediatric-health-data-space-phds-to-life/ (read 4 Dec 2026)
- Erasmus MC is still active in PHEMS: an ISTH 2026 presentation (news 1 Sep 2026) used data from
  children with haemophilia A treated at Erasmus MC Sophia Children's Hospital. The item does not
  mention OMOP. https://phems.eu/2026/09/01/phems-presented-at-isth-2026-accurately-inferring-missing-factor-viii-concentrate-dosing-information-from-health-record-data-in-patients-with-haemophilia-a/ (read 4 Dec 2026)
- CORDIS reporting mentions OMOP guidelines and data controllers mapping to the OMOP CDM, and a
  feasibility analysis of an "ECHO Association" as long-term governance body; no CDM version, no
  OHDSI tools, no mention of Erasmus MC. https://cordis.europa.eu/project/id/101094195/reporting (read 4 Dec 2026)
- PHEMS Bulletin 2 (Zenodo, 13 Oct 2025) on the PHDS: no CDM version, tools or member list in the
  record description. https://zenodo.org/records/17340737 (read 4 Dec 2026)
- Whether Erasmus MC's PHEMS node reuses its existing OMOP work: not found online.

**Ask:** Erasmus MC (IC Neonatologie, Jan Willem Kuiper as PHEMS PI per PHEMS.md); The Hyve (OMOP
support to the PHEMS data controllers) for CDM version and tools.

**Map impact:** None (current text "Ending Dec 2026; continues as PHDS" still fits; optionally add
"PHDS aims to launch late 2026 or early 2027 (phems.eu/faq, read 4 Dec 2026)").

---

## [prepare] PREPARE

**Question:** Does PREPARE reuse the Pulse (Erasmus MC / Xpert Clinics) EHDEN OMOP mapping? What do
Radboudumc, HAN and NAALA do? Does the network continue after 2027?

**Status:** Partly answered

**Findings:**
- Radboudumc brings a dataset: the PREPARE overview paper (J Rehabil Med 2026) lists seven databases;
  two are Dutch: (1) Erasmus MC, hand and wrist disorders ("Pulse"), 150,000 patients, since 2011;
  (3) Radboud University Medical Center, Nijmegen, intermittent claudication, 35,000 patients, since
  2015, from the "Chronic CareNet" quality system. The paper does not say whether any database is
  already in OMOP and does not mention EHDEN.
  https://medicaljournalssweden.se/jrm/article/download/45495/53353?inline=1 (read 4 Dec 2026)
- HAN: the only Radboud/HAN author on that paper is Esther Janssen, affiliated with Radboudumc (IQ
  Health), HAN School of Allied Health and VieCuri (Venlo). Same source. HAN's own role in PREPARE is
  not stated; the link runs through this researcher (inference).
- The OHDSI Rehabilitation Workgroup is led by Esther Janssen and Ruud Selles (Erasmus MC). Its
  18 Aug 2026 community-call slides say PREPARE and UMBRELLA both build federated platforms "exploiting
  the OMOP CDM and OHDSI tools"; 2026 goals are to keep mapping rehabilitation PROMs and complex
  treatments to OMOP and to share first cohort definitions and distributed analyses. The slides name
  as a challenge that the community is small and "largely related to the 2 EU projects – How to
  maintain momentum?" and that it needs to move "from data preparation to study execution". They do
  not say whether the Pulse EHDEN mapping was reused.
  https://www.ohdsi.org/wp-content/uploads/2026/08/OHDSI-Workgroup-Rehabilitation-presentation-OHDSI-Community-Call-18082026.pdf (read 4 Dec 2026)
- After 2027: CORDIS reporting mentions a roadmap to certify AI tools "beyond PREPARE lifetime" and
  sharing knowledge on the platform, but names no host or funding for the federated network.
  https://cordis.europa.eu/project/id/101080288/reporting (read 4 Dec 2026)
- NAALA: not found online. A company "NAALA Solutions" (Rotterdam, est. 1 Nov 2021) appears in a
  business register summary (search snippet only; legal form shown differs from "BV"; link to
  PREPARE not confirmed). https://www.liza.nl/en/84365994/naala-solutions (search snippet, 4 Dec 2026).
  No NAALA author on the PREPARE overview paper (JRM source above).
- Pulse mapping reuse: not stated in any source read.

**Ask:** Erasmus MC Rehabilitation Medicine (Ruud Selles) on reuse of the Pulse EHDEN mapping and
post-2027 plans; Radboudumc / HAN (Esther Janssen) on whether the claudication data are in OMOP;
NAALA BV directly (via the PREPARE coordinator, Aristotle University of Thessaloniki, if no contact).

**Map impact:** Update facts on radboud (replace "its role is to confirm"): "Brings a PREPARE dataset:
intermittent claudication data from the Chronic CareNet quality system, 35,000 patients since 2015
(J Rehabil Med 2026, PREPARE overview, read 4 Dec 2026); Esther Janssen (Radboudumc and HAN)
co-leads the OHDSI Rehabilitation Workgroup (OHDSI community call slides, 18 Aug 2026)."
Update facts on han: "Linked to PREPARE through Esther Janssen (HAN School of Allied Health and
Radboudumc), co-lead of the OHDSI Rehabilitation Workgroup (J Rehabil Med 2026; OHDSI slides 18 Aug
2026, read 4 Dec 2026)." Update open question on prepare: drop "What do Radboudumc and HAN do".

---

## [pulse] Pulse outcomes in OMOP

**Question:** Which years are in OMOP; is the mapping maintained?

**Status:** Needs a person

**Findings:**
- No public source gives the years mapped or a maintenance plan. The Erasmus MC "data-driven
  precision rehabilitation" page describes the 12-year collaboration with Xpert Clinic and
  Handtherapie NL and GemsTracker, but does not mention OMOP, OHDSI or PREPARE.
  https://www.erasmusmc.nl/en/research/projects/data-driven-precision-rehabilitation (read 4 Dec 2026)
- The PREPARE overview paper lists the Pulse database (150,000 patients, since 2011) but does not say
  it is in OMOP. https://medicaljournalssweden.se/jrm/article/download/45495/53353?inline=1 (read 4 Dec 2026)
- The OHDSI Rehabilitation Workgroup's 2026 goals include continued mapping of rehabilitation PROMs
  to OMOP, which suggests ongoing mapping work in this group, but not specifically of Pulse
  (inference). OHDSI slides 18 Aug 2026 (URL above, read 4 Dec 2026)
- A LinkedIn profile snippet mentions two patient-level prediction models for hand and wrist
  treatment built by Erasmus MC and CERTH under PREPARE (search snippet; not read; data source and
  OMOP use not confirmed). https://nl.linkedin.com/in/krijn-polder (search snippet, 4 Dec 2026)

**Ask:** Equipe Zorgbedrijven / Equipe Research and Erasmus MC Rehabilitation Medicine and Plastic
Surgery (Ruud Selles; Lisa Hoogendam presented the mapping).

**Map impact:** None.

---

## [h2o] H2O (Health Outcomes Observatory)

**Question:** Is H2O Nederland still collecting PROs, which hospitals, is data in OMOP? Is the PROMOP
mapping public?

**Status:** Partly answered (mostly Needs a person)

**Findings:**
- The H2O-NL page still dates from the 2022 launch (founding deed 22 July 2022; initiators Erasmus MC
  and Takeda Nederland; cancer, diabetes and IBD). It names no hospitals besides Erasmus MC, does not
  mention OMOP, and gives no current activity. Contact: netherlands@health-outcomes-observatory.eu.
  https://health-outcomes-observatory.eu/h2o-nederland/ (read 4 Dec 2026)
- A multicentre mixed-methods feasibility study of PROM collection through the H2O digital
  infrastructure, run in Spain, Austria, the Netherlands and Germany, was published in JMIR Formative
  Research 2026 (10:e94733; accepted 24 Sep 2026), with an Erasmus MC author (Surgery; Quality and
  Patient Care). Its conclusion: more reliable technology, stronger interoperability and larger
  samples are needed before broader implementation. Dutch sites and OMOP use not seen (search
  snippet; full text did not load). https://formative.jmir.org/2026/1/e94733 (search snippet, 4 Dec 2026)
- An ISPOR Europe 2026 poster used H2O data from 2023 to 2026 in four countries including the
  Netherlands (search snippet; page returned 404).
  https://www.ispor.org/heor-resources/presentations-database/presentation-cti/ispor-europe-2026/poster-session-2-5/an-exploration-into-predictors-of-sustained-engagement-in-the-collection-of-digital-health-outcomes (search snippet, 4 Dec 2026)
- PROMOP mapping: no public repository (GitHub, Zenodo) found by search; only the OHDSI 2025 report
  PDF already cited in H2O.md is public. Not found online.

**Ask:** H2O-NL (generic mailbox above; board members from Erasmus MC per H2O.md); Erasmus MC Medical
Informatics (Aniek Markus) / The Hyve on publishing the PROMOP mapping.

**Map impact:** None (the "Is H2O-NL still collecting / in OMOP" open question stays). Optional fact
on h2onl: "PROM collection through the H2O infrastructure was tested in Dutch sites in a 2026
multicentre feasibility study (JMIR Form Res 2026;10:e94733)" (weak: snippet only).

---

## [capable] CAPABLE

**Question:** Did the Dutch partners put their own data in OMOP; anything still in use?

**Status:** Answered

**Findings:**
- All CAPABLE data, from the system or extracted from hospital EHRs, were stored in one
  **centralised** OMOP-based Data Platform; the DMP says pilot data would be "stored in a centralized
  data repository based on the OMOP CDM". NKI was a pilot site (melanoma) and a data controller. NKI's
  retrospective data (500 melanoma patients) was delivered as an anonymised Stata file, not as a
  local OMOP database. CAPABLE D1.2 Data Management Plan v2,
  https://zenodo.org/records/7680763/files/CAPABLE_D1.2_Data_Management_Plan_(v2).pdf (read 4 Dec 2026)
- The pilot enrolled 31 patients in the Netherlands (NKI) and 56 in Italy; the project closed 31 Jan
  2024. https://cordis.europa.eu/project/id/875052/reporting (read 4 Dec 2026)
- Exploitation plan (D8.7 v3): the Italian SME Biomeris planned to make the CAPABLE data platform
  public to the OMOP community before the June 2024 OHDSI symposium. AMC (Amsterdam UMC) led the
  information architecture and FAIRification, worked on computer-interpretable guidelines with NKI,
  led Dutch MDR compliance, and says it is building "a more sustainable mapping across information
  standards (such as OMOP and FHIR)". NKI said it would seek new grants and was testing another
  platform (KAIKU) for telemonitoring; no continued CAPABLE or OMOP use at NKI is stated. NKI made the
  system interoperable with its EHR for enrolment.
  https://zenodo.org/records/10937835/files/CAPABLE_D8.7_Exploitation_Plan_and_Business_Models_V3.pdf (read 4 Dec 2026)
- So: no Dutch partner built its own OMOP database for CAPABLE; NKI's pilot data went into the
  central OMOP platform. Nothing found still in use in the Netherlands.

**Ask:** None needed (optionally NKI on whether any CAPABLE OMOP data were kept).

**Map impact:** Update facts on capable: "Pilot data from NKI (31 melanoma patients) and Italian
sites were stored in one central OMOP-based data platform; no Dutch partner built its own OMOP
database, and NKI moved on to another telemonitoring platform. AMC led the information architecture
and FAIRification (CAPABLE D1.2 and D8.7 on Zenodo, read 4 Dec 2026)." Status stays "Ended January
2024"; the open question can be closed.

---

## [iderha] IDERHA

**Question:** Other Dutch organisations involved?

**Status:** Answered

**Findings:**
- CORDIS lists four Dutch participants: Stichting Lygature (Utrecht, EUR 2,080,758.75), Philips
  Electronics Nederland BV (Eindhoven, EUR 1,081,433.56), Philips Medical Systems Nederland BV (Best,
  EUR 280,466.44, participation ended) and Janssen Vaccines & Prevention BV (Leiden, EUR 0, EFPIA
  side). Coordinator: Fraunhofer. CORDIS does not mention OMOP.
  https://cordis.europa.eu/project/id/101112135 (read 4 Dec 2026)
- The project site's partner list also shows Lygature and Philips Medical Systems Nederland.
  https://www.iderha.org/about/partners (read 4 Dec 2026)
- Lygature's role (likely project management, given its usual role in IHI projects) is not stated
  in sources read (inference only).
- OMOP in IDERHA: a JMIR Formative Research 2026 paper (DOI 10.2196/88619, first author Malak
  Shoshtarian) tested harmonisation tools on synthetic OMOP CDM data in the IDERHA federated
  environment and found OMOP integration improved FAIR adherence (search snippet; full text did not
  load). https://formative.jmir.org/2026/1/e88619 (search snippet, 4 Dec 2026). No Dutch OMOP data
  source found.
- Project runs April 2023 to March 2028 (search snippet of IHI/Fraunhofer pages).
  https://www.ihi.europa.eu/projects-results/project-factsheets/iderha (search snippet, 4 Dec 2026)

**Ask:** Lygature, if its role matters for the map.

**Map impact:** Update facts on iderha: members add Lygature (new org, Utrecht, svc) and Janssen
(already on the map); status "Running; ends Mar 2028"; text: "Dutch participants: Stichting Lygature
(Utrecht), Philips Electronics Nederland and Philips Medical Systems Nederland (the latter's
participation ended), and Janssen Vaccines & Prevention (Leiden) (CORDIS 101112135, read 4 Dec 2026).
A 2026 paper tested OMOP-based harmonisation on synthetic OMOP data in IDERHA's federated environment
(JMIR Form Res, DOI 10.2196/88619)." OMOP role of Dutch partners stays weak; the study area is not
supported by any Dutch OMOP data.

---

## [synthia] SYNTHIA

**Question:** What do LUMC and Erasmus MC do; are their data nodes in OMOP?

**Status:** Needs a person

**Findings:**
- The IHI factsheet lists Academisch Ziekenhuis Leiden (LUMC, EUR 509,375) and Erasmus MC (EUR
  507,500) but assigns no roles or use cases to any partner; it does not mention OMOP.
  https://www.ihi.europa.eu/projects-results/project-factsheets/synthia (read 4 Dec 2026)
- The SYNTHIA partners page lists LUMC and Erasmus MC without descriptions.
  https://www.ihi-synthia.eu/synthia/partners (read 4 Dec 2026)
- The CORDIS period 1 report says OMOP-based standardisation protocols were applied "across the
  first federated nodes (WP 4)" and the infrastructure was connected to three data provider nodes,
  but names neither the nodes nor any Dutch partner.
  https://cordis.europa.eu/project/id/101172872/reporting (read 4 Dec 2026)
- No LUMC or Erasmus MC news on SYNTHIA found.

**Ask:** LUMC and Erasmus MC (Health Data Science group is the likely Erasmus MC unit, but this is
**not confirmed**); or the coordinator, La Fe research foundation (Valencia).

**Map impact:** None.

---

## New map candidates

1. **OHDSI Rehabilitation Workgroup** (moderate candidate; it is an OHDSI workgroup, not a project):
   Dutch members erasmus (Ruud Selles, co-lead), radboud and han (Esther Janssen, co-lead); areas
   aware, etl (PROM and treatment mapping conventions), study (first cohort definitions and
   distributed analyses planned); status "Active (2026)"; source: OHDSI community call slides,
   18 Aug 2026, https://www.ohdsi.org/wp-content/uploads/2026/08/OHDSI-Workgroup-Rehabilitation-presentation-OHDSI-Community-Call-18082026.pdf
   (read 4 Dec 2026). Note the slides themselves say the group is small and tied to PREPARE and
   UMBRELLA.
2. New organisation (not an initiative): **Lygature** (Stichting Lygature, Utrecht) as IDERHA member;
   OMOP role not shown, so low priority.

No other clear, current Dutch OMOP initiative found.
