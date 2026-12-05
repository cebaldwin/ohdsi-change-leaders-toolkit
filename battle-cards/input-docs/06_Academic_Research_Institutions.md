# OHDSI for Academic Research Institutions

*Why the leadership of an independent research institute — epidemiology, public health, biobank — should make OMOP and OHDSI institutional strategy — input document for Stakeholder Battle Card 06*

Oct 14, 2026 · Draft v0.1 · Global (NIH, Horizon/IHI, UKRI, EMA) · balanced across grant income, scientific leadership and talent/infrastructure

## 1. Introduction

This document is the input for Stakeholder Battle Card 06: the case for the leadership of an academic research institution to make the OMOP Common Data Model and the OHDSI community part of institutional strategy. It leads with independent research institutes — epidemiology and pharmacoepidemiology centres, public-health institutes, biobanks and population-cohort organisations — and applies equally to university research faculties and medical-school research departments.

It is written for the people who decide where an institute invests and what it is known for: the CEO, director or director-general; the scientific director and research-group leaders; the heads of data, informatics and IT; and the grants and partnerships office.

It differs from the University Hospital Leadership card (Battle Card 03) in what the institution sells and buys. A hospital's primary asset is clinical care data and its question is compliance and secondary use. A research institute's assets are methods, people, cohorts and credibility; its questions are grant income and consortium eligibility, scientific leadership and publications, and the training, talent and infrastructure that sustain them. OMOP and OHDSI touch all three: the funders and networks that bring money increasingly require the standard; the methods, flagship studies and coordination roles in the community are where scientific reputation is now built; and a shared open stack is the cheapest way to train and keep a data-science workforce.

The framing is global. NIH programmes deliver data in OMOP, EMA's regulatory network runs on it, UK and European cohorts and institutes have adopted it, and the OHDSI community spans 88 countries. The question for an institute is whether it wants to be a user of the standard, a contributor to it, or one of the institutions that leads it.

## 2. What research-institute leadership needs to know

**OMOP is the shared format for observational health data.** The OMOP Common Data Model is an open table structure plus a standard vocabulary into which EHR, claims, registry, cohort and biobank data are converted once. Analyses written for one OMOP source run unchanged on any other, which is what makes multi-database, multi-country studies routine.

**OHDSI is the open scientific community around it.** Observational Health Data Sciences and Informatics is a non-commercial collaborative of more than 4,800 researchers, clinicians, data scientists and engineers in 88 countries, coordinated from Columbia University with regional chapters led by Erasmus MC (Europe), Oxford (UK) and others. It maintains the model and vocabularies, develops the complete open-source analytics stack, publishes empirically evaluated methods, and runs network studies. There is no membership fee or licence.

**Federated science at scale.** The OHDSI data network comprises 544 sources in 54 countries and close to a billion patient records, none of which are pooled. A study is a protocol plus an executable package; each site runs it locally and returns aggregate results, which are combined and published with full code.

**It is where the funders and regulators are.** NIH's All of Us, N3C and eMERGE programmes deliver data in OMOP; EMA's DARWIN EU generates regulatory evidence on it and is coordinated by an academic institute; FDA funds OHDSI methods work; UK Biobank, CPRD and SIDIAP are mapped to it; European IHI and Horizon consortia build on it.

**Scientific output is substantial.** The community has published more than 750 papers, including in The Lancet, JAMA, Nature Medicine and JACC, and its methods — large-scale propensity-score comparative effectiveness, empirical calibration, patient-level prediction, self-controlled designs — are referenced in ENCePP guidance. Flagship studies such as LEGEND-HTN (4.9 million patients, 22,000 effect estimates) set the benchmark for observational evidence.

**An institute can play three roles.** As a *data holder* its cohorts and databases join the network; as a *methods and coordination centre* it leads studies, develops tools and runs network infrastructure for regulators and consortia; as a *training hub* it teaches the standard and tools. Erasmus MC, Oxford, Columbia, IDIAP Jordi Gol and THL each play two or three of these.

## 3. Why now

- **Funders have standardised on OMOP.** NIH's All of Us Research Program, the National COVID Cohort Collaborative (N3C) and eMERGE deliver or require data in the OMOP CDM; EU IHI and Horizon health-data calls build on EHDEN and DARWIN EU; UKRI/HDR UK programmes and UK Biobank are on the model. Grant applications that propose multi-database work on another standard now have to justify it ([OHDSI Book 2021 on All of Us, eMERGE, N3C](https://www.ohdsi.org/wp-content/uploads/2021/09/OHDSI-Book2021-Final.pdf); [UK Biobank to OMOP, JAMIA](https://www.ohdsi.org/who-we-are/collaborators/erica-voss/)).
- **Regulators contract academic institutes to run their evidence networks.** EMA's DARWIN EU is coordinated by Erasmus MC and has delivered about 110 studies with \~40 data partners; FDA awarded OHDSI researchers a $10 million methods contract for its BEST programme. The coordination, methods and study-execution roles in these networks are held by academic institutes that adopted OMOP early ([EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [OHDSI–FDA BEST](https://www.ohdsi.org/ohdsi-news-updates/ohdsi-fda-120120/)).
- **Scientific leadership in observational research has moved to open networks.** The highest-impact observational studies of the last five years — LEGEND, the COVID-19 study-a-thons, hydroxychloroquine safety, vaccine background rates — were run as OHDSI network studies with open code. The community's >750 publications and its citation in ENCePP guidance mean the methods conversation happens inside it ([OHDSI 2024 year in review](https://www.ohdsi.org/wp-content/uploads/2024/12/OHDSI-Ryan-2024-Year-in-Review-10dec2024-1.pdf)).
- **National programmes are being built by institutes on OMOP.** Finland's THL co-founded FinOMOP with the university hospitals; IDIAP Jordi Gol converted SIDIAP (8 million Catalans); Oxford's NDORMS leads the OHDSI UK hub; OHDSI Europe is aligning EHDS Health Data Access Bodies on OMOP. The institutes that hold these roles set national research agendas ([FinOMOP](https://www.ehden.eu/?p=8188); [OHDSI Europe EHDS slides](https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf)).
- **The talent market has standardised too.** Epidemiologists and data scientists increasingly expect to work with ATLAS, HADES and OMOP; institutes on the standard recruit from a global pool and retain skills that transfer between projects. The EHDEN Academy and The Book of OHDSI provide training the institute does not have to build.
- **AI and prediction research need standardised longitudinal data.** Patient-level prediction, foundation models on EHR data and federated learning all start from OMOP-formatted sources; institutes without it are not in the consortia doing that work.

## 4. Why invest

### Grant income and consortium eligibility

**Eligibility for the calls that fund multi-database research.** IHI, Horizon Europe, NIH and UKRI programmes, and regulator contracts such as DARWIN EU, select partners whose data and methods are on OMOP. An institute on the standard is shortlisted; one that is not has to partner through someone who is.

**Coordination and methods roles, not just data-partner roles.** The best-funded positions in these networks — coordination centre, methods work package, study execution — go to institutes with demonstrated OHDSI capability. Erasmus MC (DARWIN EU), Oxford (OHDSI UK, EHDEN methods) and Columbia (OHDSI coordinating centre) are the model.

**Industry-sponsored and regulatory studies.** Pharma, HTA and regulators commission network studies from institutes that can run them across many sources quickly and reproducibly. The institute's cohorts gain value as study sites, and its epidemiologists as study leads.

**Cheaper to deliver what is funded.** One standardised data asset and one tool stack mean each new grant reuses infrastructure rather than rebuilding it; a feasibility answer takes hours and a network study weeks.

### Scientific leadership, methods and publications

**Scale no single cohort offers.** An institute's own cohort answers one population's questions; the network of 544 sources answers rare-outcome, subgroup and generalisability questions and lets the institute replicate its findings across countries before publication. LEGEND-HTN's 4.9 million patients versus 31,000 in trials is the kind of evidence base that reaches The Lancet.

**Methods leadership in the open.** The methods that now define credible observational research — large-scale propensity scores, negative-control calibration, patient-level prediction, self-controlled designs — are developed and benchmarked in OHDSI workgroups. Institutes that contribute shape the field's standards and are cited for it.

**Reproducibility as a reputational asset.** Every OHDSI study is an open, versioned package. Findings that others can re-run are the ones that survive scrutiny and are cited in guidance; the institute's name on them carries weight with regulators and journals.

**Visibility.** Network studies are co-authored across institutions and countries; symposia, workgroup leadership and chapter roles put the institute's scientists in front of the field.

### Training, talent and infrastructure

**A workforce trained on the field's standard.** PhD students and postdocs trained on OHDSI tools are productive on any OMOP source and employable anywhere; the institute becomes a place people come to learn the standard. The Book of OHDSI, the EHDEN Academy and tutorials provide the curriculum.

**Infrastructure that is free and maintained by thousands.** The full stack — ETL design, data quality, cohort definition, analytics, study execution — is open source and improved continuously by the community. The institute's investment is in people, not licences.

**Data assets that appreciate.** A cohort or biobank mapped to OMOP is catalogued (EHDEN Portal, HMA-EMA catalogue), discoverable by sponsors and consortia, and usable in many more studies than one in a bespoke format.

**Institutional memory.** Standard phenotypes, study packages and quality checks persist beyond individual grants and staff, reducing the cost of turnover.

### Cost and risk

**Cost.** Mapping a cohort or database is a one-time effort supported by published methods, certified SMEs and the community; the tools cost nothing; most of the spend is staff time that grants already fund.

**Risk of not acting.** Funders, regulators and national programmes are allocating the leadership roles now. Institutes that join later join as data suppliers to networks others coordinate.

## 5. What it takes

| Element | Data-holder route | Methods / coordination-centre route | Training-hub route |
| --- | --- | --- | --- |
| Decision | Make OMOP the institute's standard for its cohorts, registries and biobank data | Commit a research group to OHDSI methods development and network-study leadership | Adopt OHDSI tools and The Book of OHDSI in graduate and professional training |
| People | 1–2 FTE data engineers for the ETL (often with a certified SME); a terminology lead; epidemiologists trained on ATLAS/HADES | Statisticians and epidemiologists active in OHDSI workgroups; software engineers contributing to HADES/Strategus; a study-coordination function | Faculty who teach the stack; teaching assistants; access to demo OMOP data |
| Infrastructure | Secure environment running the OHDSI stack (Broadsea); DataQualityDashboard in routine use; source catalogued in EHDEN Portal / HMA-EMA catalogue | Same, plus results-hosting (OhdsiShinyModules) and capacity to run many sites' packages | Teaching instance of ATLAS; course materials from EHDEN Academy |
| Timeline | Profiling in weeks; first-version CDM in 3–9 months depending on sources; first network study in year one | Immediate participation in studies; coordination roles typically follow 1–2 years of visible contribution | One semester to add OHDSI to a curriculum |
| Governance | Data-access committee; study-by-study participation; patient-level data never leaves | Open-science policy for code and protocols; authorship conventions of the community | None beyond normal teaching |
| External support | OHDSI workgroups, regional chapter, certified SMEs, EHDEN Academy | OHDSI coordinating centre, methods and HADES workgroups | EHDEN Academy, The Book of OHDSI, OHDSI tutorials |

The three routes are cumulative; most leading institutes started as data holders and grew into the other two. What is not required: replacing existing cohort infrastructure, transferring patient-level data, or paying for software.

## 6. Use cases

| Function | Use case | Typical question | OHDSI method / tool | Example |
| --- | --- | --- | --- | --- |
| Epidemiology | Multi-database descriptive and incidence studies | What is the incidence, prevalence and natural history across populations? | Characterization, IncidencePrevalence, treatment pathways | OHDSI and DARWIN EU characterisation studies |
| Pharmacoepidemiology | Comparative effectiveness and safety | Is A safer or more effective than B, and does it replicate across countries? | CohortMethod, SelfControlledCaseSeries, EvidenceSynthesis, empirical calibration | LEGEND-HTN (Lancet 2019) |
| Methods research | Developing and benchmarking methods | How do designs perform under confounding and measurement error at scale? | OHDSI methods workgroup, HADES, MethodEvaluation | ENCePP-cited OHDSI methods work |
| Prediction & AI | Patient-level prediction and external validation | Does a risk model transport across sites and health systems? | PatientLevelPrediction, DeepPatientLevelPrediction, FeatureExtraction | Models validated across 9+ OHDSI databases |
| Public health | Surveillance and health-system monitoring | How do care patterns and outcomes vary by region and over time? | Achilles, Characterization, Ares | FinOMOP (THL), CDC Foundation data modernisation |
| Biobank / cohort | Genotype–phenotype and cohort harmonisation | Can our cohort be analysed with others' without pooling? | OMOP genomic extension, Strategus | UK Biobank, All of Us, eMERGE on OMOP |
| Regulatory science | Running evidence networks for authorities | Can the institute coordinate studies for EMA, FDA or national bodies? | Strategus, study coordination, HMA-EMA catalogue | Erasmus MC for DARWIN EU; OHDSI for FDA BEST |
| Trials | Feasibility and pragmatic-trial design | How many eligible patients, where, and what are expected event rates? | ATLAS cohorts, CohortDiagnostics, feasibility counts | EHDEN Portal feasibility dashboards |
| Phenotyping | Reusable, validated disease definitions | Which definition of condition X is valid across sources? | PhenotypeLibrary, CohortDiagnostics, Keeper | OHDSI phenotype workgroup |
| Training | Graduate and professional education in RWE | How do we train analysts the field will hire? | The Book of OHDSI, EHDEN Academy, ATLAS teaching instances | OHDSI tutorials and symposia |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
| --- | --- | --- |
| Community and network | 4,800+ collaborators, 88 countries; 544 data sources, 54 countries, 974M+ patient records | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| Scientific output | >750 OHDSI publications, including Lancet, JAMA, Nature Medicine, JACC; methods cited in ENCePP guidance | [OHDSI 2024 year in review](https://www.ohdsi.org/wp-content/uploads/2024/12/OHDSI-Ryan-2024-Year-in-Review-10dec2024-1.pdf) |
| Funders on OMOP | NIH All of Us, N3C and eMERGE deliver data in OMOP; UK Biobank mapped to OMOP (JAMIA) | [OHDSI Book 2021](https://www.ohdsi.org/wp-content/uploads/2021/09/OHDSI-Book2021-Final.pdf); [UK Biobank/SIDIAP conversions](https://www.ohdsi.org/who-we-are/collaborators/erica-voss/) |
| Regulators contract institutes | DARWIN EU coordinated by Erasmus MC: \~40 partners, \~110 studies, median 5.8 months; FDA BEST $10M OHDSI contract | [EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [OHDSI–FDA BEST](https://www.ohdsi.org/ohdsi-news-updates/ohdsi-fda-120120/) |
| Institutes leading nationally | THL co-founded FinOMOP (60% of Finland); Oxford NDORMS leads OHDSI UK; Erasmus MC leads OHDSI Europe | [FinOMOP](https://www.ehden.eu/?p=8188); [Oxford onboarding notes](https://dpa-pde-oxford.quarto.pub/oxinfer-onboarding/chapters/useful_terms.html) |
| Scale of evidence | LEGEND-HTN: 4.9M patients, 9 databases, 22,000 estimates; \~100× the RCT evidence base | [Lancet 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620) |
| Time to evidence | Up to 90%+ shorter: 257-day surveyed average vs days–60 days in network studies | [OHDSI 2018 survey](https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf) |
| European infrastructure | EHDEN: 187 partners, 29 countries, \~830M records; 64 certified SMEs | [EHDEN](https://www.ehden.eu/?p=4179); [EHDEN Year 4 report](https://www.ehden.eu/wp-content/uploads/2023/05/Year-4-partner-report_final.pdf) |
| Data quality | \~4,000 automated checks per CDM | [DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) |
| Open source | 100% of tools, vocabularies and methods, no licence | [github.com/OHDSI](https://github.com/OHDSI) |

Not quoted for lack of a primary source: the total grant and contract value flowing through OHDSI-based consortia, and the number of institutes holding OHDSI chapter or coordination roles. Both would strengthen the case and are worth requesting from the OHDSI coordinating centre.

## 8. Decisions, next steps and battle-card settings

**Decisions leadership can take**

1. Make OMOP the institute's standard for its cohorts, registries and biobank data, and catalogue them in the EHDEN Portal / HMA-EMA catalogue.
2. Commit a research group to OHDSI methods and network-study leadership, with open-science authorship and code policies.
3. Put OHDSI tools and The Book of OHDSI into graduate and professional training, and join the regional chapter.

**Where to start / next steps for the battle card**

1. Name a scientific lead and join the OHDSI regional chapter and workgroups
2. Map one flagship cohort or database to OMOP
3. Lead or co-lead one network study in year one
4. Add OHDSI tools to the graduate curriculum

**Settings for Battle Card 06**

- Title: Academic Research Institutions
- WHO: leadership of an independent research institute (epidemiology, public health, biobank) or university research faculty deciding where to invest in data infrastructure and methods
- ROLE: CEO / director (strategy, investment); scientific director / group leaders (methods, studies, publications); head of data & IT / grants office (infrastructure, consortium bids)
- WHY: Funders and regulators now select partners on OMOP, and the leadership roles in their networks go to institutes with OHDSI capability — the standard is where grant income, scientific reputation and talent now meet.
- Pain/problem rows: (1) consortium and grant calls select OMOP partners, and the institute is not one; (2) single cohorts cannot deliver the scale journals and regulators expect; (3) methods leadership has moved to open networks the institute is not in; (4) every project rebuilds its own pipeline, skills do not transfer; (5) data assets are invisible to sponsors and consortia.
- Numbers to quote: >750 OHDSI publications, 974M+ records, \~110 DARWIN EU studies, $10M FDA BEST, 4,800+ collaborators in 88 countries, 100% open source.
- Value in numbers: up to 90%+ less time to evidence; \~100× larger cohorts; 22,000 estimates from one package.
