# OHDSI for Dutch Health Research Funders: input document for OHDSI Battle Card 09

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. Figures
were checked on 3 Dec 2026 against the sources linked in section 7. Check them again before you
use them outside the team.

## 1. Introduction

- **Audience:** the Dutch public funders of health research, ZonMw and NWO. Health charities
  appear only where a source names them (KWF and the Hartstichting, as FAIR funders with ZonMw).
- **Settings (agreed, 3 Dec 2026):**
  - funders ZonMw and NWO;
  - lead angle: value for money and FAIR reuse, aligned with EHDS and Health-RI;
  - first step: make OMOP-ready data reuse an option or criterion in one call, with OHDSI NL as
    partner.
- **Language:** English, with US spelling (proper names such as the EHDEN Harmonisation Fund
  keep theirs).
- **How it differs from neighboring cards:**
  - Card 06 (Academic Research Institutions) speaks to grant *receivers*; this card speaks to
    the people who write the calls and set the criteria.
  - Card 08 (Dutch UMCs) asks a hospital to map its data; this card asks a funder to make that
    mapping, and its reuse, part of what a grant pays for.

## 2. What a funder needs to know about OHDSI and OMOP

- **OMOP is a shared data model.** A project that maps its data to OMOP stores it in the same
  structure and vocabularies as hundreds of other sources, so another team can run the same
  analysis without rebuilding the dataset.
- **OHDSI is the open community and toolset around it.** All tools are open source; there is
  no license fee. Costs are people and a one-time mapping.
- **Studies are federated.** Analysis code travels to the data; only aggregate results leave.
  This is how EMA's DARWIN EU works, and it fits Health-RI's federated approach.
- **For a funder, the point is reuse.** A mapped dataset and an open study package keep their
  value after the grant ends: the next project can reuse both.

## 3. Why now

- **Budgets are tightening.** NWO expects its budget to fall about 25%, from €1.6bn in 2025 to
  €1.2bn in 2031 (NWO, 10 Feb 2026). NWO still spent a record €1.3bn+ on research in 2025.
- **ZonMw funds at scale.** In 2025 ZonMw awarded €434,352,295 across 82 programs and 162
  rounds, 1,721 grants; 359 of them went to UMCs (ZonMw annual report 2025).
- **FAIR is already policy.** ZonMw requires a data management plan, treats FAIR as a relevance
  criterion, guides about 3% of the research budget to FAIR data management, and asks applicants
  about "reusing existing data and standards". NWO requires a DMP, deposit in a trusted
  repository, and allows data-management costs in the budget. Neither names a data model.
- **ZonMw is preparing for EHDS.** Its 2025 report says it follows Health-RI, EHDS and EOSC,
  works with Health~Holland, KWF and the Hartstichting in a FAIR funders group that responded
  to a TEHDAS consultation on EHDS, and ran a FAIR pilot in about 20 programs. Goed Gebruik
  Geneesmiddelen runs "Onderzoek met Bestaande Data" (research with existing data) rounds.
- **Health-RI and OMOP.** Health-RI has **not** adopted OMOP. Its International Advisory Board
  (June 2025) advised building the proposed oncology data model on an existing model,
  "preferably OMOP". The card says "advised", not "chose".
- **The Dutch community is there.** OHDSI NL had 92 members and 8 data partners in 2025 and ran
  an OMOP Cohort Day for the Netherlands Cohort Consortium; 10 Dutch organizations are EHDEN data
  partners.

## 4. Why engage

| Strand | What it means for a funder |
|---|---|
| Value for money | Data mapped once is reused by later grants; one study package runs on many sources |
| FAIR reuse | "Interoperable" and "reusable" become testable: a standard model, vocabularies and quality checks |
| EHDS & Health-RI | Funded data follow the federated, standard approach EU networks already use |
| Cost | Open-source tools; mapping fits within the ~3% FAIR budget ZonMw already guides to data management, or as a separate eligible cost |
| Risk | Low: an option or criterion in one call, not a policy change across the portfolio |

## 5. What it takes

- **Decision:** a program board agrees to pilot an OMOP-ready option in one call.
- **People:** a program manager and the open-science / FAIR lead, with OHDSI NL as partner.
- **Call text:** mapping to OMOP and a first federated network study named as eligible costs,
  or as an option that scores on reuse.
- **Support:** OHDSI NL members, EHDEN Academy training and certified SMEs for the mapping.
- **Timeline:** one call round; results reported through the program's usual progress reports.

**Not required:**
- making OMOP mandatory across all programs;
- a new data platform or license;
- moving data out of the institutions that hold it.

## 6. Use cases

| Function | Use case | Typical question | OHDSI method / tool | Example |
|---|---|---|---|---|
| Call design | OMOP-ready call module | What should a grant pay for so its data can be reused? | WhiteRabbit, Usagi, Strategus | EHDEN Harmonisation Fund: €15M, up to €100K per data partner for OMOP mapping |
| Portfolio | Reuse of funded cohorts | Can earlier cohorts be studied with routine care data? | WhiteRabbit, Usagi, Athena vocabularies | OHDSI NL OMOP Cohort Day for the Netherlands Cohort Consortium |
| Medicines (GGG) | Research with existing data | How are drugs used, and with what outcomes, across sources? | DrugUtilisation, CohortMethod, IncidencePrevalence | DARWIN EU: ~110 studies since 2022 |
| Open science | Checking FAIR outcomes | Are funded datasets findable and analyzable? | DataQualityDashboard, Achilles, EHDEN Portal | ZonMw FAIR pilot in about 20 programs (2025) |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
|---|---|---|
| ZonMw grants awarded in 2025 | €434,352,295; 1,721 grants; 82 programs; 359 grants to UMCs | ZonMw Jaarverslag 2025 (sent to the Eerste Kamer, Mar 2026): https://staten-generaal.nl/9370000/1/j9vvkfvj6b325az/vmvvg5fq4imx/f=/vmvvg5fi4wmw.pdf |
| ZonMw FAIR work and FAIR funders group (KWF, Hartstichting, Health~Holland; TEHDAS consultation on EHDS) | pilot in ~20 programs | same report, p.24 |
| ZonMw FAIR budget guideline | ~3% of research budget; asks about "reusing existing data and standards" | https://www.zonmw.nl/en/instructions-fair-data-management-grant-applicants |
| ZonMw FAIR as relevance criterion; DMP required | — | https://www.zonmw.nl/en/fair-data-policy |
| NWO budget | €1.6bn (2025) to €1.2bn (2031), about 25% | https://www.nwo.nl/en/news/nwo-budget-2026-investing-in-research-with-fewer-resources-until-2031 |
| NWO research spending 2025 | more than €1.3bn | https://www.nwo.nl/en/annual-report (used in this document only) |
| NWO data policy | DMP required; data-management costs eligible | https://www.nwo.nl/en/research-data-management |
| EHDEN Harmonisation Fund | €15M; max €100K per data partner; pays certified SMEs for OMOP mapping | https://www.ehden.eu/open-calls/harmonisation-fund/ |
| EHDEN data partners | 187 in 29 countries; 10 in the Netherlands | https://ehden.eu/datapartners/ |
| OHDSI NL 2025 | 92 members, 8 data partners, OMOP Cohort Day | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf (p.14) |
| Health-RI advisory board | "preferably OMOP" for the oncology data model | https://www.health-ri.nl/sites/healthri/files/2025-09/Health-RI%20International%20Advisory%20Board%20Report%20June%202025.pdf |
| DARWIN EU | ~40 data partners, ~250M patients, ~110 studies since 2022; OMOP | https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu |
| LEGEND-HTN | 9 databases, 4.9M patients, 22,000 estimates | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 (abstract checked via Europe PMC) |
| Time to evidence | 257-day surveyed average | https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf |

Also checked but left off the card: EHDEN's IHI factsheet (total cost €30.9M, IMI €14.1M,
98 funded data partners, 400M+ records harmonized); HDR UK's 2024 call (£250,000 for a
co-ordination center plus £300,000 for up to 7 "OMOP-ready" UK data partners), a useful
precedent of a public funder paying for OMOP readiness; Health-RI's Groeifonds funding
(the Feb 2023 Rijksoverheid page names €22M for Health-RI and a €47M health data
infrastructure).

**Could not verify (left off the card):**
- any ZonMw- or NWO-funded project that uses OMOP (none found in search; the ZonMw project
  database was not searched directly);
- how many ZonMw- or NWO-funded datasets are reused after the grant ends;
- NWO's share of spending on health research (the €1.3bn+ is all fields);
- the "~100× larger cohorts than RCTs" figure (3.2M vs 31K) from LEGEND-HTN: the full text was
  behind a captcha, so this card uses ~250M DARWIN EU patients instead;
- ZonMw's total 2024 budget (seen only in search snippets);
- KWF's own data or OMOP policy (not checked; KWF appears only as a FAIR funders partner named
  in the ZonMw report);
- whether the data-management budget suffices to pay for an OMOP mapping in a typical grant.

## 8. Settings for OHDSI Battle Card 09

- **Title:** Dutch Health Research Funders
- **WHO:** ZonMw (€434M awarded in 2025) and NWO, the public funders of Dutch health research,
  and the programs they run for VWS and others.
- **ROLE:**
  - Program manager (calls, criteria)
  - Program board / director (budget, priorities)
  - Open-science / FAIR lead (data policy, DMPs)
- **WHY:** Grants that map their data to OMOP leave data and analyses other teams can reuse, so
  each euro funds more research and fits EHDS and Health-RI.
- **The five problems in the table:**
  1. Each grant builds its own dataset
  2. FAIR on paper, not in practice
  3. Shrinking budgets, rising expectations
  4. Calls must fit EHDS and Health-RI
  5. Projects lack data skills
- **Numbers to quote:** €434M · −25% · ~3% · €100K · 92 · 10
- **Value in numbers:** 90%+ · 22,000 · ~250M
- **Next steps:**
  1. Meet OHDSI NL: program & FAIR leads
  2. Pick a program with reusable data
  3. Budget mapping & a federated study
  4. Pilot an OMOP-ready call with OHDSI NL (make OMOP-ready reuse an option or criterion in one
     call, e.g. funding mapping and a federated network study within a program)
