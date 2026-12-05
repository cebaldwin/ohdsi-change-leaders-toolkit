# OHDSI for Dutch OMOP Service Providers: input document for OHDSI Battle Card 13

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. Figures
were checked on 3 Dec 2026 against the sources linked below. Check them again before you use them
outside the team.

## 1. Introduction

- **Audience:** companies that deliver OMOP services in the Netherlands (ETL and vocabulary
  mapping, hosting, training, consulting). On the OKR 1 landscape map: The Hyve, KPMG, Cradeq,
  Odysseus Data Services / EPAM and HLDR.
- **Settings (agreed, 3 Dec 2026):**
  - they already know OMOP, so this is a **partnership** pitch, not an adoption pitch;
  - lead angle: grow the Dutch market together (shared Dutch vocabulary mappings, reusable ETLs
    for common Dutch EHRs, EHDEN certified-SME status, joint network studies, OHDSI Battle Cards
    for their customers' business cases);
  - first step: join OHDSI NL and a working group, and contribute one Dutch vocabulary mapping
    or ETL component as open source.
- **Strictly vendor-neutral.** The card names no provider and ranks none. The only company named
  on the card is ChipSoft, as an EHR vendor, in a market figure.
- **Language:** English, US spelling.
- **How it differs from other cards:** cards 07, 08 and 12 ask data holders to adopt OMOP; this
  card asks the companies that do the conversions to build shared Dutch parts in the open, so
  that conversions get cheaper and more data holders adopt.

## 2. What service providers need to know (beyond OMOP itself)

- **The Dutch gap is drugs, not diagnoses.**
  - OHDSI's vocabulary build (github.com/OHDSI/Vocabulary-v5.0, the code behind Athena) has
    national drug vocabularies for Belgium (GGR), France (BDPM), Germany (GRR) and the UK (dm+d),
    and none for the Netherlands. A GitHub code search found no public G-Standaard-to-OMOP
    mapping.
  - Diagnoses are easier: the DHD diagnosis thesaurus, used by nearly all Dutch hospitals by
    Q1 2025, is already mapped to SNOMED CT by DHD with Nictiz (SNOMED International case page).
    SNOMED CT is a standard vocabulary in OMOP, so the DHD-to-SNOMED link can be reused in ETLs.
- **The EHR market is concentrated.** M&I/Partners (Jan 2024) counts 54 hospitals working with
  ChipSoft (HiX) and describes the Dutch hospital EHR market as three vendors: ChipSoft, Epic and
  Nexus. Reusable ETL components for a few systems would therefore cover most hospitals.
- **OHDSI NL already works on mapping.** In 2025 the node made an inventory of mappings by Dutch
  data holders; its 2026 OKR 3 is "Support mapping in NL" (OHDSI Europe national node overview
  2025).

## 3. Why now

- **EHDS.** Secondary-use duties for health data holders apply from 26 March 2029; requests for
  some data categories from 26 March 2031 (Bird & Bird summary). The Dutch EHDS access body must
  be ready by 26 Mar 2029 (agreed fact for this card).
- **Health-RI has not adopted OMOP.** Its International Advisory Board (June 2025) advised the
  oncology data model to start "with an existing data model (preferably OMOP)". This is advice,
  not a decision; the card says so.
- **The Dutch community is growing:** OHDSI NL had 92 members and 8 data partners in 2025; 10
  Dutch organizations are EHDEN data partners (of 187 in 29 countries).
- **The European network runs on OMOP:** DARWIN EU has ~40 data partners, ~250M patients and
  ~110 studies delivered (EMA, 2026), coordinated by Erasmus MC.

## 4. Why engage (lead angle: grow the Dutch market together)

| Strand | What it means for a provider |
|---|---|
| Shared vocabularies | No more paid re-mapping of G-Standaard per project; effort moves to quality and support |
| Reusable ETLs | HiX and Epic projects start from a tested base; shorter, cheaper conversions win more customers |
| Certification | EHDEN certified-SME status is independent evidence of competence in bids |
| Network studies | Customers see a return on conversion when their data join studies, which drives the next order |
| Business cases | Neutral OHDSI Battle Cards help customers' boards decide faster |

Cost and risk: staff time for open-source work; shared components help competitors too. The
argument is that a larger Dutch market outweighs that, and providers compete on delivery,
support and hosting.

## 5. What it takes

- **People:** one engineer's time for a first contribution; a practice lead as sponsor.
- **Community:** OHDSI NL membership (free) and an OHDSI working group (e.g. vocabulary).
- **Contribution:** one Dutch mapping or ETL component, published under an open license on
  GitHub.
- **Not required:** giving away customer-specific code or data; exclusivity; any fee.

## 6. Use cases

| Function | Use case | Typical question | OHDSI tools | Example |
|---|---|---|---|---|
| Vocabulary | Open Dutch drug mapping | How do G-Standaard codes map to RxNorm / RxNorm Extension? | Usagi, Athena, vocabulary workgroup | Other national vocabularies in the OHDSI build (GGR, BDPM, GRR) |
| ETL | Reusable HiX and Epic modules | Which parts of a HiX ETL are the same in every hospital? | WhiteRabbit, Rabbit-in-a-Hat, DataQualityDashboard | DHD-to-SNOMED link reused |
| Studies | Joint network studies | Which customers' sources can join the next Dutch study? | Strategus, CohortDiagnostics, ATLAS | DARWIN EU, OHDSI NL studies |
| Sales | Customer business cases | Why OMOP, why now, who else? | Achilles, Ares, DataQualityDashboard | OHDSI Battle Cards 07, 08, 12 |

## 7. Proof points and numbers to quote

| Claim | Figure | Source (opened and checked 3 Dec 2026) |
|---|---|---|
| EHDEN certified SMEs | 66 in the SME catalog, 22 countries; 3 in the Netherlands (Science & Technology Corporation, SmartMed B.V., The Hyve) | https://www.ehden.eu/business-directory/ (counted from the page) |
| The Hyve in EHDEN | Utrecht; consortium member, led the WP4 infrastructure work package, trained SMEs applying to EHDEN calls | https://www.ehden.eu/business-directory/2818/the-hyve/ |
| Odysseus Data Services in EHDEN | listed as a certified SME with country Czechia | https://www.ehden.eu/business-directory/ |
| EHDEN data partners | 187 in 29 countries; 10 in the Netherlands | https://ehden.eu/datapartners/ |
| OHDSI NL 2025 | 92 members, 8 data partners; inventory of Dutch mappings; 2026 OKR 3 "Support mapping in NL" | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf (p. 14) |
| National drug vocabularies | BE (GGR), FR (BDPM), DE (GRR), UK (dm+d); none for NL | https://github.com/OHDSI/Vocabulary-v5.0 |
| DHD diagnosis thesaurus | nearly all hospitals use it by Q1 2025; mapped to SNOMED CT | https://www.snomed.org/snomed-in-action/dhd |
| Dutch hospital EHRs | 54 hospitals with ChipSoft; three vendors (ChipSoft, Epic, Nexus) | https://www.dutchitchannel.nl/news/419338/epd-marktinventarisatie-ziekenhuizen-2024-consolidatie-epd-markt-zet-door (M&I/Partners, 19 Jan 2024) |
| Health-RI advisory board | "preferably OMOP" for the oncology model, June 2025; not adopted | https://www.health-ri.nl/sites/healthri/files/2025-09/Health-RI%20International%20Advisory%20Board%20Report%20June%202025.pdf (p. 11) |
| EHDS | data-holder duties from 26 Mar 2029; some categories 26 Mar 2031 | https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know |
| DARWIN EU | ~40 partners, ~250M patients, ~110 studies; OMOP; Erasmus MC coordinates | EMA DARWIN EU page |
| LEGEND-HTN | 9 databases, 4.9M patients, 22,000 calibrated hazard ratios | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 (abstract checked via Europe PMC) |

**Could not verify (left off the card):**
- OMOP work by KPMG, Cradeq and HLDR in the Netherlands: no public source found (web search).
- EPAM's acquisition of Odysseus Data Services (announced June 2024): seen only in search
  snippets; the EPAM press release returned 403.
- A Dutch EHR market share split (e.g. ChipSoft ~71%, Epic 14%, Nexus 11%): snippet only, and
  M&I/Partners and Consultancy.nl give conflicting totals (95% vs 97%).
- Whether a G-Standaard-to-RxNorm mapping exists privately (e.g. inside IPCI): not public.
- The series' standard value figures "up to 90%+ less time to evidence" and "~100× larger
  cohorts (3.2M vs 31K)": the 2018 OHDSI talk gives the 257-day average but not the comparison,
  and the Lancet full text could not be opened, so these tiles were replaced with checked
  figures (~250M, 4.9M, 22,000).
- Number of EHDEN SMEs that are still active, and certification years (the field is empty).

## 8. Settings for OHDSI Battle Card 13

- **Title:** Dutch OMOP Service Providers
- **WHO:** companies that deliver OMOP services in the Netherlands.
- **ROLE:** managing director / practice lead (strategy, partnerships); lead OMOP/ETL engineer
  (mappings, ETL code); business development lead (customers, bids).
- **WHY:** shared Dutch building blocks make every conversion cheaper and faster, so more Dutch
  data holders say yes and every provider sells more.
- **The five problems in the table:**
  1. Dutch drug codes are mapped again in every project
  2. Every hospital ETL starts from zero
  3. Customers stall before the business case
  4. Customers ask for proof of OMOP competence
  5. Few Dutch sources in network studies
- **Numbers to quote:** 66 (3 Dutch) · 0 · 54 · 92 · 10 · 2029
- **Value in numbers:** ~250M · 4.9M · 22,000
- **Next steps:**
  1. Join OHDSI NL and a working group
  2. Pick one Dutch mapping or ETL component
  3. Publish it as open source
  4. Bring a customer into a network study
