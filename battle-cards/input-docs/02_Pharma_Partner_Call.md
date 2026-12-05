# OHDSI Pharma Partner Call

*Why pharmaceutical companies should engage with the OHDSI community and leverage the OMOP Common Data Model*

Oct 9, 2026 · @Chris Baldwin · Draft v0.1 — basis for Stakeholder Battle Card 02 (Pharma)

## 1. Introduction

This document invites pharmaceutical and biotech companies to engage with the Observational Health Data Sciences and Informatics (OHDSI) community and to adopt the OMOP Common Data Model (CDM) as the backbone of their real-world evidence (RWE) work. It is written in the style of the EHDEN Data Partner Call, but with one difference: OHDSI is an open-science community, not a funded consortium. There is no grant on offer. What is on offer is a shared standard, a shared tool stack, a shared methods base and a global network of OMOP-mapped data partners that the industry helped create and continues to shape.

The call is addressed to the people in pharma who own evidence generation and the data behind it: heads of real-world evidence, epidemiology and pharmacovigilance; medical affairs and health economics (HEOR) leads; clinical development and trial-operations leads; data science, data engineering and IT leads responsible for RWD platforms; and the external-affairs and regulatory functions that engage with EMA, FDA and HTA bodies.

The document explains what OHDSI and OMOP are, why they matter to pharma now, the benefits of engaging, what the community offers and what it asks in return, concrete ways to get involved, and the use cases and proof points that support the case. It is intended as the source material for a one-page Stakeholder Battle Card for pharma.

## 2. The OHDSI community and the OMOP CDM

OMOP was built by and for the pharmaceutical industry. The Observational Medical Outcomes Partnership began in 2008 as a public-private partnership chaired by the US FDA and funded through the Foundation for the NIH with PhRMA member companies, to test whether observational data could reliably detect drug safety signals. The OMOP Common Data Model and its standardized vocabularies were the result. When the partnership ended in 2013, the community continued as OHDSI, an open-science collaborative coordinated from Columbia University, with the explicit aim of generating reliable evidence from observational health data at scale. Pharma companies such as Janssen were founding contributors and remain among the most active collaborators.

**What OHDSI is today.** OHDSI is a global, multi-stakeholder, interdisciplinary community of more than 4,800 collaborators in 88 countries. The OHDSI data network covers 544 data sources in 54 countries and close to one billion unique patient records, all standardized to the OMOP CDM. The community maintains the CDM and vocabularies, develops a complete open-source analytics stack, publishes peer-reviewed methods and runs network studies in which a single analysis package is executed across dozens of databases without patient-level data leaving any site ([OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf)).

**How federated evidence generation works.** Each data holder converts its data once to the OMOP CDM and installs the OHDSI tools locally. A study is designed centrally as a protocol plus an executable analysis package (ATLAS, HADES, Strategus). Each site runs the package against its own CDM and returns only aggregate results. Results are combined, published with full code, and are reproducible by anyone with an OMOP database. This is the same model used by EHDEN and by EMA's DARWIN EU.

**Why this matters for a pharma company.** The analyses a company runs on its own licensed data assets (claims, EHR, registries) and the analyses run across the global network use the same data model, the same vocabularies, the same tools and the same methods. Evidence can be generated internally, replicated externally and submitted to regulators in a form regulators already use themselves.

## 3. Why now: the regulatory and market context

Regulators in Europe and the US have moved from accepting RWE in principle to generating it themselves, on OMOP. That changes the question for pharma from "should we use OMOP?" to "can we afford to be on a different standard from our regulators?"

- **EMA runs its own OMOP network.** DARWIN EU, operational since 2022 and coordinated by Erasmus MC, has around 40 onboarded data partners covering roughly 250 million patients and has delivered about 110 studies for EMA committees. EMA's third annual RWD report records a median of 5.8 months from protocol approval to study results and 19 studies conducted to support PRAC in the latest period. Study results feed PRAC signal assessments, CHMP evaluations, paediatric investigation plans and feasibility checks for post-authorisation studies ([EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf)).
- **The European evidence infrastructure is OMOP-based.** EHDEN (IMI, 2018–2024) standardized more than 200 data sources across 29 countries; the EHDEN Foundation continues with 100+ data partners and 64 certified SMEs. The European Health Data Space (EHDS) regulation will formalise secondary use of health data across member states, and DARWIN EU is positioned as the regulatory channel into it ([EHDEN](https://www.ehden.eu/ehden-f-data-partners/)).
- **US regulators and sponsors use the same standard.** OMOP originated as an FDA–industry partnership; FDA's RWE framework under the 21st Century Cures Act and subsequent guidance has made RWE a routine component of submissions, and OMOP-based studies are regularly submitted alongside traditional pharmacoepidemiology ([OHDSI/OMOP overview for pharma](https://intuitionlabs.ai/articles/omop-common-data-model-ohdsi-real-world-data)).
- **HTA and payers want comparable, reproducible evidence.** The EU HTA Regulation (joint clinical assessments from 2025) and national HTA bodies increasingly expect transparent, replicable observational analyses across multiple countries, which is what a common data model and shared analytics are designed to deliver.
- **The data vendors have already moved.** Most major licensed RWD assets used by pharma are available in OMOP form, and the leading RWE service providers and CROs build their platforms on the OHDSI stack, so OMOP is now the path of least resistance for multi-source work.

The practical consequence: a pharma company that standardizes its RWD on OMOP can run the same study internally, with data partners, with CROs and in DARWIN EU-style settings, and can show regulators and HTA bodies evidence generated with the methods and tools they themselves use.

## 4. Why become an OHDSI pharma partner?

Below we list the key reasons why a pharmaceutical company may wish to engage with OHDSI and standardize on the OMOP CDM.

**Regulatory-grade evidence in the regulator's own language.** EMA generates its own evidence on OMOP through DARWIN EU, and FDA co-founded the model. Evidence produced with the same data model, vocabularies, tools and methods is easier to assess, easier to replicate and harder to dismiss. Sponsors can pre-empt regulatory questions by running the analysis the regulator would run.

**Faster evidence, from months to days.** Once data are in OMOP, a question that used to need a bespoke extract, a new data-use agreement and a custom analysis can be answered with an existing cohort definition and a packaged analysis. OHDSI network studies have run one package across 10–20+ databases in weeks; DARWIN EU reports a median of 5.8 months from protocol approval to results, and study-a-thons have produced publishable results in days. For a sponsor this shortens time to a feasibility answer, a safety signal assessment or a label-supporting analysis.

**Evidence at a scale no single dataset can offer.** LEGEND-HTN compared first-line antihypertensives across 4.9 million patients in nine databases, generating 22,000 calibrated effect estimates, against roughly 31,000 patients in the randomized trials behind the guidelines. The OHDSI network covers close to a billion patient records in 54 countries. Rare outcomes, rare diseases and small subgroups become studiable.

**One standard across internal and external data.** Licensed claims and EHR assets, trial data, registries and partner data can all sit in the same model with the same vocabularies. Internal teams stop re-mapping the same sources, analyses transfer between therapeutic areas and geographies, and the company's own evidence is directly comparable with evidence from the network.

**Reproducibility and transparency by design.** Every OHDSI study is run from a versioned, openly published analysis package. Cohort definitions, phenotype diagnostics and data-quality checks are standard and inspectable. This is the form of evidence that regulators, HTA bodies and journals increasingly require, and it reduces the risk of a finding that cannot be replicated.

**A pre-competitive space that lowers the cost of entry.** Many of the questions pharma needs answered are not competitive: background incidence rates for safety assessment, validated phenotypes, drug-utilisation patterns, comparative safety of established drug classes, and the methods themselves. OHDSI is where these are answered once, in the open, and shared, so that each company does not pay to rebuild them. Null and negative results are published, which is exactly the evidence that is hardest to obtain commercially. Pre-competitive work is also the most common first step into the community and carries no disclosure risk for a company's own pipeline.

**Federated by design: partner data stays with the partner.** Network studies move the analysis to the data and return only aggregate results. Sponsors can work with hospitals, registries and biobanks that would never transfer patient-level data, and can do so under the partner's own governance. This widens the pool of accessible data and shortens contracting.

**A validated, open methods base instead of a proprietary black box.** OHDSI methods — large-scale propensity-score comparative effectiveness (CohortMethod), self-controlled case series, patient-level prediction, empirical calibration — are peer-reviewed, benchmarked in published method evaluations and used across the community. The code is open, the vendor lock-in is zero, and the same methods are applied by academic and regulatory groups.

**Influence on the standard you depend on.** The CDM, vocabularies and tools are shaped in open workgroups. Companies that participate help define how drug exposure, oncology regimens, devices, genomics and outcomes are represented, instead of adapting to decisions made without them.

**Talent, training and a lower cost of internal capability.** A shared standard means a shared skills market: analysts trained on OHDSI tools are productive on any OMOP database. The Book of OHDSI, the EHDEN Academy, weekly workgroups and annual symposia provide training at no licence cost and reduce the cost of personnel turnover.

**Credibility and partnership with the academic and regulatory community.** Pre-competitive participation in network studies, workgroups and the symposia builds relationships with the academic centres, data partners and regulators that pharma needs for sponsored studies, trial recruitment and post-authorisation commitments. Evidence that is co-generated with the community carries more weight than evidence generated alone.

**Readiness for what comes next.** EHDS, the EU HTA Regulation, DARWIN EU and AI-based evidence generation all build on standardized data. Companies with their RWD in OMOP are positioned to take part; companies without it will be asked to convert later, under time pressure.

## 5. What the OHDSI community offers

Everything below is open source, freely available and maintained on [github.com/OHDSI](https://github.com/OHDSI).

| Area | What is available | Key components |
| --- | --- | --- |
| Data standard | The OMOP CDM (v5.4) and the OHDSI Standardized Vocabularies (Athena), covering conditions, drugs (RxNorm, ATC), procedures, measurements, devices, oncology and more | CommonDataModel, Athena, Usagi |
| ETL and mapping | Tools to profile source data, design and document the mapping, and run it | WhiteRabbit, Rabbit-in-a-Hat, Perseus |
| Data quality and characterisation | Automated data-quality checks (\~4,000 per CDM), database characterisation, cohort diagnostics | DataQualityDashboard, Achilles, Ares, CohortDiagnostics, OmopSketch |
| Study design | Web-based cohort definition, concept sets, characterisation, incidence, estimation and prediction design | ATLAS, WebAPI, PhenotypeLibrary, Keeper |
| Analytics methods | Validated R packages for comparative effectiveness, safety surveillance, incidence, prediction and evidence synthesis | HADES: CohortMethod, SelfControlledCaseSeries, PatientLevelPrediction, Characterization, EvidenceSynthesis |
| Network execution | Packaging and running a study across many sites with only aggregate results returned; results viewers | Strategus, OhdsiShinyModules, ohdsi-studies on GitHub |
| Deployment | One-command local deployment of the full stack | Broadsea (Docker) |
| Evidence | Published network studies and the methods behind them; LEGEND; the OHDSI Evidence Network | ohdsi.org/research, PubMed |
| Education | The Book of OHDSI, EHDEN Academy courses, tutorials, the OHDSI forums and weekly community calls | book.ohdsi.org, academy.ehden.eu, forums.ohdsi.org |
| Community | Workgroups (CDM, vocabularies, oncology, pharmacovigilance evidence, HTA, methods, industry), regional chapters (OHDSI Europe, APAC, …), annual Global and European symposia, study-a-thons | ohdsi.org/workgroups |

The network itself — 544 OMOP data sources in 54 countries — is not a resource a company can query at will; it is a community of independent data partners who decide study by study whether to take part. What OHDSI offers is the standard, tools and process that make such participation possible, and a community in which studies are proposed, joined and published openly.

## 6. What we ask of pharma partners

OHDSI has no membership fee and no contract. The community grows through contribution. We ask pharma partners to:

1. **Adopt the standard internally.** Convert licensed and in-house RWD assets to the OMOP CDM, run the OHDSI data-quality checks, and use the OHDSI tools as the default platform for observational analyses. Where source data are purchased, ask vendors for OMOP-formatted deliveries.
2. **Contribute people and expertise.** Encourage epidemiologists, statisticians, data scientists and engineers to join workgroups (industry, pharmacovigilance evidence, oncology, vocabularies, HTA, methods) and community calls, and to lead or co-lead study proposals.
3. **Run and publish network studies.** Propose research questions, write protocols and analysis packages in the open, and publish results with code, including null and negative findings. Pre-competitive questions — background incidence rates, phenotype validation, drug-utilisation patterns, comparative safety of established drug classes — are ideal entry points.
4. **Contribute to the open-source stack.** Report issues, contribute code, vocabulary mappings and phenotype definitions, and fund development of features the company needs, released under the community's open licences.
5. **Support the ecosystem.** Sponsor the Global and European symposia, study-a-thons and training; fund data partners' OMOP conversions through programmes such as EHDEN-style calls or IHI consortia; and partner with certified SMEs rather than building proprietary alternatives.
6. **Bring evidence into regulatory and HTA dialogue.** Use OMOP-based analyses in scientific advice, post-authorisation commitments and HTA submissions, and share learnings with the community about what regulators accepted and why.

What is not asked: patient-level data is never pooled or transferred; participation in any individual study is voluntary; a company retains full control over its own data, its research agenda and the timing of its publications.

## 7. Ways to engage

Engagement can start small and grow. The pathways below are cumulative; most companies active in OHDSI today began at the first level.

| Level | What it looks like | Typical first step | Who leads it in the company |
| --- | --- | --- | --- |
| 1. Learn and observe | Staff join the OHDSI forums and weekly community calls, read The Book of OHDSI, attend a symposium or tutorial | Register at ohdsi.org; attend the next OHDSI Global or Europe symposium | RWE / epidemiology lead |
| 2. Convert and use | One or more licensed RWD assets converted to OMOP; ATLAS, HADES and DataQualityDashboard deployed internally (Broadsea); existing analyses re-run on the stack | Run WhiteRabbit on one asset; stand up Broadsea; convert one high-use database with a certified SME or the vendor's OMOP delivery | Data engineering / RWD platform lead |
| 3. Join network studies | Run OHDSI or EHDEN network study packages on the company's OMOP databases and contribute results; co-author publications | Pick an open study on ohdsi-studies (GitHub) relevant to a therapeutic area and execute it | Epidemiology / safety lead |
| 4. Lead studies and methods | Propose and lead a network study; contribute phenotypes, vocabulary mappings and code; co-chair a workgroup | Bring a pre-competitive question (background rates, drug utilisation, phenotype validation) to the relevant workgroup | Therapeutic-area RWE lead; methods lead |
| 5. Shape and sustain the ecosystem | Sponsor symposia, fund tool development and data-partner conversions, take part in IHI/EHDEN-type consortia, represent industry in CDM and vocabulary governance | Sponsor the next symposium; join an IHI call with OHDSI partners | External affairs / R&D leadership |

All levels are open to any company. There is no application window; the entry point is a person attending a call or a workgroup and a database converted to OMOP.

## 8. Use cases across the product lifecycle

The same OMOP database and tool stack serve questions from early development to post-marketing. Each row is a use case the community already runs at scale.

| Lifecycle stage | Use case | Typical question | OHDSI method / tool | Example |
| --- | --- | --- | --- | --- |
| Discovery and early development | Disease natural history and unmet need | How many patients have condition X, how are they treated, what are their outcomes? | Characterization, Achilles, ATLAS cohorts | OHDSI characterisation studies; EHDEN natural-history studies |
| Trial design and operations | Feasibility, site selection and eligibility optimisation | How many eligible patients exist per site and country; which criteria cut enrolment most? | ATLAS cohorts, CohortDiagnostics, feasibility counts on the network | Trial-feasibility queries across EHDEN/OHDSI partners; eligibility-criteria studies |
| Trial design | External and synthetic control arms, background rates | What are the expected event rates in the untreated population? | IncidencePrevalence (DARWIN EU), Characterization | DARWIN EU background-incidence studies used for COVID-19 vaccine safety |
| Submission and launch | Comparative effectiveness and safety vs. standard of care | Is drug A safer/more effective than drug B in routine care? | CohortMethod with large-scale propensity scores, empirical calibration, EvidenceSynthesis | LEGEND-HTN (4.9M patients, 22,000 estimates, Lancet 2019) |
| Post-authorisation | Pharmacovigilance: signal detection, assessment and refutation | Is the reported association real, and what is the background rate? | SelfControlledCaseSeries, CohortMethod, PRAC-style DARWIN EU protocols | DARWIN EU PRAC studies (19 in the latest EMA reporting period) |
| Post-authorisation | PASS/PAES and regulatory commitments | Can a post-authorisation safety study be run across multiple EU countries quickly? | Strategus study packages across EHDEN/DARWIN EU partners | DARWIN EU median 5.8 months protocol to results |
| Medical affairs and HEOR | Drug utilisation, adherence, treatment pathways | How is the product used, by whom, and in what sequence? | DrugUtilisation (DARWIN EU), Characterization, treatment-pathway studies | OHDSI treatment-pathway studies (diabetes, hypertension, depression) |
| HTA and market access | Multi-country comparative evidence for joint clinical assessments | Can the same analysis be reproduced across member states' data? | Network studies with published code; EU HTA workgroup | OHDSI HTA workgroup; EHDEN multi-country studies |
| Precision medicine and AI | Patient-level prediction, risk stratification, model validation | Which patients will benefit or be harmed, and does the model transport across sites? | PatientLevelPrediction, DeepPatientLevelPrediction, FeatureExtraction | Externally validated OHDSI prediction models across 9+ databases |
| Data strategy | Data-asset evaluation and vendor comparison | Is this dataset fit for the question before we license it? | DataQualityDashboard, Achilles, Ares, OmopSketch | DQD as entry criterion in EHDEN and DARWIN EU |

## 9. Proof points and numbers to quote

Figures below were verified against the linked sources in October 2026. Those marked "up to" compare a survey average with best-case network studies and should be quoted with that qualifier.

| Claim | Figure | Source |
| --- | --- | --- |
| OHDSI community size | 4,800+ collaborators, 88 countries | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| OHDSI data network | 544 OMOP data sources, 54 countries, 974M+ unique patient records | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| EMA regulatory use | DARWIN EU: \~40 data partners, \~250M patients, \~110 studies since 2022 | [EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu) |
| Regulatory speed | Median 5.8 months from protocol approval to results; 19 PRAC studies in the latest period | [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf) |
| European infrastructure | EHDEN project: 187 partners, 29 countries, \~830M records; EHDEN Foundation: 100+ partners, 200+ sources, 64 certified SMEs in 22 countries | [EHDEN](https://www.ehden.eu/ehden-f-data-partners/); [EHDEN Year 4 report](https://www.ehden.eu/wp-content/uploads/2023/05/Year-4-partner-report_final.pdf) |
| Scale of evidence | LEGEND-HTN: 4.9M patients, 9 databases, 22,000 calibrated hazard ratios; \~3.2M new users vs \~31K in guideline RCTs (\~100x) | [Suchard et al., Lancet 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620) |
| Time to evidence | Up to 90%+ shorter: 257-day surveyed average per traditional study vs days (study-a-thons) to 60 days (9-database validation) | [OHDSI 2018 survey](https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf) |
| Data quality | \~4,000 automated checks per CDM; DQD is the entry criterion for EHDEN and DARWIN EU | [DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) |
| Industry heritage | OMOP began in 2008 as an FDA-chaired, PhRMA-funded public-private partnership; founding pharma contributors remain active collaborators | [OHDSI/OMOP overview](https://intuitionlabs.ai/articles/omop-common-data-model-ohdsi-real-world-data) |
| Open source | 100% of tools, vocabularies and methods are open source on github.com/OHDSI | [github.com/OHDSI](https://github.com/OHDSI) |

Two figures that would strengthen the pharma case but could not be verified from a primary source and are therefore not quoted: the number of pharma companies with OMOP-converted internal data platforms, and the number of FDA/EMA submissions that have included OMOP-based studies. Both are worth sourcing from the OHDSI industry workgroup before the battle card is finalised.

## 10. Next steps

There is no application form. A company responds to this call by taking the first step at whichever engagement level fits, and by letting the OHDSI industry workgroup know it has done so: the workgroup is the response channel for this call and the entry point for introductions to other workgroups, study leads and data partners.

1. Nominate an OHDSI point of contact in RWE or epidemiology and have them join the weekly OHDSI community call and the forums ([ohdsi.org](https://www.ohdsi.org)).
2. Inventory the company's RWD assets and ask each vendor whether an OMOP delivery is available; run WhiteRabbit on one in-house source to scope a conversion.
3. Deploy Broadsea on an internal environment and re-run one existing analysis with ATLAS and HADES to compare effort and results.
4. Pick one open network study on [ohdsi-studies](https://github.com/ohdsi-studies) in a relevant therapeutic area and execute it on the converted database.
5. Send a delegation to the next OHDSI Global or European symposium and join the industry and pharmacovigilance-evidence workgroups.

**Resources**

- OHDSI community, workgroups and research: [ohdsi.org](https://www.ohdsi.org) · [forums.ohdsi.org](https://forums.ohdsi.org) · [github.com/OHDSI](https://github.com/OHDSI)
- The Book of OHDSI: [book.ohdsi.org](https://ohdsi.github.io/TheBookOfOhdsi/)
- EHDEN Foundation, Academy and certified SMEs: [ehden.eu](https://www.ehden.eu)
- EMA DARWIN EU: [ema.europa.eu](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu)
- OHDSI Europe: [ohdsi-europe.org](https://www.ohdsi-europe.org)

**Decisions for Battle Card 02 (Pharma)**

- ROLE line: RWE / epidemiology lead (evidence owner); RWD platform / data engineering lead (conversion and tooling); regulatory / external affairs lead (regulator and HTA dialogue).
- The pre-competitive framing (background rates, phenotypes, null results) is carried as a distinct benefit and as the recommended first entry point.
- The OHDSI industry workgroup is named as the response channel.
