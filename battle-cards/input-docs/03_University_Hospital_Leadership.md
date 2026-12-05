# OHDSI for University Hospital Leadership

*Why an academic medical center should adopt the OMOP Common Data Model and join the OHDSI community — input document for Stakeholder Battle Card 03*

Oct 14, 2026 · Draft v0.1 · Europe-focused · works for hospitals starting from scratch and for hospitals scaling an existing research OMOP

## 1. Introduction

This document is the input for Stakeholder Battle Card 03: a one-page argument for why the leadership of a university hospital or academic medical center should adopt the OMOP Common Data Model and take part in the OHDSI community. It is written for the people who approve budget and set institutional priorities: the CEO or board, the chief medical officer, the dean or director of research, the CIO or chief data officer, and the CFO.

It differs from the Data Partner card in audience, not in subject. The Data Partner card speaks to the people who will do the mapping and run the studies. This card speaks to the people who decide whether that work is funded and sponsored. The questions change accordingly: not "how do we map?" but "what does the institution gain, what does it cost, what is the risk of not doing it, and what do we have to decide?"

The context is European. The European Health Data Space (EHDS) Regulation places direct obligations on hospitals as health data holders from March 2029; EMA already runs its regulatory evidence network, DARWIN EU, on OMOP; and the EHDEN network has shown that European university hospitals can convert and take part at scale. The document is written to work for two starting points: a hospital with no OMOP data yet that is deciding whether to invest, and a hospital where a research group already runs an OMOP database and needs leadership backing to make it an institutional asset.

## 2. What leadership needs to know about OHDSI and OMOP

**OMOP is a standard way of storing patient data for analysis.** A hospital keeps its clinical data in dozens of operational systems with local codes and structures. The OMOP Common Data Model is a single, open table structure with international vocabularies into which that data is copied, once, for secondary use. The source systems are untouched; the OMOP database is a research copy, kept inside the hospital.

**OHDSI is the open community that maintains the standard and the tools.** Observational Health Data Sciences and Informatics is a global, non-commercial collaborative of more than 4,800 researchers, clinicians and engineers in 88 countries. It maintains the data model and vocabularies, a complete open-source analytics stack, peer-reviewed methods, and runs network studies. Everything is free to use; there is no licence, membership fee or vendor.

**Analyses come to the data, not the other way round.** In a network study, a protocol and an executable analysis package are written centrally, every participating site runs the package on its own OMOP database, and only aggregate results leave the building. The hospital decides study by study whether to take part. This is the model used by the EHDEN network and by EMA's DARWIN EU, and it is the model the EHDS assumes.

**The same database serves research, quality and operations.** Once in OMOP, the data can answer a trial-feasibility question for a sponsor, a care-pathway question for a clinical department, and a regulator's safety question, with the same tools and without new extracts.

**It is already the European default.** EMA chose it for regulatory evidence; EHDEN mapped 200+ European data sources to it; Belgium selected it as the secondary-use standard for its EHDS implementation; Finland's five university hospitals built a national OMOP consortium (FinOMOP). A university hospital that adopts OMOP is joining an established infrastructure, not piloting a new one.

## 3. Why now for a European university hospital

- **EHDS makes secondary-use readiness a legal obligation, with a date.** Regulation (EU) 2025/327 entered into force in March 2025. From 26 March 2029, hospitals as health data holders must be able to make defined categories of electronic health data available on request through national Health Data Access Bodies, inside secure processing environments; further categories follow in 2031. Fees are cost-based only. A hospital that has not structured its data for secondary use by then will be responding to permits with ad-hoc extraction projects ([Bird & Bird on data-holder obligations](https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know); [HIQA data-holder guide](https://www.hiqa.ie/sites/default/files/2026-06/EHDS_What-I-need-to-know-as-a-health-data-holder.pdf)).
- **OMOP is the operational standard EHDS implementers are converging on.** OHDSI Europe is working with Health Data Access Bodies to align national implementations on OMOP and the OHDSI tools; Belgium has formally chosen OMOP as its secondary-use standard, citing the global community and the FHIR-to-OMOP pathway; EMA's Data Analytics taskforce names the OMOP CDM as the model that informs how EHDS is built ([OHDSI Europe, EHDS & OMOP, March 2026](https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf); [EMA presentation on EHDS](https://www.ema.europa.eu/en/documents/presentation/presentation-european-health-data-space-d-morales_en.pdf)).
- **The regulator already works this way.** DARWIN EU has \~40 data partners, \~250 million patients and \~110 studies delivered since 2022, with a median 5.8 months from protocol to results. Hospitals in the network answer regulatory questions directly; hospitals outside it do not ([EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu)).
- **Peers have done it, at hospital scale.** EHDEN's 187 data partners include university hospitals in Antwerp, Zagreb, Parma, Leeds, London (UCLH), Barcelona (Vall d'Hebron, Sant Joan de Déu), Vienna and Istanbul. Finland's FinOMOP consortium — five university hospitals plus THL — runs full-population OMOP databases in Helsinki, Tampere and Turku covering 3.2 million people, 60% of the country ([EHDEN data partners](https://www.ehden.eu/?p=4179); [FinOMOP](https://www.ehden.eu/?p=8188); [MedUni Vienna](https://www.meduniwien.ac.at/web/en/about-us/news/2023/news-in-january-2023/university-hospital-for-anaesthesia-general-intensive-care-medicine-and-pain-therapy-certified-as-ehden-data-partner/)).
- **Sponsors and funders are selecting for it.** Pharma, IHI consortia, DARWIN EU and EU research calls increasingly require OMOP-mapped data as a condition of participation. Hospitals without it are not shortlisted.
- **AI readiness runs through the same door.** Large language models and prediction models trained on hospital data need the same cleaned, coded, longitudinal structure. OMOP is the on-ramp.

## 4. Why invest: the case for leadership

### Research income and visibility

**One conversion unlocks every future study.** Today each study, sponsor request or consortium bid starts with a bespoke extract, local coding knowledge and analyst time. On OMOP, a feasibility count takes hours and a network study package runs in days. The institution can say yes to more studies with the same staff.

**Eligibility for the networks that bring funding.** DARWIN EU, IHI and Horizon consortia, EHDEN-style calls and industry-sponsored studies select OMOP-mapped partners. Participation brings study income, co-authorship on multi-country publications, and a seat in the regulatory and HTA evidence system. EHDEN's recent calls funded conversion and brought hospitals into dozens of studies.

**Scale that no single hospital has.** A hospital's own data answers local questions; the OHDSI network of 544 sources and close to a billion patient records answers rare-disease, rare-outcome and comparative questions that a single institution cannot. LEGEND-HTN compared hypertension drugs across 4.9 million patients, roughly 100 times the trial evidence behind the guidelines.

**Visibility and reputation.** OMOP-mapped sources are listed in the EHDEN Portal and the HMA-EMA catalogue, where sponsors, regulators and academic partners look first. Early-adopter hospitals (Vienna, the Finnish university hospitals, Antwerp, UCLH) are now referenced as the model.

### Care quality and operations

**The same data answers the hospital's own questions.** Treatment pathways, adherence to protocols, readmission and complication rates, variation between departments, and the effect of a pathway change can be characterised with standard tools and repeated every quarter. The EHDEN call document makes the same point to data custodians: hospitals "get more out of their own data for their own needs."

**Coding and data quality improve as a by-product.** Mapping to OMOP and running the \~4,000 automated data-quality checks surfaces gaps and inconsistencies in source coding that otherwise go unseen. Several hospitals report clinical-coding improvements as the first tangible return.

**Faster answers for clinical leaders.** Characterisation and feasibility that used to be a data-warehouse ticket become a question a clinical fellow can answer in ATLAS. In FinOMOP's words, patient data proved "valid, deep and comprehensive" once standardised.

**Prediction and AI on a stable foundation.** Risk models for deterioration, readmission or length of stay are built and externally validated on OMOP across sites, instead of being locked to one hospital's schema.

### Regulatory and EHDS readiness

**Compliance becomes a capability rather than a cost.** EHDS obliges hospitals to make data available for secondary use from 2029, inside secure processing environments, for cost-based fees. A hospital with an OMOP database and OHDSI tooling already operates the way EHDS requires: data stays in place, analyses are run under permit, results are aggregate. Converting now turns a compliance project into the infrastructure for everything above.

**Alignment with the regulator and the national access body.** EMA runs DARWIN EU on OMOP; OHDSI Europe is aligning Health Data Access Bodies on OMOP; member states such as Belgium have chosen it. Choosing the same standard means the hospital's data is understood without translation by the bodies that will issue permits and run cross-border studies.

**Governance and patient trust are preserved.** Patient-level data never leaves the hospital; participation in each study is a local decision; opt-outs and local approval procedures remain in force. The federated model is the one GDPR-compliant approach that scales to Europe.

### Cost and risk

**The tools are free and the ecosystem is mature.** All OHDSI software is open source; there is no platform licence. The investment is in people and in a one-time ETL, supported by 64 certified SMEs, the EHDEN Academy and a large community. The alternative — proprietary platforms or bespoke extracts per study — carries recurring licence and labour cost and no network effect.

**The risk of waiting is concrete.** EHDS requests from 2029 will arrive regardless; sponsors already shortlist on OMOP; peer hospitals are building the relationships now. Converting under deadline, without the community's accumulated tooling and experience, costs more and delivers less.

## 5. What it takes

The ask of leadership is a decision, a sponsor and a modest, mostly internal budget. The ranges below are typical of EHDEN-era hospital conversions; the exact figure depends on the number of source systems and the depth of mapping.

| Element | Starting from scratch | Scaling an existing research OMOP |
| --- | --- | --- |
| Executive sponsor | CMO or director of research named as owner; CIO/CDO as delivery lead | Same, plus formal recognition of the OMOP database as institutional infrastructure rather than a research-group project |
| People | 1–2 FTE data engineers for the ETL (often with a certified SME), 0.5 FTE clinical-coding/terminology expert, a part-time epidemiologist or data scientist | Add refresh automation, a data-quality owner and a study-execution role so the database is kept current and used across departments |
| Infrastructure | A database server inside the hospital's secure environment; the OHDSI stack deployed with Broadsea; no licence costs | Harden the existing instance: scheduled refresh, DataQualityDashboard in CI, access control aligned with the EHDS secure-processing requirements |
| Timeline | Scoping with WhiteRabbit: weeks. First-version CDM for core domains (visits, diagnoses, procedures, drugs, labs): 6–12 months. First network study: within the first year | 3–6 months to institutionalise; first DARWIN EU / EHDEN-style study participation immediately |
| Governance | A data-access committee; participation decided study by study; patient-level data never leaves the hospital | Extend the research group's governance to a hospital-wide policy; register the source in the EHDEN Portal / HMA-EMA catalogue |
| External support | EHDEN Academy training, certified SMEs, OHDSI Europe chapter and workgroups, The Book of OHDSI | Same; plus national consortia where they exist (FinOMOP model) |

What is not required: replacing any clinical system, exporting patient-level data, committing to any specific study, or paying for software.

## 6. Use cases across the hospital

| Domain | Use case | Typical question | OHDSI method / tool | Example |
| --- | --- | --- | --- | --- |
| Research office | Trial feasibility and recruitment | How many eligible patients do we have, and where? | ATLAS cohorts, CohortDiagnostics, feasibility dashboards | Sponsor feasibility requests answered in hours; EHDEN Portal dashboards |
| Research office | Network and regulatory studies | Can we take part in this DARWIN EU / IHI / OHDSI study? | Strategus study packages, HADES | DARWIN EU \~110 studies; EHDEN multi-country studies |
| Clinical departments | Care pathways and protocol adherence | How are patients with condition X actually treated here, and does it match our protocol? | Characterization, treatment-pathway analyses | OHDSI treatment-pathway studies (diabetes, hypertension, depression) |
| Quality and safety | Outcome and variation monitoring | Readmission, complication and mortality rates by department, repeated quarterly | Achilles, Characterization, IncidencePrevalence | Standard, repeatable characterisation reports |
| Quality and safety | Medication safety | Is this adverse event more frequent than its background rate? | SelfControlledCaseSeries, CohortMethod | DARWIN EU background-incidence studies |
| Clinical informatics | Coding and data quality | Where are our source data incomplete or inconsistent? | DataQualityDashboard (\~4,000 checks), Ares | DQD as entry criterion for EHDEN and DARWIN EU |
| Data science / AI | Prediction and model validation | Can we predict deterioration, readmission or length of stay, and does the model hold at other sites? | PatientLevelPrediction, DeepPatientLevelPrediction | Models validated across 9+ OHDSI databases |
| Compliance | EHDS secondary-use requests | Can we answer a Health Data Access Body permit without a bespoke extraction project? | OMOP database in a secure environment; aggregate-only outputs | EHDS secondary use applies from March 2029 |
| Partnerships | Industry and consortium collaboration | Which sponsors and consortia can we work with, on what terms? | EHDEN Portal / HMA-EMA catalogue listing; federated studies | Pharma and IHI consortia shortlist OMOP-mapped partners |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
| --- | --- | --- |
| EHDS obligations for hospitals | Secondary-use provisions apply from 26 March 2029; remaining categories 26 March 2031; cost-based fees only | [Bird & Bird](https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know); [HIQA guide](https://www.hiqa.ie/sites/default/files/2026-06/EHDS_What-I-need-to-know-as-a-health-data-holder.pdf) |
| Regulator on OMOP | DARWIN EU: \~40 data partners, \~250M patients, \~110 studies since 2022; median 5.8 months protocol to results | [EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf) |
| European hospitals already converted | EHDEN: 187 data partners, 29 countries, \~830M records, incl. university hospitals in Antwerp, Zagreb, Parma, Leeds, London, Barcelona, Vienna, Istanbul; Foundation 100+ partners today | [EHDEN data partners](https://www.ehden.eu/?p=4179); [EHDEN Foundation](https://www.ehden.eu/ehden-f-data-partners/) |
| National hospital consortium | FinOMOP: five Finnish university hospitals + THL; full-population OMOP databases in Helsinki, Tampere and Turku covering 3.2M people, 60% of Finland | [FinOMOP on ehden.eu](https://www.ehden.eu/?p=8188) |
| Member-state standard choice | Belgium selected OMOP as its EHDS secondary-use standard | [InterSystems FHIR × OMOP webinar report](https://www.intersystems.com/bnl-fr/report-webinar-fhir-x-omop) |
| OHDSI Europe and HDABs | OHDSI Europe aligning national EHDS implementations on OMOP and OHDSI tools | [OHDSI Europe EHDS slides, Mar 2026](https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf) |
| Community and network | 4,800+ collaborators, 88 countries; 544 data sources, 54 countries, 974M+ patient records | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| Scale of evidence | LEGEND-HTN: 4.9M patients, 9 databases, 22,000 estimates; \~100× the RCT evidence base | [Suchard et al., Lancet 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620) |
| Time to evidence | Up to 90%+ shorter: 257-day surveyed average vs days–60 days in network studies | [OHDSI 2018 survey](https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf) |
| Support ecosystem | 64 certified SMEs in 22 countries; EHDEN Academy; \~4,000 automated data-quality checks | [EHDEN Year 4 report](https://www.ehden.eu/wp-content/uploads/2023/05/Year-4-partner-report_final.pdf); [DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) |
| Open source | 100% of tools, vocabularies and methods, no licence | [github.com/OHDSI](https://github.com/OHDSI) |

Not quoted because no primary source was found: a typical euro cost of a hospital conversion, and the number of EHDEN hospital partners that reported clinical-coding improvements. Both would strengthen the CFO conversation and are worth asking the EHDEN Foundation or the OHDSI Europe chapter for.

## 8. Decisions for leadership and next steps

**Three decisions the leadership team can take in one meeting**

1. Name an executive sponsor (CMO or director of research) and make the OMOP database institutional infrastructure, not a research-group project.
2. Approve a scoped first phase: WhiteRabbit profiling of the core source systems, a first-version CDM for the main clinical domains, and the OHDSI stack deployed inside the hospital's secure environment — with or without a certified SME.
3. Commit to joining one network (OHDSI Europe, EHDEN Foundation or a national consortium) and one first study within twelve months.

**Where to start / next steps for the battle card**

1. Name the executive sponsor and the delivery lead
2. Scope the conversion with WhiteRabbit and a certified SME
3. Join OHDSI Europe / the EHDEN Foundation
4. Take part in a first network study

**Settings for Battle Card 03**

- Title: University Hospital Leadership (Academic Medical Center)
- WHO: the leadership team of a university hospital or academic medical center deciding whether to invest in OMOP as institutional data infrastructure
- ROLE: CEO / board (decision and funding); CMO or director of research (sponsor, evidence owner); CIO / CDO (delivery, security, EHDS compliance)
- WHY: EHDS makes secondary-use readiness mandatory from 2029 and EMA already works on OMOP; converting now turns a compliance obligation into research income, better care data and regulatory standing.
- Pain/problem rows: (1) every study and sponsor request is a bespoke extraction project; (2) excluded from the networks that bring funding and regulatory standing; (3) EHDS obligations arriving in 2029 with no secondary-use infrastructure; (4) clinical and quality teams cannot get timely answers from their own data; (5) cost and vendor risk of proprietary platforms, scarce skills.
- Numbers to quote: 2029 (EHDS), \~110 DARWIN EU studies, 5.8 months, 187 EHDEN partners, 60% of Finland on OMOP via FinOMOP, 100% open source.
- Value in numbers: up to 90%+ less time to evidence; \~100× larger cohorts; 22,000 estimates from one study package.
