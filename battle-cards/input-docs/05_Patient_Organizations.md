# OHDSI for Patient Organisations

*Why a disease-specific patient organisation — especially one that runs a registry — should bring its data and its voice to OHDSI and the OMOP Common Data Model — input document for Stakeholder Battle Card 05*

Oct 14, 2026 · Draft v0.1 · Global · patients as data contributors, governance partners and beneficiaries

## 1. Introduction

This document is the input for Stakeholder Battle Card 05: the case for patient organisations to engage with the OHDSI community and the OMOP Common Data Model. It leads with disease-specific organisations — the foundations, associations and alliances that represent people living with a particular condition and that often run, fund or co-own a patient registry — and applies equally to umbrella bodies such as EURORDIS, the European Patients' Forum or national federations that advise on how patient data should be used.

It is written for the people who lead these organisations and decide how their data and their voice are deployed: executive directors and boards, registry and research leads, patient-advocacy and policy leads, and the scientific advisers who sit on their behalf in research consortia, regulatory consultations and ethics committees.

Patient organisations relate to health data in three ways at once, and the card addresses all three. As **data contributors**, many hold registries and patient-reported data that are among the richest sources on their condition and the hardest to combine with anyone else's. As **governance partners**, they are the stakeholders whose trust, consent models and priorities decide whether data use is legitimate. As **beneficiaries**, they are the people waiting for the evidence — on natural history, treatment effects, safety and access — that is slowest to arrive in rare and under-researched conditions.

The framing is global. OMOP is used on every continent, patient-led registries in the US and Europe have already been mapped to it, and the OHDSI community has an active rare-disease workgroup. The question for a patient organisation is how to make sure its data, and its priorities, are part of the evidence that is now being generated at scale.

## 2. What a patient organisation needs to know about OHDSI and OMOP

**OMOP is a common language for health data.** Every hospital, registry and insurer records the same facts — a diagnosis, a drug, a test result — in a different format with different codes. The OMOP Common Data Model is an open, shared structure and vocabulary into which any of these sources can be translated once. After translation, a question written for one source can be asked of all of them.

**OHDSI is the open community behind it.** Observational Health Data Sciences and Informatics is a non-commercial collaborative of more than 4,800 people in 88 countries — researchers, clinicians, data holders, regulators, industry and patient groups — who maintain the standard, build free open-source tools, publish methods and run studies together. There is no company, membership fee or licence. Its data network covers 544 sources in 54 countries and close to a billion patient records.

**Data stays where it is.** OHDSI studies are federated: the analysis is written once and sent to every participating source, each runs it locally, and only summary results come back. No one pools patient-level data, which is why hospitals, national authorities and the European Medicines Agency can take part — and why a patient registry can too, under its own consent and governance.

**It is already the standard regulators use.** EMA's DARWIN EU generates regulatory evidence on OMOP; FDA co-founded the model; MHRA's main database is mapped to it. Evidence produced on OMOP arrives in a form decision-makers already trust.

**Patient registries fit.** Registries built on patient-reported surveys, clinical case-report forms or the European rare-disease common data set have been mapped to OMOP with published methods — by patient foundations, national registries and academic consortia. Mapping does not replace the registry; it creates a copy that can join studies with hospitals, claims and other registries worldwide.

**Patients have a seat.** OHDSI's workgroups are open; the rare-disease, phenotype and vocabulary groups are where disease definitions and outcome measures are decided. A patient organisation that joins helps decide how its condition is represented in every study that uses the standard.

## 3. Why now

- **The rare-disease evidence gap is a data-fragmentation problem.** An estimated 446 million people worldwide live with a rare disease, yet most individual registries hold a few hundred to a few thousand patients, each in its own format. Natural history, treatment effects and safety signals cannot be established from any one of them. Mapping to a common model is the only way registries across countries can be analysed together without pooling data ([NARSE goes OMOP, GMDS 2024](https://www.egms.de/static/en/meetings/gmds2024/24gmds172.shtml)).
- **Registries are converging on OMOP, including patient-led ones.** The Cure Mito Foundation's Leigh syndrome global patient registry, Germany's National Registry for Rare Diseases (NARSE, built on the ERDRI common data set), three pulmonary-hypertension registries and five European biologics registries covering 54,458 patients have all been mapped to OMOP with published, reusable methods ([Cure Mito OMOP poster](https://www.curemito.org/wp-content/uploads/2024/10/omop-poster.pdf); [PH registries, BMC Med Res Methodol 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8565035); [European biologics registries, ARD 2021](https://ard.bmj.com/content/80/Suppl_1/58.2)).
- **Regulators and HTA bodies work on OMOP.** EMA's DARWIN EU has delivered \~110 studies on OMOP, FDA's BEST runs on it, NICE has argued for common data models in HTA. Evidence patient organisations want to put in front of these bodies is strongest when it is produced the same way.
- **The European Health Data Space changes the rules of secondary use.** From March 2029, data holders in the EU — hospitals, registries, biobanks — must make defined data available for secondary use through national access bodies, with a patient opt-out. Patient organisations will be asked how consent, opt-out and benefit-sharing should work; those that understand federated, OMOP-based analysis can shape the answer rather than react to it.
- **Patient involvement is now expected, not optional.** EMA, FDA, HTA bodies and funders require patient input on research priorities, outcome measures and acceptability. OHDSI's open workgroups are where outcome definitions and phenotypes for a condition are actually set.
- **AI will be trained on whatever data is standardised.** Prediction models, decision-support and large language models are being built on OMOP-formatted data. Conditions whose data are not in the standard will be under-represented in the models that result.

## 4. Why engage

### As data contributors and registry owners

**Your registry becomes usable with everyone else's.** Mapped to OMOP, a registry can take part in studies with hospitals, claims databases and other registries on the same condition without sharing a single patient record. For a rare condition this is the difference between a few hundred patients and a few thousand.

**Mapping does not replace or expose the registry.** The source registry continues as it is; the OMOP copy sits under the organisation's control, and each study is a separate decision. Patient-reported outcomes, quality-of-life measures and family history can be represented in the model.

**Free tools, reusable methods, help available.** The OHDSI tool stack is open source; mapping methods for registries built on ERDRI, patient surveys and case-report forms are published and reusable; the OHDSI rare-disease workgroup and EHDEN-certified SMEs provide support.

**Data quality improves.** Running the standard OHDSI data-quality checks on a mapped registry surfaces gaps and inconsistencies that improve the registry itself, and makes it credible to sponsors and regulators.

### As governance partners

**A model that matches patient expectations.** Federated analysis — data stays with its custodian, only aggregate results move, participation is decided per study — is the approach patient communities consistently say they trust. Supporting it gives the organisation a concrete position in consent, opt-out and EHDS debates.

**A seat where definitions are made.** How a condition, a disease stage, a treatment response or an outcome is defined in the standard determines what every study using it can find. OHDSI's rare-disease, phenotype and vocabulary workgroups are open; a patient organisation can bring its outcome measures and priorities into them.

**Transparency you can check.** Every OHDSI study package is open and versioned. An organisation can see exactly what was done with data on its condition, and so can its members.

**Credibility with regulators and funders.** Organisations that engage with OHDSI speak the same language as EMA, FDA and HTA bodies, which strengthens their input to scientific advice, benefit-risk assessments and reimbursement decisions.

### As beneficiaries

**Faster answers.** OHDSI network studies have run one analysis across 10–20 databases in weeks; DARWIN EU delivers regulatory studies in a median of 5.8 months. Natural-history and treatment-pattern questions that take years to answer registry by registry can be answered at network scale.

**Rare outcomes and small populations become studiable.** Pooling the analysis, not the data, across hundreds of sources gives rare conditions the sample sizes that single sources never reach, and lets safety signals in small populations be detected and checked.

**Evidence that reaches decisions.** Studies produced in the regulator's own format are more likely to inform labels, guidelines and reimbursement, which is where patients feel the result.

### Cost and risk

**Low cost, no lock-in.** No licence; a one-time mapping effort (often grant-fundable, with academic or SME partners) and modest ongoing refresh. The alternative — a proprietary registry platform or bilateral data-sharing agreements — is slower, costlier and does not scale.

**The risk of staying out.** Evidence, models and policy are being built on standardised data now. Conditions and communities not represented in the standard will be absent from the results.

## 5. What it takes

| Element | Organisation running a registry | Organisation without its own data |
| --- | --- | --- |
| Decision | Agree to create an OMOP copy of the registry under the organisation's governance, and to decide study participation case by case | Agree to engage in OHDSI governance and priority-setting on behalf of the community |
| Consent and governance | Check that existing consent covers secondary use in federated, aggregate-only analyses (most research consents do); define a data-access process; patient-level data never leaves | Define the organisation's position on consent, opt-out and benefit-sharing for federated use; take it into EHDS and national consultations |
| People and partners | A registry data manager plus an academic or SME partner for the mapping; the OHDSI rare-disease workgroup for disease-specific vocabulary questions | A research or policy lead to attend workgroups; scientific advisers to review phenotypes and outcome definitions |
| Tools | WhiteRabbit and Rabbit-in-a-Hat to profile and design the mapping; Usagi for vocabulary mapping; DataQualityDashboard to check the result; all free | None required; ATLAS demo instances and The Book of OHDSI for literacy |
| Timeline | Published registry mappings took months, not years: profiling in weeks, first OMOP version within 3–6 months, first network study in the first year | Immediate: workgroups are open; first contribution can be a phenotype review or a patient-priority input to a study |
| Funding | Often grant-fundable (rare-disease, IHI, national) with an academic partner; sponsors increasingly fund registry mapping as part of natural-history work | Minimal; time of staff and advisers |

What is not required: moving or sharing patient-level data, replacing the registry platform, committing to any particular study, or paying for software.

## 6. Use cases

| Need | Use case | Typical question | OHDSI method / tool | Example |
| --- | --- | --- | --- | --- |
| Understanding the condition | Natural history and disease burden | How does the condition progress, who is affected, what care do they receive? | Characterization, IncidencePrevalence, treatment pathways | Registry-plus-network natural-history studies; PH and biologics registries on OMOP |
| Understanding the condition | Diagnostic delay and misdiagnosis | How long from first symptom to diagnosis, and what were patients labelled with before? | ATLAS cohorts, CohortDiagnostics, PhenotypeLibrary | Phenotype work in the OHDSI rare-disease workgroup |
| Treatment | Real-world treatment effects and comparisons | Does treatment A outperform B outside trials, and in which patients? | CohortMethod, EvidenceSynthesis | LEGEND-style comparative studies |
| Safety | Signal assessment in small populations | Is an adverse event more common than expected in our community? | SelfControlledCaseSeries, background rates | DARWIN EU background-incidence studies |
| Access | Evidence for regulators and HTA | Can we show benefit, unmet need and population size in the form decision-makers use? | Network studies with open code; HTA workgroup | DARWIN EU, NICE common-data-model work |
| Trials | Trial feasibility and recruitment | How many eligible patients exist, and where, for a trial in our condition? | Feasibility counts across OMOP sources | EHDEN Portal and sponsor feasibility queries |
| Registry quality | Data-quality improvement | Where is our registry incomplete or inconsistent? | DataQualityDashboard, Achilles | DQD on mapped registries |
| Governance | Consent, opt-out and EHDS positions | What should our community accept for secondary use, and on what terms? | Federated model as the reference; OHDSI governance workgroups | EHDS secondary-use consultations |
| Priorities | Patient-defined outcomes | Which outcomes should studies on our condition measure? | Phenotype and vocabulary workgroups | Patient-reported outcome concepts in the OHDSI vocabularies |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
| --- | --- | --- |
| Rare-disease scale | \~446 million people worldwide live with a rare disease; EU definition <5 in 10,000 | [NARSE goes OMOP, GMDS 2024](https://www.egms.de/static/en/meetings/gmds2024/24gmds172.shtml) |
| Patient-led registry on OMOP | Cure Mito Foundation mapped its Leigh syndrome global patient registry (patient-reported surveys) to OMOP CDM v5.4 | [Cure Mito OMOP poster](https://www.curemito.org/wp-content/uploads/2024/10/omop-poster.pdf) |
| National rare-disease registry on OMOP | NARSE (ERDRI common data set, 47 elements) mapped to OMOP; mapping public on GitHub | [GMDS 2024](https://www.egms.de/static/en/meetings/gmds2024/24gmds172.shtml) |
| Registries mapped with published methods | Three pulmonary-hypertension registries; five European biologics registries, 54,458 individuals, one script run in each country without sharing patient-level data | [BMC Med Res Methodol 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8565035); [ARD 2021](https://ard.bmj.com/content/80/Suppl_1/58.2) |
| Network scale | 544 data sources, 54 countries, 974M+ patient records; 4,800+ collaborators, 88 countries | [OHDSI 2026 kick-off](https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf) |
| Regulators on OMOP | DARWIN EU: \~40 partners, \~250M patients, \~110 studies; median 5.8 months | [EMA DARWIN EU](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu); [EMA 3rd RWD report](https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf) |
| EHDS | Secondary-use obligations from 26 March 2029 with patient opt-out | [HIQA data-holder guide](https://www.hiqa.ie/sites/default/files/2026-06/EHDS_What-I-need-to-know-as-a-health-data-holder.pdf) |
| Scale of evidence | LEGEND-HTN: 4.9M patients, 22,000 estimates; \~100× RCT evidence base | [Lancet 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620) |
| Time to evidence | Up to 90%+ shorter: 257-day surveyed average vs days–60 days | [OHDSI 2018 survey](https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf) |
| Data quality | \~4,000 automated checks | [DataQualityDashboard](https://github.com/OHDSI/DataQualityDashboard) |
| Open source | 100% of tools, vocabularies and methods, no licence | [github.com/OHDSI](https://github.com/OHDSI) |

Not quoted for lack of a primary source: the number of patient-organisation-owned registries now on OMOP, and the OHDSI rare-disease workgroup's current membership and study count. Both are worth confirming with the workgroup leads before the card is finalised.

## 8. Decisions, next steps and battle-card settings

**Decisions a patient organisation can take**

1. Create an OMOP copy of the registry under the organisation's own governance, with an academic or SME partner, and decide study participation case by case.
2. Join the OHDSI rare-disease (or relevant disease) workgroup and bring the community's outcome measures and priorities into the phenotype and vocabulary work.
3. Adopt the federated, aggregate-only model as the organisation's reference position on secondary use, and take it into consent, opt-out and EHDS consultations.

**Where to start / next steps for the battle card**

1. Join the OHDSI rare-disease workgroup and a community call
2. Profile the registry with WhiteRabbit, with an academic or SME partner
3. Map the registry to OMOP and run the data-quality checks
4. Join a first network study on the condition

**Settings for Battle Card 05**

- Title: Patient Organizations
- WHO: disease-specific patient organizations and umbrella bodies that represent people living with a condition, often running or co-owning a patient registry
- ROLE: executive director / board (decision, governance); registry or research lead (data, mapping, studies); advocacy / policy lead (consent, EHDS, regulator and HTA input)
- WHY: Rare and under-researched conditions get answers only when registries can be analysed together; OMOP makes that possible without moving patient data, and gives patients a seat where the evidence is defined.
- Pain/problem rows: (1) registry too small and isolated to answer the community's questions; (2) data requests from researchers and sponsors are slow, bilateral and opaque; (3) patients have no say in how their condition is defined and studied; (4) evidence arrives too late and in the wrong form for regulators and payers; (5) limited budget and skills, platform lock-in.
- Numbers to quote: 446M people with a rare disease, 974M+ records, \~110 DARWIN EU studies, 54,458 patients across five registries on OMOP, 2029 (EHDS opt-out), 100% open source.
- Value in numbers: up to 90%+ less time to evidence; \~100× larger cohorts; 22,000 estimates from one package.
