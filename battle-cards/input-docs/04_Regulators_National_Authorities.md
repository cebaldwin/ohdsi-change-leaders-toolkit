# OHDSI for Medicines Regulators and National Authorities

*Why regulators (EMA, FDA, MHRA and peers) should generate and accept evidence on the OMOP Common Data Model — input document for Stakeholder Battle Card 04*

Oct 14, 2026 · Draft v0.1 · Global, EU/US/UK balanced · covers both adopting OMOP for an authority's own analyses and accepting OMOP-based evidence from others

## 1. Introduction

This document is the input for Stakeholder Battle Card 04: the case for medicines regulators and national health authorities to work on the OMOP Common Data Model and within the OHDSI community. It leads with medicines regulators — EMA, FDA, MHRA and their peers — and extends to HTA bodies and national data authorities that use health data for decision-making.

It is written for the people who set an authority's evidence strategy and run its analytical capability: executive leadership and heads of science; the real-world evidence, epidemiology and pharmacovigilance units; data-science and IT leads; and the policy and guidance functions that decide what evidence the authority will accept from sponsors.

The card has two jobs, because authorities sit on both sides of the evidence. First, **adoption**: using OMOP and the OHDSI tools for the authority's own analyses — signal assessment, background rates, drug utilisation, effectiveness, surveillance. Second, **acceptance**: recognising, and where appropriate requiring, OMOP-based evidence submitted by sponsors, academic groups and other authorities, so that submissions are reproducible and comparable. EMA's DARWIN EU is the reference example for the first; FDA's origins in OMOP and the growing body of OMOP-based submissions are the reference for the second.

The framing is global. The model originated as an FDA–industry partnership, is operated at scale by EMA, underpins the UK's largest regulatory dataset, and is used by national authorities on several continents. For any authority, the question is no longer whether the standard is credible but whether to join the infrastructure its peers already share.

## 2. What a regulator needs to know about OHDSI and OMOP

**The model was built for regulatory questions.** The Observational Medical Outcomes Partnership (2008–2013) was a public-private partnership chaired by FDA, funded through the Foundation for the NIH with PhRMA, to test whether observational data could reliably detect drug-safety signals. Its outputs — the OMOP Common Data Model, standardised vocabularies and a battery of empirically evaluated methods — are what the OHDSI community has maintained and extended since. The question OMOP was designed to answer is the regulator's question: is this association real, and how confident can we be?

**Common structure and common vocabulary.** Unlike study-specific or structure-only common data models, OMOP standardises both the table structure and the terminology (SNOMED, RxNorm, ATC, LOINC, ICD, and more). An analysis written once runs unchanged on any OMOP database, and a cohort definition means the same thing in a Dutch GP database, a US claims database and a Korean hospital. This is what makes multi-database, multi-country replication routine rather than bespoke.

**Federated by design.** Data stays with the custodian. A protocol and an executable analysis package are developed centrally; each data partner runs the package locally and returns aggregate results; results are combined, published with code, and can be re-run by anyone with an OMOP database. No patient-level data is pooled, which is why the model works across GDPR, HIPAA and national secondary-use laws.

**Methods are open and empirically evaluated.** OHDSI's analytic packages — comparative cohort studies with large-scale propensity scores, self-controlled case series, patient-level prediction, empirical calibration using negative controls, evidence synthesis — are open source, peer-reviewed and benchmarked in published method-evaluation studies. Every study package is versioned and public. An assessor can inspect, re-run and challenge any step.

**It is a community, not a vendor.** OHDSI has more than 4,800 collaborators in 88 countries and a data network of 544 sources, 54 countries and close to a billion patient records. Regulators, academics, data custodians and industry work in the same open workgroups. There is no licence and no commercial owner of the standard.

## 3. Regulators and authorities already on OMOP

**EMA — DARWIN EU.** The Data Analysis and Real World Interrogation Network is EMA's own federated evidence network, coordinated by Erasmus MC and built entirely on the OMOP CDM and OHDSI tooling. Operational since 2022, it has onboarded around 40 data partners covering roughly 250 million patients and delivered about 110 studies for EMA committees and national competent authorities. EMA's third annual RWD report records a median of 5.8 months from protocol approval to results and 19 studies supporting PRAC in the latest period. Studies cover drug utilisation, background incidence, population characterisation, and comparative safety and effectiveness, and feed PRAC signal assessments, CHMP evaluations, paediatric plans and post-authorisation study feasibility. DARWIN EU is also the regulatory channel into the European Health Data Space ([EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf)).

**FDA — origins and BEST.** OMOP began as an FDA-chaired partnership. FDA's Center for Biologics Evaluation and Research launched the Biologics Effectiveness and Safety (BEST) initiative in 2017 on a federated OMOP data network and in 2020 awarded OHDSI researchers a $10 million contract to develop methods, convene and train FDA staff. BEST ran near-real-time COVID-19 vaccine safety surveillance on OMOP data. FDA's RWE framework under the 21st Century Cures Act and subsequent guidance set the expectations that OMOP-based studies routinely meet ([OHDSI–FDA BEST award](https://www.ohdsi.org/ohdsi-news-updates/ohdsi-fda-120120/); [OHDSI/OMOP introduction incl. BEST and DARWIN EU](https://www.ohdsi.org/wp-content/uploads/2026/01/1.-OHDSI-OMOP-Introduction.pdf)).

**MHRA — CPRD.** The Clinical Practice Research Datalink, the UK regulator's primary-care research database, has been converted to OMOP and validated: the transformation was assessed as high quality with acceptable information loss, replicating a published NSAID–myocardial infarction study, and OMOP-mapped CPRD Aurum gives resource-use and cost estimates equivalent to source data. CPRD data are used in OHDSI, EHDEN and DARWIN EU studies ([CPRD to OMOP validation, Drug Safety 2014](https://link.springer.com/doi/10.1007/s40264-014-0214-3); [Oxford/CPRD Aurum validation, ISPOR 2025](https://www.ndorms.ox.ac.uk/files/research-groups/isporeurope25_fabiano_presentation.pdf/view)).

**HTA — NICE and the EU joint clinical assessment.** NICE was a partner in EHDEN, published its RWE framework in 2022, and co-authored the PharmacoEconomics paper arguing that a common data model lets HTA bodies access relevant data, run multi-database studies and transfer results across settings. The EU HTA Regulation's joint clinical assessments from 2025 raise the same multi-country comparability requirement ([NICE blog](https://www.nice.org.uk/news/blogs/international-collaboration-advancing-the-use-of-real-world-evidence-in-health-technology-assessment); [EHDEN/NICE PharmacoEconomics paper](https://www.ehden.eu/?p=4587)).

**National and public-health authorities.** Finland's THL co-founded FinOMOP with the university hospitals; Belgium chose OMOP as its EHDS secondary-use standard; OHDSI Europe is aligning Health Data Access Bodies on OMOP; the Real4Reg project is testing OMOP-harmonised RWD for regulatory and HTA decisions across European countries; and the US CDC Foundation has presented OMOP as the basis for public-health data modernisation ([OHDSI Europe EHDS slides](https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf); [Real4Reg benchmark preprint](https://www.medrxiv.org/content/10.64898/2026.07.06.26357353.full.pdf); [CDC Foundation](https://www.cdcfoundation.org/Federated%20Data%20Modernization%20through%20Standardization%20and%20Harmonization%20for%20Public%20Health%20Evidence.pdf?inline)).

## 4. Why adopt, and why accept

### Benefits of adopting OMOP for the authority's own analyses

**Speed when it matters.** A signal, a shortage or a pandemic does not wait for a bespoke study. With a standing network of OMOP databases and a library of validated analysis packages, DARWIN EU delivers studies in a median of 5.8 months end to end, routine characterisation and background-rate studies far faster, and OHDSI study-a-thons have produced regulator-relevant results in days (hydroxychloroquine safety during COVID-19, vaccine background rates).

**Scale and representativeness.** One authority's national data answers national questions. The OHDSI network — 544 sources, 54 countries, close to a billion records — answers questions about rare outcomes, rare exposures, subgroups and generalisability. LEGEND-HTN compared first-line antihypertensives across 4.9 million patients, roughly 100 times the trial evidence behind guidelines.

**Reproducibility and defensibility.** Every OHDSI study runs from an open, versioned package with explicit cohort definitions, diagnostics and calibrated estimates. A decision based on it can be reproduced by the sponsor, a court, a journal or another authority. Empirical calibration with negative controls quantifies residual bias instead of asserting its absence.

**Independence from sponsors.** An authority with its own network and tooling can check a sponsor's claim, run the analysis it would have wanted, or answer a question no sponsor will fund. Capability in-house changes the negotiating position in scientific advice and post-authorisation commitments.

**Cost and sustainability.** The tools are open source and maintained by a large community; there is no platform licence and no single vendor. The investment is in people, a coordination function and data-partner agreements, as DARWIN EU has shown.

**Cross-border and cross-agency cooperation.** EMA, FDA and MHRA cannot pool data, but they can run the same package. A common model is what lets authorities compare results, share phenotypes and methods, and divide work.

**Capacity and talent.** Assessors trained on OHDSI tools are productive on any OMOP database. The Book of OHDSI, the EHDEN Academy and the workgroups provide training the authority does not have to build.

### Benefits of accepting, and where appropriate requiring, OMOP-based evidence

**Assessable submissions.** When a sponsor submits an OMOP-based study, the authority can inspect the cohort definitions, re-run the package on its own network and see whether the result replicates. Assessment moves from reading a report to checking the evidence.

**Comparability across submissions and countries.** Studies built on the same model and vocabularies can be compared directly, across sponsors and across the member states or regions the authority serves — the requirement the EU HTA Regulation's joint clinical assessments now impose.

**Lower burden and faster review.** Standard methods and standard outputs (characterisation, diagnostics, calibrated estimates) reduce the back-and-forth of clarification questions and let assessors focus on the clinical interpretation.

**A path for guidance and qualification.** ENCePP methodological standards, the HMA-EMA catalogue of RWD sources, FDA's RWE guidance and NICE's RWE framework all point to transparency, reproducibility and fitness-for-purpose assessment. OMOP and the OHDSI diagnostics operationalise those criteria; referencing them in guidance gives sponsors a concrete target.

**Alignment with what peers already accept.** EMA generates on OMOP, FDA funded it and BEST runs on it, MHRA's CPRD is on it, NICE has argued for it. An authority that accepts OMOP-based evidence is aligning with the standard its peers already use.

## 5. What it takes

| Element | Adoption path (the authority's own analyses) | Acceptance path (evidence from others) |
| --- | --- | --- |
| Decision | Make OMOP the authority's reference model for observational analyses, as EMA did with DARWIN EU | State in guidance that OMOP-based studies with OHDSI diagnostics are a recognised route to fit-for-purpose RWE |
| Capability | A coordination function (in-house or contracted, as Erasmus MC is for EMA); epidemiologists and data scientists trained on OHDSI tools; a secure environment running the stack (Broadsea) | Assessors trained to read ATLAS cohort definitions, CohortDiagnostics and calibrated estimates; access to an OMOP database or network to replicate submitted analyses |
| Data | A network of data partners under framework agreements, or the authority's own databases (CPRD model); catalogued in the HMA-EMA catalogue; DataQualityDashboard as entry criterion | Sponsor-held OMOP databases and network partners; requirement that submitted packages be executable and versioned |
| Methods | Standard study types (characterisation, incidence, drug utilisation, comparative safety/effectiveness) as routine; complex studies via HADES/Strategus | Reference ENCePP, FDA RWE guidance and NICE RWE framework; recognise OHDSI diagnostics and negative-control calibration as transparency measures |
| Timeline | DARWIN EU went from contract to first routine studies in about 18 months; a national authority with existing data can run a first OMOP study within a year | Guidance update and assessor training within a year; first replicated submission as a pilot |
| Community | Join OHDSI workgroups (pharmacovigilance evidence, HTA, methods) and the regional chapter; take part in network studies; shape vocabularies and phenotypes | Same; plus bilateral replication exercises with peer authorities |

What is not required: pooling or transferring patient-level data, replacing existing systems such as Sentinel or national registries (they can run alongside, or be mapped), or paying for software.

## 6. Use cases across regulatory functions

| Function | Use case | Typical question | OHDSI method / tool | Example |
| --- | --- | --- | --- | --- |
| Pharmacovigilance | Signal assessment and refutation | Is the reported association real, and what is the background rate? | SelfControlledCaseSeries, CohortMethod, IncidencePrevalence, empirical calibration | DARWIN EU PRAC studies (19 in the latest period); FDA BEST vaccine-safety surveillance |
| Pharmacovigilance | Background incidence for safety monitoring | What are expected event rates in the population and subgroups? | IncidencePrevalence, Characterization | DARWIN EU and OHDSI COVID-19 vaccine background-rate studies |
| Assessment | Drug utilisation and population characterisation | Who is using the product, how, and does use match the label? | DrugUtilisation, Characterization, treatment pathways | DARWIN EU routine drug-utilisation studies |
| Assessment | Comparative safety and effectiveness | Is product A safer or more effective than B in routine care? | CohortMethod with large-scale propensity scores, EvidenceSynthesis | LEGEND-HTN (4.9M patients, 22,000 estimates) |
| Assessment | Replicating a sponsor's submitted study | Does the sponsor's result hold on independent data? | Executable study packages (Strategus), CohortDiagnostics | Replication is routine within OHDSI network studies |
| Scientific advice | Feasibility and design of post-authorisation studies | Can this PASS be run, where, and how fast? | Feasibility counts across the network, CohortDiagnostics | DARWIN EU feasibility assessments |
| Crisis response | Rapid evidence in a public-health emergency | What is the safety profile of a repurposed drug, now? | Study-a-thons on the network | OHDSI hydroxychloroquine safety study (2020) |
| HTA | Multi-country comparative evidence for joint assessment | Can the same analysis be reproduced across member states? | Network studies with open code; HTA workgroup | EHDEN/NICE common-data-model paper; EU JCA |
| Policy and surveillance | Public-health monitoring and health-system steering | Incidence, prevalence and care patterns over time, by region | Achilles, Characterization, Ares | FinOMOP, CDC Foundation data modernisation |
| Data strategy | Data-source qualification | Is this database fit for this regulatory purpose? | DataQualityDashboard, Achilles, HMA-EMA catalogue | DQD as entry criterion in DARWIN EU and EHDEN |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
| --- | --- | --- |
| EMA generates on OMOP | DARWIN EU: \~40 data partners, \~250M patients, \~110 studies since 2022 | [EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu) |
| Regulatory speed | Median 5.8 months protocol approval to results; 19 PRAC studies in the latest period | [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf) |
| FDA heritage and use | OMOP founded 2008 as FDA-chaired partnership; FDA CBER BEST on OMOP since 2017; $10M OHDSI contract (2020); COVID-19 vaccine-safety surveillance | [OHDSI–FDA BEST](https://www.ohdsi.org/ohdsi-news-updates/ohdsi-fda-120120/) |
| MHRA dataset on OMOP | CPRD converted and validated; OMOP-mapped CPRD Aurum equivalent to source for resource use and costs | [Drug Safety 2014](https://link.springer.com/doi/10.1007/s40264-014-0214-3); [ISPOR 2025](https://www.ndorms.ox.ac.uk/files/research-groups/isporeurope25_fabiano_presentation.pdf/view) |
| HTA | NICE in EHDEN; RWE framework 2022; PharmacoEconomics paper on common data models for HTA | [NICE](https://www.nice.org.uk/news/blogs/international-collaboration-advancing-the-use-of-real-world-evidence-in-health-technology-assessment); [EHDEN](https://www.ehden.eu/?p=4587) |
| Network scale | 544 data sources, 54 countries, 974M+ patient records; 4,800+ collaborators, 88 countries | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| Scale of evidence | LEGEND-HTN: 4.9M patients, 9 databases, 22,000 calibrated estimates; \~100× the RCT evidence base | [Lancet 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620) |
| Time to evidence | Up to 90%+ shorter: 257-day surveyed average vs days–60 days in network studies | [OHDSI 2018 survey](https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf) |
| European infrastructure | EHDEN: 187 partners, 29 countries, \~830M records; Belgium chose OMOP for EHDS secondary use; OHDSI Europe aligning HDABs | [EHDEN](https://www.ehden.eu/?p=4179); [OHDSI Europe EHDS](https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf) |
| Data quality | \~4,000 automated checks; DQD is the entry criterion for DARWIN EU and EHDEN | [DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) |
| Open source | 100% of tools, vocabularies and methods, no licence | [github.com/OHDSI](https://github.com/OHDSI) |

Not quoted for lack of a primary source: the number of OMOP-based studies cited in FDA or EMA regulatory decisions, and the count of national authorities outside Europe and the US with OMOP programmes. Both would strengthen the card and are worth requesting from the OHDSI leadership or the DARWIN EU coordination centre.

## 8. Decisions, next steps and battle-card settings

**Decisions an authority can take**

1. Adopt OMOP as the reference model for the authority's own observational analyses and stand up (or contract) a coordination function and a secure environment running the OHDSI stack.
2. Recognise OMOP-based studies with OHDSI diagnostics in RWE guidance as a route to fit-for-purpose evidence, and train assessors to read and replicate them.
3. Join the OHDSI community formally: workgroups, regional chapter, and at least one network study a year, alongside peer authorities.

**Where to start / next steps for the battle card**

1. Nominate an RWE lead and join the OHDSI pharmacovigilance and HTA workgroups
2. Map one authority-held database to OMOP (or partner with one that is)
3. Replicate a submitted RWE study on OMOP as a pilot
4. Reference OMOP and OHDSI diagnostics in RWE guidance

**Settings for Battle Card 04**

- Title: Regulators & National Authorities
- WHO: medicines regulators, HTA bodies and national health-data authorities that generate or assess real-world evidence for decisions
- ROLE: executive / head of science (strategy, guidance); RWE / epidemiology / pharmacovigilance unit (evidence generation, assessment); data-science & IT lead (network, secure environment)
- WHY: EMA already runs its evidence network on OMOP and FDA founded it; working on the same open model makes an authority's own evidence faster and every submission it receives reproducible and comparable.
- Pain/problem rows: (1) evidence arrives too slowly for the decision; (2) one database is not enough for rare outcomes and generalisability; (3) submitted RWE cannot be reproduced or compared; (4) dependence on sponsors and vendors for evidence and tooling; (5) authorities cannot pool data or work the same way across borders.
- Numbers to quote: \~110 DARWIN EU studies, 5.8 months median, \~40 DARWIN EU partners, 974M+ records, $10M FDA BEST contract, 100% open source.
- Value in numbers: up to 90%+ less time to evidence; \~100× larger cohorts; 22,000 estimates from one package.
