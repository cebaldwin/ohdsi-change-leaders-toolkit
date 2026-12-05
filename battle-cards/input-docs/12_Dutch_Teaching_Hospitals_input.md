# OHDSI for Dutch Teaching Hospitals: input document for OHDSI Battle Card 12

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. This is
the Dutch card for top-clinical teaching (STZ) and general hospitals. Card 08 covers the seven
UMCs and Card 03 is the European university-hospital version. All figures were checked on
3 Dec 2026 against the sources listed. Check them again before you use them outside the team.

## 1. Introduction

- **Audience:**
  - the boards of Dutch top-clinical teaching (STZ) hospitals and other general hospitals;
  - hospital groups and regional partnerships, such as Santeon and BeterKeten / HRDS;
  - the sector bodies STZ and NVZ.
- **Roles to approach:**
  - board member (decision, budget);
  - medical manager or head of quality (outcomes, indicators);
  - CIO, CMIO or head of data & research (EHR, EHDS).
- **Settings (agreed with Chris, 3 Dec 2026):**
  - lead angle balanced: outcome comparison, research without a university's size, EHDS
    readiness, and doing it together rather than alone;
  - first step: join a regional or group collaboration and map a first dataset together, and
    join OHDSI NL;
  - English, US spelling, Netherlands only.
- **How it differs from Card 08 (UMCs):**
  - Care quality and outcome comparison lead, not research income.
  - It assumes no in-house data team: the argument is "together, in a region or group".
  - Its proof is regional (HRDS, Santeon, VieCuri as an EHDEN data partner), not EU consortia.

## 2. What the board needs to know

- **One copy for every purpose.** Routine EHR data (mostly HiX or Epic) is mapped once to the
  OMOP Common Data Model. That copy then serves outcome comparison, research studies and EHDS
  data requests.
- **Data stays in the hospital.** Analyses run locally as a shared package; only aggregate
  results leave.
- **It does not have to be done alone.** Hospitals in a region or group can share a mapping (on
  the same EHR), a data steward and a governance model.
- **The tools are free.** They are open source. The costs are people and a one-time mapping.

## 3. Why now

- **STZ wants its hospitals connected.** STZ's data page says linking to national and
  international data infrastructures is "an enormous opportunity" for quality, safety and
  efficiency, and runs a network of chief data officers (stz.nl/data).
- **The first regional data space is being built.** In HRDS Zuidwest-Nederland, coordinated by
  Stichting BeterKeten, Albert Schweitzer, Erasmus MC, Maasstad and Franciscus Gasthuis &
  Vlietland are building the infrastructure first; Ikazia and IJsselland are to follow. A pilot
  with Health-RI and STZ put a shared data steward in place in January 2026. Next goals (Sept
  2026): a joint data-reuse contract and an HRDS access portal.
- **The EHDS sets a date.** The Dutch health data access body must be ready on 26 Mar 2029 for
  the EHDS secondary-use tasks (minister's letter to the Eerste Kamer, 29 Apr 2026).
- **Health-RI and OMOP.** Health-RI's International Advisory Board (June 2025) advised building
  the oncology data model on an existing model, "preferably OMOP". Health-RI has **not** adopted
  OMOP, so the card says "advised".
- **Outcome-based contracts already exist.** Santeon's seven hospitals agreed multi-year
  breast-cancer contracts with bundled prices and a quality bonus or discount (CZ and Menzis
  first, then a.s.r. and VRZ; press release Dec 2018).

## 4. Why engage (balanced)

| Strand | What it means |
|---|---|
| Care quality | Outcomes and variation compared across hospitals with one shared definition |
| Research | A partner role in multi-center, sponsor and EU studies without a university-size team |
| EHDS readiness | One secure secondary-use copy that can answer permit requests |
| Together | Mapping, data steward and governance shared in a region or group, so costs are shared |

**Cost and risk:** staff time for the first mapping and data-quality work; governance agreements
between hospitals take time (HRDS took from May 2024 to a data steward in Jan 2026).

## 5. What it takes

| Item | What is needed |
|---|---|
| Decision | A board sponsor and a data lead |
| People | A data engineer (own or shared) and a share of a data steward |
| Infrastructure | A secure environment for the OMOP copy (Broadsea or the hospital's DRE) |
| Timeline | A first dataset in months, not years, when the mapping is shared |
| Governance | A regional or group agreement on data reuse; local approval per study |
| Support | OHDSI NL node, EHDEN Academy (free), certified SMEs, peer hospitals |

**Not required:** a platform license; moving data out of the hospital; mapping the whole EHR at
once; a university-size research department.

## 6. Use cases

| Function | Use case | Typical question | OHDSI tools | Example |
|---|---|---|---|---|
| Quality | Outcome comparison in a group | How do complication and readmission rates differ per hospital? | Characterization, CohortDiagnostics, Strategus | Santeon compares results across its seven hospitals |
| Research | Multi-center & EU studies | How many eligible patients do we have, and can we join this study? | ATLAS, CohortDiagnostics, Strategus | DARWIN EU, EHDEN network studies |
| Compliance | EHDS & Health-RI data requests | Can we answer this permit request without a new extraction? | Broadsea, DataQualityDashboard, Strategus | EHDS secondary use from 2029 |
| Operations | Care pathways & medication use | How does medication use differ between hospitals in the region? | Achilles, Characterization, IncidencePrevalence | The STZ article names comparing medication use between hospitals as an HRDS use |

## 7. Proof points and numbers to quote

| Claim | Figure | Source |
|---|---|---|
| STZ hospitals | 27 top-clinical hospitals | https://www.stz.nl/ |
| STZ patients | 5.04M patients treated in 2025 | https://www.stz.nl/ |
| STZ share of complex care | 50% of highly complex care | https://www.stz.nl/ |
| STZ staff | 118,000 employees | https://www.stz.nl/ |
| STZ research | 25,000+ publications 2013–2022; 127 professors, 11 lectors | https://www.stz.nl/wetenschap/ |
| NVZ | more than 100 members | https://nvz-ziekenhuizen.nl/ |
| HRDS | six BeterKeten hospitals; first four build the infrastructure | https://beterketen.nl/health-research-data-space/governance ; https://hrds.nl/over-ons |
| HRDS pilot | 3 STZ hospitals + Erasmus MC; data steward since Jan 2026; with Health-RI and STZ | https://www.stz.nl/nieuws/data-delen-is-de-toekomst-niets-doen-is-geen-optie/ |
| HRDS and OMOP | data-steward vacancy asks for familiarity with "metadata, FAIR and OMOP" | https://beterketen.nl/vacature-datasteward-hrds |
| Santeon | seven top-clinical hospitals; outcome comparison is core to its approach | https://santeon.nl/ziekenhuizen/ ; https://santeon.nl/santeon-veranderaanpak/ |
| Santeon contract | breast-cancer bundled prices with quality bonus or discount; CZ, Menzis, a.s.r., VRZ (Dec 2018) | https://antoniusziekenhuis.nl/media/5719 |
| OHDSI NL in 2025 | 92 members, 8 data partners, 5 meetings, inventory of Dutch mappings | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf |
| Dutch EHDEN data partners | 10, including VieCuri Medisch Centrum, IKNL and NICE | https://ehden.eu/datapartners/ |
| EHDS NL | access body ready by 26 Mar 2029 | https://www.eerstekamer.nl/brief_in/20260518/stand_van_zaken_implementatie/f=/vmxndtqbuiy3.pdf |
| Health-RI advisory board | "preferably OMOP" for the oncology data model | https://www.health-ri.nl/sites/healthri/files/2025-09/Health-RI%20International%20Advisory%20Board%20Report%20June%202025.pdf |
| DARWIN EU | ~40 partners, ~250M patients, ~110 studies since 2022; coordinated by Erasmus MC | EMA DARWIN EU page |
| LEGEND-HTN | 9 databases, 4.9M patients, 22,000 estimates | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 |
| Time to evidence | 257-day surveyed average vs days–60 days | https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf |

**Could not verify (left off the card):**
- That HRDS uses OMOP as its data model, or that Erasmus MC maps the other HRDS hospitals'
  data to OMOP. Publicly, OMOP appears only in the data-steward vacancy; the rest comes from
  the OHDSI NL OKR 1 team (feedback sheet, 30 Nov 2026). The card therefore does not call HRDS an OMOP
  collaboration.
- That Santeon works on OMOP. It does not yet; renewed interest in 2026 comes from internal OKR
  notes only. The card cites Santeon only for outcome comparison and the 2018 contract.
- Isala trying OMOP mappings (internal note, "to confirm").
- That every BeterKeten hospital runs ChipSoft HiX (inferred per hospital, not confirmed).
- Whether VieCuri is an STZ member (the card calls it only "VieCuri (Venlo)").
- Current Santeon staff and patient figures (only a 2018 press release: 27,000+ staff, one in
  eight Dutch patients); STZ trainee numbers (only an undated folder: 28 hospitals, 2,100+ aios);
  NVZ member count beyond "more than 100".
- The euro cost of a hospital OMOP conversion.

## 8. Settings for OHDSI Battle Card 12

- **Title:** Dutch Teaching Hospitals
- **Constraints:** Netherlands; boards of STZ and general hospitals, hospital groups (Santeon,
  regional), STZ and NVZ; balanced: outcomes, research, EHDS, done together; first step: join a
  regional or group collaboration.
- **WHO:** boards of the 27 STZ hospitals and other general hospitals, their groups and regional
  partnerships, and STZ and NVZ.
- **ROLE:** board member (decision, budget); medical manager / head of quality (outcomes,
  indicators); CIO, CMIO or head of data & research (EHR, EHDS).
- **WHY:** Mapped once to OMOP and shared with peers, routine data compares outcomes, opens
  research and meets EHDS duties, at a cost no hospital carries alone.
- **The five problems in the table:**
  1. Comparing outcomes takes manual work (proof: Santeon contract; LEGEND-HTN)
  2. Research without a university's size (proof: VieCuri and 10 Dutch EHDEN partners; DARWIN EU)
  3. Too small to build it alone (proof: HRDS shared data space and data steward)
  4. EHDS duties reach every hospital (proof: access body 2029; Health-RI advisory board)
  5. Scarce skills, tight budgets (proof: OHDSI NL 92 members, mapping inventory)
- **Numbers to quote:** 27 · 5.04M · 50% · 92 · 10 · 2029
- **Value in numbers:** 90%+ · about 100× · 22,000
- **Next steps:**
  1. Name a board sponsor and a data lead
  2. Join the OHDSI NL node
  3. Join a regional or group collaboration
  4. Map a first dataset together
