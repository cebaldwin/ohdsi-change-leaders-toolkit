# OHDSI for Dutch Government and EHDS Bodies — input document for Battle Card 15

Written 4 Dec 2026 for the OHDSI NL node (OKR 1). English, US spelling, Netherlands only.
Research base: a web research pass on 4 Dec 2026 (sources in section 7) and
`regional-map/regions/netherlands/research/OPEN-Q-FUNDERS-POLICY.md` (policy section).

## 1. Introduction

**Purpose.** A one-page pitch of OHDSI and the OMOP CDM to the Dutch public bodies that shape
secondary use of health data under the European Health Data Space (EHDS).

**Audience (clarifying question 1: policy and EHDS bodies).** The Ministry of Health (VWS, its EHDS
programme), the Gezondheidsdata-autoriteit (GDA, the new body that will be the Dutch Health Data
Access Body, HDAB), Zorginstituut Nederland, RIVM and NZa. Autoriteit Persoonsgegevens and IGJ
appear as stakeholders, not as the reader.

**How it differs from neighboring cards.** Card 04 (Regulators & National Authorities) leads with
medicines regulators (CBG-MEB, EMA). Card 10 (Dutch Health Infrastructure & Standards) speaks to
Health-RI, Nictiz, CBS and other infrastructure builders about a zib/FHIR-to-OMOP mapping. Card 15
speaks to the bodies that write the rules and run the access body: what they put in the Dutch EHDS
requirements, and what the GDA needs to answer requests.

**Lead angle (question 2: EHDS readiness).** OMOP as a ready, documented, comparable analysis
format for HDAB requests, dataset catalogs, quality labels and secure processing.

**First step (question 3: name OMOP in the EHDS plans).** Name OMOP as the analysis layer, next to
FHIR and openEHR, in the Dutch EHDS implementation and the GDA's requirements.

## 2. What this stakeholder needs to know about OHDSI and OMOP

- OMOP is an open common data model and vocabulary for analysis, not an exchange standard. It sits
  beside FHIR, openEHR and zibs; it does not replace them.
- Study code (open-source R packages) runs unchanged on any OMOP database, inside a secure
  processing environment or at the data holder (federated); only aggregate results leave.
- Automated profiling (Achilles) and quality checks (DataQualityDashboard) describe each database in
  a standard way.
- EMA's DARWIN EU runs entirely on OMOP: about 40 data partners, about 250M patients, about 110
  studies since 2022. Two Dutch partners: IPCI and IKNL.

## 3. Why now

- **EHDS dates.** Regulation (EU) 2025/327 entered into force on 26 Mar 2025. Member States notify
  their HDABs to the Commission by 26 Mar 2027; the secondary-use chapter applies from 26 Mar 2029.
- **The Dutch HDAB is being built now.** The 18 May 2026 Kamerbrief puts the HDAB and the digital
  health authority roles in one new body, the GDA; a kwartiermaker started on 1 Jun 2026; first EHDS
  tasks must work by Mar 2029. The first EHDS bill (Wet GIS) was consulted on from 28 May to 8 Jul 2026.
- **No analysis standard is named yet.** The Kamerbrief, the GDA launch news, the Wet GIS news and
  the landelijk dekkend netwerk letter name no FHIR, openEHR, OMOP or zib.
- **Catalog rules are fixed.** Implementing Regulation (EU) 2026/2098 sets the HealthDCAT-AP metadata
  for dataset descriptions (Art. 77), from 26 Mar 2029.

## 4. Why engage

**Faster, cheaper answers to requests.** A standard model lets the GDA reuse study code and data
preparation across requests instead of building a new extract each time. The HealthData@EU pilot's
EMA use case reported that a common data model accelerated the process.

**Catalog and quality label from standard reports.** Achilles and DataQualityDashboard outputs can
feed dataset descriptions (Art. 77) and the data quality and utility label (Art. 78).

**Comparable with other Member States.** National public bodies in France (Health Data Hub, SNDS),
Finland (THL, FinOMOP), Denmark (Danish Health Data Registries), Sweden (Läkemedelsverket), Spain
(AEMPS, BIFAP), Croatia and Lithuania are DARWIN EU data partners on OMOP.

**Policy evidence.** Zorginstituut's 2023 maturity model already names "ZIB and OMOP" for automatic
data exchange (level 4); RIVM's HAI NL surveillance builds its expert mapping into OMOP.

**Cost and risk.** Naming OMOP costs a policy decision and some GDA capacity; the conversions are
done by data holders. Risk: OMOP is one of several models; the card asks to name it *next to* FHIR
and openEHR, not instead of them.

## 5. What it takes

| Item | What is needed |
|---|---|
| Decision | Name OMOP as an accepted analysis layer in EHDS requirements and GDA guidance |
| People | An EHDS programme lead, a GDA architect, policy advisors at Zorginstituut / RIVM |
| Infrastructure | OMOP and HADES in the secure processing environment; no new licenses |
| Timeline | Requirements in 2027 (HDAB notification); working by Mar 2029 |
| Support | OHDSI NL (Dutch mappings, data partners), DARWIN EU coordination at Erasmus MC, EHDEN |

**Not required:** choosing OMOP over FHIR or openEHR, moving data centrally, or paying for software.

## 6. Use cases

| Function | Use case | Typical question | OHDSI method / tool |
|---|---|---|---|
| HDAB | Answer a data request | Can this study run on Dutch data, in the SPE? | ATLAS, Strategus |
| HDAB | Catalog and quality label | What is in each dataset, and how good is it? | Achilles, DataQualityDashboard |
| Policy | Expensive medicines | How are new expensive drugs used in practice? | DrugUtilisation, Characterization |
| Public health | Surveillance | How often do hospital infections occur, by hospital? | IncidencePrevalence |

## 7. Proof points and sources (read 4 Dec 2026)

| Claim | Source |
|---|---|
| GDA = HDAB + ADG; six HDAB tasks; no standards named | Kamerbrief 18 May 2026, https://www.tweedekamer.nl/kamerstukken/brieven_regering/detail?id=2026Z10128&did=2026D22763 |
| GDA kwartiermaker from 1 Jun 2026; first EHDS tasks by Mar 2029 | https://www.datavoorgezondheid.nl/actueel/nieuws/2026/05/28/introductie-gezondheidsdata-autoriteit-markeert-nieuwe-fase-in-digitale-zorgtransformatie |
| Health-RI: sector converging on openEHR, OMOP, FHIR; HealthDCAT-AP catalog | https://health-ri.github.io/data-station-specification/en/informatie/syntactisch |
| Nictiz EHDS day: mapping to standards such as OMOP or HL7 FHIR | https://www.nictiz.nl/document/algemeen-verslag-ehds-dag-17-juni-2026pdf |
| EHDS dates (2025, 2027, 2029), Art. 77/78 | Regulation (EU) 2025/327, https://eur-lex.europa.eu/eli/reg/2025/327/oj (article text read via the streamlex.eu mirror) |
| HealthDCAT-AP metadata from 26 Mar 2029 | Implementing Regulation (EU) 2026/2098, https://eur-lex.europa.eu/eli/reg_impl/2026/2098/oj |
| HealthData@EU pilot: common data model accelerated the process | EMA presentation, 4 Dec 2023 |
| DARWIN EU ~40 partners, ~250M patients, ~110 studies | EMA DARWIN EU page |
| DARWIN EU partners incl. national public bodies; 2 Dutch | EMA list EMA/136956/2026 (16 Jun 2026) |
| Zorginstituut maturity model: "ZIB en OMOP" at level 4 | Zorginstituut, 17 Apr 2023 |
| RIVM HAI NL mapping integrated in OMOP | https://www.rivm.nl/infectieziektebestrijding/surveillance/federatieve-geautomatiseerde-surveillance |
| 10 Dutch EHDEN data partners | https://ehden.eu/datapartners/ |
| Health Data Hub converted SNDS data to OMOP | HDH fact sheet, Mar 2025 |

**Not verified, left off the card:** Belgium "chose OMOP for secondary use" (community webinar
report only); Estonia's OMOP law proposal (undated node page); any OMOP role for Findata or German
FDZ; DARWIN EU "280M patients" (snippet only); the TEHDAS2 joint statement (PDF not readable).

## 8. Settings for Battle Card 15

**Title:** Dutch Government & EHDS Bodies

**Pain rows:** (1) Dutch EHDS plans name no analysis standard; (2) the GDA must answer requests from
2029; (3) catalogs and quality labels must be filled; (4) results must combine across Member States;
(5) policy questions need comparable evidence.

**Value numbers:** ~250M patients and ~110 studies in DARWIN EU; 7+ national public bodies on OMOP.

**Numbers to quote:** 2027 (HDABs notified), 2029 (secondary use applies), 0 standards in the Kamerbrief,
40 DARWIN EU partners, 2 Dutch DARWIN EU partners, 10 Dutch EHDEN data partners.

**Steps:** Name OMOP in the Dutch EHDS plans · Meet OHDSI NL and Dutch data holders · Pilot catalog
entries from OMOP reports · Run one policy question as a federated study.
