# OHDSI for Dutch Primary Care Data Holders — input document for Battle Card 14

Written 4 Dec 2026 for the OHDSI NL node (OKR 1). English, US spelling, Netherlands only.
Research base: `regional-map/regions/netherlands/research/PRIMARY-CARE-NL.md` (public sources, read 4 Dec 2026) and
`regional-map/regions/netherlands/research/DARWIN-EU.md`.

## 1. Introduction

**Purpose.** A one-page pitch of OHDSI and the OMOP CDM to the organizations that hold Dutch GP
(huisarts) data. The OMOP Landscape NL map calls primary care "the clearest gap": IPCI (Erasmus MC)
is the only Dutch GP database in OMOP.

**Audience (clarifying question 1: all GP data holders).** Nivel (Nivel Zorgregistraties Eerste Lijn),
PHARMO Institute (GP database inside the PHARMO Data Network), STIZON (trusted third party that
extracts GP, pharmacy and lab data, for ELAN among others) and the academic GP networks: ELAN (LUMC),
JHN (UMC Utrecht), AHON (UMCG), ANHA (Amsterdam UMC), FaMe-Net (Radboudumc), RNH (Maastricht). The
LHV, NHG and InEen appear as governance stakeholders, not as the reader. IPCI is the Dutch reference
case, not a target.

**How it differs from neighboring cards.** Card 01 (Data Partner) is the generic EHDEN pitch to any
data holder. Card 06 (Academic Research Institutions) targets institutes as researchers. Card 11 (EHR
Vendors) targets PharmaPartners and the other system suppliers. Card 14 speaks to GP data holders and
their GP-led governance, and leads with what is specific to Dutch primary care: ICPC-1 coding, many
holders of the same records, and GP control.

**Lead angle (question 2: balanced).** Three strands with equal weight: European studies (DARWIN EU,
OHDSI networks), shared Dutch mappings (ICPC-1), EHDS readiness.

**First step (question 3: pilot with one holder).** One holder maps a sample of its GP data to OMOP
with the shared ICPC-1 mapping and OHDSI NL support, then runs data-quality checks.

## 2. What this stakeholder needs to know about OHDSI and OMOP

- The OMOP Common Data Model is a shared table structure and vocabulary for health records. A holder
  converts its data once (ETL) and keeps it in-house; studies then run as the same code at every site.
- Analyses are federated: a study package runs locally and only aggregate results leave the holder.
  GP data never has to move to a central database.
- Source codes (ICPC-1, ATC, NHG tables) are kept next to the standard concepts, so nothing is lost.
- The tools are open source (WhiteRabbit, Usagi, DataQualityDashboard, Achilles, ATLAS, HADES).
- OHDSI NL is the Dutch node: about 92 members and 8 data partners in 2025, with a 2026 goal to
  support mapping in the Netherlands (OHDSI NL 2025 overview).

## 3. Why now

- **EHDS.** Secondary-use duties for data holders, including EHR data, apply from 26 Mar 2029
  (Bird & Bird summary of the EHDS regulation).
- **DARWIN EU.** EMA's network runs entirely on OMOP. Onboarding is closed; EMA and the Coordination
  Centre will communicate about new onboarding in 2027 (darwin-eu.org, How to join).
- **PHARMO is converting.** Its network, including GP data for 3.2M residents, is in ConcePTION CDM
  and an OMOP v5.4 conversion is in progress (HMA-EMA catalogue, updated 19 Dec 2025).
- **The OHDSI NL ICPC-1 mapping exists** (OKR 3), so the hardest vocabulary step does not start from zero.

## 4. Why engage

**European studies.** IPCI's catalogue entry lists about 50 DARWIN EU studies; Dutch GP data from
other holders is absent from European regulatory studies today. A second Dutch GP source would add
coverage and lets holders answer EMA and pharma questions without bespoke extracts.

**Shared Dutch mappings.** ICPC is not in the OHDSI Standardized Vocabularies (no ICPC folder in
OHDSI/Vocabulary-v5.0). ICPC codes are broad and map one-to-many to SNOMED. Mapping once, together,
saves each holder the work and makes results comparable across holders.

**EHDS readiness.** An OMOP copy with a catalog entry and published quality reports is a documented
analysis dataset that can answer access-body requests.

**Cost and risk.** An ETL and mapping effort (people, months), local infrastructure (a database
server, R), and governance approval from the GP steering committee. Risk: ICPC one-to-many mapping
loses precision unless free text or episode data are used; the shared mapping must be maintained.

## 5. What it takes

| Item | What is needed |
|---|---|
| Decision | Board or steering committee approval for a pilot on one dataset |
| People | A data engineer (ETL), a GP or domain expert (mapping review), a project lead |
| Infrastructure | A local database server (PostgreSQL or similar) and R; no data leaves the holder |
| Timeline | Months for a pilot sample; IPCI and SIDIAP show full conversions are feasible |
| Governance | Existing GP steering committee and per-study approval stay as they are |
| Support | OHDSI NL mapping group, shared ICPC-1 mapping, EHDEN Academy training |

**Not required:** moving data to a central database, giving up GP control, replacing ICPC in the HIS,
or paying for software licenses.

## 6. Use cases

| Function | Use case | Typical question | OHDSI method / tool | Example |
|---|---|---|---|---|
| Drug safety | Medicine use and outcomes in primary care | Who starts a new drug, and what follows? | DrugUtilisation, CohortMethod | IPCI in DARWIN EU studies |
| Epidemiology | Incidence and prevalence | How common is a condition by age and year? | IncidencePrevalence | DARWIN EU standard analyses |
| Care pathways | GP to hospital pathways | What happens after referral? | Characterization, treatment pathways | PHARMO links GP and hospital data |
| Quality of care | Chronic care across practices | Is diabetes care consistent across regions? | ATLAS, CohortDiagnostics, PhenotypeLibrary | Network studies on shared cohorts |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
|---|---|---|
| IPCI in OMOP since 2019; GPs can withdraw data per study | — | IPCI cohort profile, IJE 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9749682 |
| IPCI in DARWIN EU studies | about 50 (count of the catalogue list) | HMA-EMA catalogue, IPCI: https://catalogues.ema.europa.eu/node/994 |
| SIDIAP (Catalonia GP data) in OMOP | 5.9M people in an OMOP cohort | Clin Epidemiol 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505380 |
| ICPC not in OHDSI vocabularies | 0 ICPC folders | https://github.com/OHDSI/Vocabulary-v5.0 |
| PHARMO GP data | 3.2M residents (~20% of NL); OMOP 5.4 in progress | https://catalogues.ema.europa.eu/node/997 |
| Nivel GP data | 394 practices, 1,761,608 persons (2025) | https://www.nivel.nl/sites/default/files/bestanden/13477.pdf |
| AHON (UMCG) | nearly 680,000 patients, 101 practices | https://www.umcg.nl/-/ahon/database/information-for-researchers |
| GP data available under conditions, no extra burden | LHV, InEen, NHG position | https://lhv.nl/wp-content/uploads/2024/10/LHV-Uitgangspunten-Digitalisering-huisartsenzorg.pdf |
| DARWIN EU new onboarding | 2027 | https://www.darwin-eu.org/index.php/data/how-to-join-the-network |
| EHDS secondary use | 26 Mar 2029 | https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know |
| OHDSI NL | 92 members, 8 data partners (2025) | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf |
| LEGEND-HTN | 22,000 estimates from one package | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 |

**Not verified, left off the card:** the size and status of ANHA, FaMe-Net and RNH; the data model the
Intercity networks share; STIZON's OMOP output from its EHDEN work; whether the OHDSI NL ICPC-1
mapping is public (it is not in a public OHDSI-NL GitHub repository); how many parties use the shared
ICPC-1 mapping (only from the 1 Dec 2026 meeting); Dutch GP information-system market shares.

## 8. Decisions, next steps, and Settings for Battle Card 14

**Title:** Dutch Primary Care Data Holders

**WHO:** Holders of Dutch GP data: Nivel, PHARMO, STIZON and the academic GP networks (ELAN, JHN,
AHON, ANHA, FaMe-Net). IPCI is already in OMOP.

**ROLE:** Data or research director (data strategy, access); data engineer (data model, ICPC coding);
GP steering committee chair (governance, approvals).

**WHY:** One shared OMOP route lets Dutch GP data join European studies, without each holder mapping
ICPC alone and with governance staying with the GPs.

**Pain rows:** (1) every holder has its own data model; (2) ICPC-1 is not in the OHDSI vocabularies;
(3) GP data stays under GP control; (4) Dutch GP data is missing from European studies;
(5) EHDS opens GP records for secondary use.

**Value numbers:** ~50 DARWIN EU studies with IPCI; 5.9M people from SIDIAP in OMOP; 22,000 estimates.

**Numbers to quote:** 3.2M (PHARMO), 1.76M (Nivel), 680K (AHON), 0 ICPC vocabularies, 2029 (EHDS),
100% open source.

**Steps:** Join OHDSI NL and its mapping work · Pick one dataset and scan it · Map a sample with the
shared ICPC-1 map · Run quality checks and a first study.
