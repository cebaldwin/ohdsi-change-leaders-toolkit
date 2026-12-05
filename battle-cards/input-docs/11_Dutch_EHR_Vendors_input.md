# OHDSI for Dutch EHR Vendors: input document for OHDSI Battle Card 11

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. Figures
were checked on 3 Dec 2026 against the sources linked below. Check them again before you use them
outside the team.

## 1. Introduction

- **Audience:** EHR and health-IT vendors serving Dutch care:
  - ChipSoft (HiX, hospitals);
  - Epic (UMCs and large hospitals);
  - PharmaPartners (GP systems);
  - Philips and Siemens Healthineers.
- **Roles to approach:**
  - product manager for data and analytics (roadmap);
  - CTO or head of interoperability (standards, EHDS);
  - account or customer-success lead for hospitals (customer demand).
- **Settings (agreed 3 Dec 2026):**
  - lead angle: customer demand and the EHDS;
  - neutral tone: no vendor is endorsed, and no claim is made about a vendor's current OMOP
    support;
  - first step: build a reusable OMOP export with one pilot hospital and OHDSI NL, then offer it
    to all customers.
- **Language:** English, with US spelling.
- **How it differs from other cards:**
  - Cards 01, 03 and 08 ask a data holder to map its own data.
  - This card asks the vendor to build the mapping once, in the product, for all its customers.

## 2. What a vendor needs to know about OHDSI and OMOP

- **OMOP is an open common data model.** Hospitals map routine care data into it. A study written
  once then runs the same way at every site.
- **OHDSI is the open community behind it.** It maintains the free, open-source tools (Apache 2.0)
  and the standard vocabularies.
- **Studies are federated.** Code goes to the hospital and only aggregate results leave. A vendor
  export does not mean the vendor sees patient data.
- **OMOP is not the EHDS exchange format.** The EHDS exchange format (EEHRxF) covers care exchange
  (patient summaries, prescriptions, and later results, images and discharge letters). OMOP
  covers research and secondary use. A product can offer both.

## 3. Why now

- **Secondary use becomes a legal duty for hospitals.**
  - Under the EHDS, data holders must answer access-body requests from 26 March 2029 (some data
    categories from 26 March 2031).
  - They must supply the data within three months, longer only in exceptional cases (Bird & Bird).
- **The Dutch access body has a deadline.** The minister's letter of 18 May 2026 says the new
  agency (combining the EHDS access body and the primary-use tasks) must be ready on
  26 March 2029.
- **EHR systems are regulated as products.**
  - EHR systems must contain two harmonized components (interoperability and logging) from early
    2029 and early 2031 (European Commission).
  - Under Annex II they must not include features that restrict authorized access, sharing, use or
    export of data.
  - In the Netherlands, third-party certification under the Wegiz will be replaced by
    self-assessment, in line with the EHDS (letter of 18 May 2026).
- **Health-RI has not chosen a model.** Its International Advisory Board (June 2025) advised
  building the oncology data model on an existing model, "preferably OMOP". Health-RI has not
  adopted OMOP, so the card says "advised".
- **The Dutch hospital EHR market is concentrated.** M&I/Partners (2024) counts three vendors:
  ChipSoft, Epic and Nexus. In 2021 the ACM counted 51 hospitals on ChipSoft, 11 on Epic, 7 on
  Nexus and 5 on Cerner/SAP. One vendor export therefore reaches many hospitals at once.

## 4. Why engage

| Strand | What it means for the vendor |
|---|---|
| Customer demand | Hospitals stop building the same OMOP pipeline by hand; fewer one-off extract requests |
| EHDS readiness | Customers can describe datasets and answer permits from a prepared, checked copy |
| Market position | Open, documented export answers the lock-in concern hospitals report |
| Cost and risk | Open-source tools, no license; mappings reviewed with the Dutch community |

## 5. What it takes

- **People:** a product owner for the export and one data engineer with OMOP training.
- **A pilot:** one hospital customer that already wants OMOP, with OHDSI NL members as reviewers.
- **Build:** source-to-OMOP mapping of the core tables, Dutch codes mapped to standard
  vocabularies, quality checks with DataQualityDashboard.
- **Validation:** the pilot site joins one network study.
- **Rollout:** the export offered to all customers on the same product, maintained with each
  release.

**Not required:**
- access by the vendor to patient data;
- a license for OHDSI tools;
- mapping every module at once.

## 6. Use cases

| Function | Use case | Typical question | OHDSI tools |
|---|---|---|---|
| Customer compliance | EHDS dataset descriptions and permits | What data do we hold, and can we answer this request? | Achilles, DataQualityDashboard, Strategus |
| Research | Network studies for customers | Can our hospital join this EHDEN, DARWIN EU or OHDSI study? | ATLAS, CohortDiagnostics, Strategus |
| Care quality | Pathway and outcome dashboards | How are patients treated, and what happens next? | Characterization, IncidencePrevalence, Ares |
| Product | Release-safe mapping maintenance | Does the export still pass checks after this release? | Usagi, Athena vocabularies, DataQualityDashboard |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
|---|---|---|
| Vendors of Dutch hospital EHRs | 3 (ChipSoft, Epic, Nexus); 54 hospitals with ChipSoft | M&I/Partners 2024 via Dutch IT Channel: https://www.dutchitchannel.nl/news/419338/epd-marktinventarisatie-ziekenhuizen-2024-consolidatie-epd-markt-zet-door |
| Hospitals per vendor (2021) | ChipSoft 51, Epic 11, Nexus 7, Cerner/SAP 5 | ACM, Dec 2021: https://acm.nl/sites/default/files/documents/zis-epd-systemen-marktproblemen-en-oplossingsrichtingen-een-tussenstand.pdf |
| Interoperability and lock-in | interoperability the most-mentioned selection criterion; hospitals describe a "locked-in" position; selection and implementation take 1.5 to 2 years | KPMG market survey for ACM, 2021: https://acm.nl/sites/default/files/documents/market-survey-into-information-systems-and-digital-data-exchange-in-the-hospital-sector.pdf |
| EHR system rules | two harmonized components from early 2029 / 2031; no features that restrict export | European Commission: https://health.ec.europa.eu/ehealth-digital-health-and-care/certification-ehr-systems_en |
| Data holder duties | from 26 Mar 2029; data supplied within 3 months | Bird & Bird: https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know |
| Dutch access body | ready on 26 Mar 2029; Wegiz certification replaced by self-assessment | Letter to the Eerste Kamer, 18 May 2026: https://www.eerstekamer.nl/brief_in/20260518/stand_van_zaken_implementatie/f=/vmxndtqbuiy3.pdf |
| Health-RI advisory board | "preferably OMOP" for oncology (advice, not adoption) | https://www.health-ri.nl/sites/healthri/files/2025-09/Health-RI%20International%20Advisory%20Board%20Report%20June%202025.pdf |
| OHDSI NL in 2025 | 92 members, 8 data partners, inventory of mappings by Dutch data holders | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf |
| EHDEN | 187 data partners in 29 countries; 10 in the Netherlands | https://ehden.eu/datapartners/ |
| Epic-to-OMOP reuse (UT Southwestern, a customer, not Epic) | 25 OMOP tables populated daily in Epic Caboodle; a 200M+ row condition table processed in under one hour; packaged to migrate to other Epic sites | OHDSI 2023 brief report: https://www.ohdsi.org/wp-content/uploads/2023/10/10-Willett-BriefReport.pdf |
| LEGEND-HTN | 22,000 estimates, 9 databases, 4.9M patients | Lancet 2019 (abstract checked via Europe PMC): https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 |
| Open source | all OHDSI tools open source | https://github.com/OHDSI |

**Value in numbers on this card** differs from the standard set: "25 tables", "under 1 hour" and
"22,000" are used, because they speak to a product team and were all checked. The series'
"~100×" (3.2M vs 31K in trials) was not re-checked in this session, and "90%+" is derived from a
2018 survey rather than measured, so both were left off.

**Could not verify (left off the card):**
- whether Epic itself ships OMOP content: the only reference found is an Epic UserWeb thread
  behind a login; published Epic-to-OMOP work comes from customers (UT Southwestern, Corewell
  Health) and the card names it as such;
- any OMOP support by ChipSoft (HiX), PharmaPartners, Philips or Siemens Healthineers; no
  public HiX-to-OMOP ETL was found;
- which Dutch UMCs and hospitals use Epic today (named lists seen only in search results);
- ChipSoft's 70% market share (in KPMG 2021 as "approximately 70%", but the newer figure from
  LHV/news coverage was seen only in search results);
- the number of GP practices on PharmaPartners Medicom (the "2,200 GPs, 8.5 million people"
  claim was seen only in an undated search snippet);
- the cost of a hospital OMOP conversion, or how many Dutch hospitals have built one;
- whether OHDSI NL accepts vendors as members (ask the node leads before the first meeting).

## 8. Settings for OHDSI Battle Card 11

- **Title:** Dutch EHR Vendors
- **Constraints:** Netherlands; EHR and health-IT vendors serving Dutch care; lead: customer
  demand and EHDS; neutral, no vendor endorsed; first step: a reusable OMOP export built with one
  pilot hospital and OHDSI NL.
- **WHO:** EHR and health-IT vendors serving Dutch care: ChipSoft (HiX), Epic, PharmaPartners (GP
  systems), Philips, Siemens Healthineers.
- **ROLE:** product manager data & analytics (roadmap); CTO / head of interoperability
  (standards, EHDS); account lead for hospitals (customer demand).
- **WHY:** A vendor-supported OMOP export turns a pipeline each customer builds by hand into a
  product feature that helps customers meet the EHDS.
- **The five problems in the table:**
  1. Each hospital builds its own OMOP pipeline
  2. EHDS makes secondary use a customer duty
  3. Openness is now a buying and legal criterion
  4. No national secondary-use model yet
  5. OMOP skills are scarce in product teams
- **Numbers to quote:** 3 · 2029 · 3 mo · 92 · 10 · 100%
- **Value in numbers:** 25 · under 1 hour · 22,000
- **Next steps:**
  1. Pick a pilot hospital with OHDSI NL
  2. Build the OMOP export together
  3. Validate with DQD and a network study
  4. Offer the export to all customers
