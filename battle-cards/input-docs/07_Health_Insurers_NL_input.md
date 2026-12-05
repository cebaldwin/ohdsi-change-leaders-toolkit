# OHDSI for Dutch Health Insurers — input document for Battle Card 07

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. Figures
checked on 3 Dec 2026. Check them again before you use them outside the team.

## 1. Introduction

**Purpose.** This is the first OHDSI Battle Card tailored to the Netherlands. It is written in
English with US spelling, as the rest of the series is. It is for the people who buy care at
the four large Dutch health insurers: Zilveren Kruis (Achmea), VGZ, CZ and Menzis. Within them
it targets:

- the purchasing teams (zorginkoop),
- the medical-policy advisors,
- the data and analytics teams.

**Settings (Chris, 3 Dec 2026).**

- Audience: the big four insurers.
- Lead angle: value-based purchasing.
- First step: co-fund a pilot.

**How it differs from other cards.**

- **Card 01 (Data Partner)** asks an organization to convert its own data to OMOP.
- **This card** asks insurers to *use* OMOP-based outcome evidence from hospitals when they buy
  care, and to co-fund a first study.

Insurers have no card in the series yet. On the OKR 1 map, insurers are the sector with no
known OMOP activity.

## 2. What insurers need to know about OHDSI and OMOP

- **OMOP gives everyone the same data format.** It is a common data model that hospitals map
  their electronic health records into. A definition of a patient group or an outcome is then
  written once and runs the same way in every hospital.
- **OHDSI is the open community behind it.** It maintains the free, open-source tools.
- **Studies are federated.** The analysis code goes to each hospital and runs there. Only
  aggregate results come back, and patient-level data never leaves the hospital.
- **The analyses can be checked.** The code is open, so purchasers and hospitals can both see how
  each outcome is calculated.

## 3. Why now

- **Purchasing on outcomes is policy.** The IZA (Integraal Zorgakkoord, 2022) commits the sector
  to "appropriate care" (passende zorg) and outcome information that matters to patients.
- **The outcome sets are behind target.**
  - The national programme on outcome-based care has 33 outcome sets, which cover 33% of disease
    burden. The target was 50% by 2022.
  - The minister calls putting them to use "complex" (20 Aug 2025). Hospitals register data in
    different ways, and the data often can't be extracted from all their systems yet.
- **Hospital care is the largest cost.** It costs €33.3bn of basic insurance in 2026, out of
  €69.4bn gross.
- **The EHDS sets a deadline.** It makes secondary use of health data a legal duty. The Dutch
  access body must be ready by 26 Mar 2029, and full compliance follows in 2031.
- **Dutch OMOP capacity already exists.**
  - Erasmus MC coordinates DARWIN EU for the EMA.
  - Its IPCI GP database has been on OMOP since 2019.
  - Ten Dutch organizations are EHDEN data partners.
  - The BeterKeten hospitals around Rotterdam are building HRDS, a federated research data space.
  - Santeon is interested in OMOP again.

## 4. Why engage (value-based purchasing first)

- **Comparable outcomes for contracting.** The same outcome definitions run in every
  participating hospital.
- **Less registration burden.** Outcomes come from routine care data, not from extra manual
  registries.
- **Contracts that scale.** One study package per condition can be re-run every quarter.
- **Trust.** Data stays in the hospital, and the code is open to both sides.
- **EHDS-ready.** The same set-up answers access requests under the EHDS from 2029.
- **Cost and risk.**
  - No license fees.
  - The costs are the hospitals' mapping work (often already under way) and analyst time.
  - The main risk is data quality, which automated checks bring into view.

## 5. What it takes

| Item | What is needed |
| --- | --- |
| Decision | The head of purchasing or medical policy sponsors one pilot condition |
| People | A medical advisor and an analyst on the insurer's side. On the hospital side, OMOP teams that already exist (Erasmus MC, BeterKeten/HRDS) |
| Infrastructure | No insurer data or infrastructure is needed for the pilot |
| Timeline | Agree the outcomes and protocol, then run in hospitals already on OMOP, then review together |
| Governance | Each hospital decides per study and releases aggregate results only |
| Support | OHDSI NL node, EHDEN-certified SMEs, the open tools |

**Not required:** sharing claims data, building a central database, or buying a platform license.

## 6. Use cases

| Function | Use case | Typical question | OHDSI tools |
| --- | --- | --- | --- |
| Purchasing | Outcome benchmarking per condition | How do complication and readmission rates differ across contracted hospitals? | Characterization, Strategus |
| Medical policy | Appropriate care (passende zorg) | Where does actual treatment vary from guidelines? | treatment pathways, Characterization |
| Medical policy | Comparing treatments | Which treatment gives better outcomes for similar patients? | CohortMethod, EmpiricalCalibration |
| Data and analytics | Linking claims and clinical data (later) | Can claims and clinical data be studied in one model? | WhiteRabbit, Usagi, Athena vocabularies |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
| --- | --- | --- |
| Share of insured people held by the big four, 2026 | 84.7% of 17.8M | https://www.zorgwijzer.nl/faq/cijfers-zorgverzekering |
| Basic insurance spend on hospital care, 2026 | €33.3bn | https://www.rijksfinancien.nl/memorie-van-toelichting/2027/OWB/XVI |
| Outcome sets | 33 sets, 33% of disease burden (target was 50%) | https://zoek.officielebekendmakingen.nl/ah-tk-20242025-2872.pdf |
| Santeon outcome-linked contract (2018) | 7 hospitals; breast-cancer bundled price with a quality bonus or discount; CZ, Menzis, a.s.r. and VRZ | https://www.catharinaziekenhuis.nl/zorgverzekeraars-belonen-kwaliteit-borstkankerzorg-van-santeon-ziekenhuizen/ |
| IPCI on OMOP | 1.4M active patients (8.1% of NL) | https://ipci.nl/about/ |
| Dutch EHDEN data partners | 10 | https://ehden.eu/datapartners/ |
| DARWIN EU | about 40 partners, about 250M patients, about 110 studies | EMA DARWIN EU page |
| LEGEND-HTN | 4.9M patients, 9 databases, 22,000 estimates | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 |
| Knee replacement network study | 32,379 vs 250,377 patients, 5 databases | https://discovery.dundee.ac.uk/en/publications/opioid-use-postoperative-complications-and-implant-survival-after/ |
| German statutory insurance claims on OMOP | InGef: 7.8M active insured, OMOP CDM 5.4 | https://catalogues.ema.europa.eu/node/1137 |
| EHDS in the Netherlands | Access body ready by 26 Mar 2029 | https://www.eerstekamer.nl/brief_in/20260518/stand_van_zaken_implementatie/f=/vmxndtqbuiy3.pdf |

**Could not verify (left off the card):**

- Any Dutch insurer, Vektis or ZN involvement with OMOP. None was found, so this pilot would be
  the first.
- Vektis claims coverage figures.
- A Santeon outcome contract newer than 2018.
- Any published OMOP study that compares hospitals with each other.
- Korea HIRA figures (seen only in search results).
- Belgium's choice of OMOP for the EHDS (no official source).
- Dutch figures for registration burden (old and unverified).

## 8. Decisions, next steps and Settings for Battle Card 07

- **Title:** Dutch Health Insurers.
- **WHO:** the four large Dutch health insurers.
- **ROLE:**
  - head of hospital purchasing (contracts);
  - medical-policy advisor (quality and outcome criteria);
  - data and analytics lead (evidence, claims data).
- **WHY:** Outcome-based purchasing needs outcomes that can be compared across hospitals. OMOP
  delivers them from routine care data, without new registries or data leaving the hospital.
- **Pain rows:**
  1. Outcomes that can't be compared
  2. Registration burden
  3. Outcome contracts stay one-off
  4. Privacy and trust
  5. Claims show cost, not outcomes, and the EHDS is coming
- **Numbers to quote:** 84.7% · €33.3bn · 33 sets · 1.4M · 7.8M · 2029.
- **Value numbers:** 22,000 · about 100× · about 250M.
- **Steps:**
  1. Pick one condition and its outcome set
  2. Meet OHDSI NL and the Dutch OMOP hospitals
  3. Co-fund a federated outcomes pilot
  4. Review the results together and decide whether to scale
