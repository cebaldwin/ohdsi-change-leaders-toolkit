# OHDSI for Dutch Health Data Infrastructure & Standards: input document for OHDSI Battle Card 10

Written 3 Dec 2026 by Claude (Opus 5.5) for Chris Baldwin and the OHDSI NL OKR 1 team. Figures
were checked on 3 Dec 2026 in the sources linked below. Check them again before you use them
outside the team.

## 1. Introduction

- **Audience:** the Dutch national bodies that build the health-data infrastructure and its
  standards: Health-RI, Nictiz, CBS, ZorgTTP, BBMRI-NL, DTL, CIBG and CumuluZ.
- **Roles to approach:**
  - director or programme lead (strategy, funding);
  - standards or interoperability architect (zib, FHIR, SNOMED);
  - data-access or secure-processing lead (permits, secure processing environments).
- **Settings (agreed with Chris, 3 Dec 2026):**
  - lead angle: EHDS interoperability. OMOP is the analysis layer that complements the care
    standards (zib, FHIR, SNOMED) instead of competing with them. Federated analysis fits secure
    processing environments and the coming health data access body;
  - first step: a joint zib/FHIR-to-OMOP mapping pilot with OHDSI NL, for example at a Nictiz
    plugathon;
  - English, US spelling, Netherlands only.
- **How it differs from other cards:**
  - Card 04 (Regulators & National Authorities) is about medicines regulators that use or accept
    OMOP evidence.
  - Card 08 (Dutch UMCs) asks data holders to map their own data.
  - This card asks the bodies that set the national standards and run the access chain to
    position OMOP next to zib and FHIR, and to map once, nationally, together with OHDSI NL.

## 2. What these bodies need to know about OHDSI and OMOP

- **Different jobs, different standards.** zibs and FHIR describe and exchange data for care
  (primary use). OMOP is a common data model for analysis (secondary use). One does not replace
  the other: data is captured and exchanged in zib/FHIR, then mapped once to OMOP for research.
- **The mapping already has an international guide.** HL7's FHIR-to-OMOP Implementation Guide
  (v1.0.0, informative, targets OMOP CDM 5.4) gives community-consensus mappings from FHIR to
  OMOP. A Dutch zib/FHIR mapping can build on it.
- **SNOMED stays.** OMOP's standardized vocabularies use international terminologies such as
  SNOMED as standard concepts, so Dutch SNOMED coding carries over.
- **Federated by design.** OHDSI studies ship code to the data and return aggregate results
  only. The same package runs inside a secure processing environment (SPE) or in federated
  nodes at data holders.
- **Open source.** The tools are free; the costs are people and the mapping work.

## 3. Why now

- **The Dutch access body has a date.** The minister of VWS will put the EHDS access body (HDAB)
  and digital-health authority (ADG) tasks in one new independent body, the
  Gezondheidsdata-autoriteit (GDA). It must be ready on 26 March 2029 for the EHDS tasks of
  application phase 2 (Eerste Kamer letter, 18 May 2026).
- **The EHDS sets the rules but not the analysis format.** OHDSI Europe (Rijnbeek, March 2026)
  notes that the EHDS ensures legal interoperability but does not specify technical standards,
  so member states might implement incompatible data models. It describes two operating
  models, upload into an SPE and federated analysis, and says both need interoperable data and
  tools.
- **Health-RI is building the national infrastructure.** It has €69M from the Nationaal
  Groeifonds (€22M in the first round plus €47M in 2023).
  - Its International Advisory Board (June 2025) advised Health-RI to consider hosting a
    national SPE, and to weigh federated options against some centralization.
  - For the proposed oncology data model, the board advised starting from an existing model,
    "preferably OMOP", and pointed to the OHDSI Oncology working group.
  - Health-RI has **not** adopted OMOP. The card says "advised", never "chose".
- **zibs are being redesigned for reuse.** Nictiz's zib transition advice (Oct 2024) says zibs
  2.0 must cover both primary and secondary use. The zibs 2024 publication (23 Apr 2025) holds
  123 building blocks.
- **Nictiz already runs hands-on test events.** The plugathon of 5–7 November 2025 (VWS, IHE
  Nederland, HL7 Nederland, Nictiz) brought 50 participants from 23 vendors together to test
  FHIR implementation guides and IHE profiles for the EHDS. The organizers see it as a
  recurring format. A mapping track there is a natural first step.
- **The Dutch OMOP community exists.** OHDSI NL had 92 members and 8 data partners in 2025 and
  keeps an inventory of mappings by Dutch data holders. Ten Dutch organizations are EHDEN data
  partners. DARWIN EU, whose data partners all map to OMOP, is coordinated from Erasmus MC.

## 4. Why engage (EHDS interoperability first)

| Strand | What it means |
|---|---|
| EHDS interoperability | A shared analysis layer so Dutch data can join multi-country studies under permits |
| Complementary standards | zib/FHIR/SNOMED for care; OMOP for analysis; one published mapping between them |
| Secure processing | Standard, quality-checked data and packaged analyses for SPEs and federated nodes |
| Cost | One national mapping maintained openly, not one per data holder; no license fees |
| Risk | Mapping gaps (Dutch-specific concepts) and governance; the pilot makes them visible early |

## 5. What it takes

| Item | What is needed |
|---|---|
| Decision | A programme lead sponsors a joint zib/FHIR-to-OMOP mapping pilot |
| People | A standards architect (Nictiz side), a mapping expert (OHDSI NL), a data-access lead |
| Scope | A first set of zibs (for example patient, problem, medication, lab result) via FHIR to OMOP |
| Infrastructure | Test data or synthetic data; open tools (WhiteRabbit, Usagi, DataQualityDashboard) |
| Venue | A Nictiz plugathon or an OHDSI NL working session |
| Output | An openly published mapping, test results and a list of gaps |

**Not required:** adopting OMOP as a national standard, changing zibs, moving data, or a license.

## 6. Use cases

| Function | Use case | Typical question | OHDSI tools |
|---|---|---|---|
| Standards | zib/FHIR-to-OMOP mapping | How do zib concepts land in OMOP tables and vocabularies? | WhiteRabbit, Rabbit-in-a-Hat, Usagi |
| Secure processing | Permit-ready data in SPEs | Is this dataset fit for use, and how do we describe it? | Broadsea, DataQualityDashboard, Achilles |
| Data access | Federated studies across Dutch holders | Can one package run at each holder, returning aggregates only? | Strategus, CohortDiagnostics, ATLAS |
| International | Cross-border EHDS requests | Can Dutch data join a multi-country study without re-mapping? | OHDSI Europe, Strategus, HMA-EMA catalogue |

## 7. Proof points and numbers to quote

| Claim | Figure | Source (opened 3 Dec 2026) |
|---|---|---|
| zibs 2024 publication | 123 building blocks; published 23 Apr 2025 | https://www.zibs.nl/images/archive/e/ec/20250528085605%21Publicatieversie_2024_-_Zorginformatiebouwstenen.pdf |
| zibs 2.0 for primary and secondary use | Nictiz advice, Oct 2024 | https://nationalebibliotheek.nictiz.nl/assets/uploads/2024/10/Architectuur-advies-zib-transitie_verder-met-zibs-de-toekomst-van-zibs-in-databeschikbaarheid_versie-1.0-ter-consultatie_okt-2024.pdf |
| HL7 FHIR-to-OMOP IG | v1.0.0, informative, OMOP CDM 5.4 | https://hl7.org/fhir/uv/omop/INFORMATIVE1/en/ |
| Dutch access body (GDA) | ready 26 Mar 2029; HDAB and ADG in one new body | https://www.eerstekamer.nl/brief_in/20260518/stand_van_zaken_implementatie/f=/vmxndtqbuiy3.pdf |
| Health-RI advisory board | national SPE; "preferably OMOP" for oncology | https://www.health-ri.nl/sites/healthri/files/2025-09/Health-RI%20International%20Advisory%20Board%20Report%20June%202025.pdf |
| Health-RI Groeifonds funding | €69M (€22M + €47M) | https://www.rijksoverheid.nl/actueel/nieuws/2023/02/24/kabinet-trekt-definitief-397-miljoen-euro-uit-voor-vijf-nationaal-groeifondsprojecten |
| OHDSI NL in 2025 | 92 members, 8 data partners; mapping inventory | https://www.ohdsi-europe.org/assets/shared/OHDSI%20Europe%20NN%20overview%202025.pdf |
| Dutch EHDEN data partners | 10 (of 187 in 29 countries) | https://ehden.eu/datapartners/ |
| DARWIN EU | ~40 partners, ~250M patients, ~110 studies; OMOP; Erasmus MC | https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu |
| OHDSI Europe and the EHDS | EHDS sets no technical standard; 18 national nodes | https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf |
| Nictiz plugathon, Nov 2025 | 50 participants from 23 vendors | https://www.nictiz.nl/document/plugathon-als-snelkookpan-ict-health-nr2-2026-93pdf |
| LEGEND-HTN | 4.9M patients, 22,000 estimates | https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 (abstract read via Europe PMC) |

**Could not verify (left off the card):**

- A Nictiz plug-a-thon on **10 March 2027**. The Nictiz agenda (checked 3 Dec 2026) lists no
  plugathon in 2027, and no announcement was found. The card says "a Nictiz plugathon" without
  a date.
- That the Nictiz "Architectuur zibs 2.0" document (2025) names OMOP as applicable next to
  openEHR, FHIR and SNOMED (seen only in a search snippet; the PDF returned 404).
- The 2023 Nictiz exploration of eight information-model standards that included OMOP CDM
  (snippet only; the PDF returned 404).
- Any published zib-to-OMOP mapping, or any formal agreement between Nictiz or Health-RI and
  OHDSI NL. None was found, so the pilot would be the first.
- The Dutch ICU-registry federated benchmarking study on OMOP (PMC12282983; the page could not
  be opened).
- Any figures for CBS, ZorgTTP, BBMRI-NL, DTL, CIBG or CumuluZ (no figures used for them).
- Belgium's choice of OMOP for the EHDS (no official source; not on the OHDSI Europe slides).

## 8. Settings for OHDSI Battle Card 10

- **Title:** Dutch Health Infrastructure & Standards (the agreed "Dutch Health Data Infrastructure &
  Standards" wrapped to two lines and pushed the card past the page; shortened to fit one line)
- **WHO:** Health-RI, Nictiz, CBS, ZorgTTP, BBMRI-NL, DTL, CIBG and CumuluZ.
- **ROLE:** director / programme lead (strategy, funding); standards & interoperability
  architect (zib, FHIR, SNOMED); data-access / SPE lead (permits, secure processing).
- **WHY:** OMOP adds the shared analysis layer the EHDS leaves open, so Dutch care standards
  feed permits, secure environments and EU studies without competing with them.
- **The five problems in the table:**
  1. The EHDS sets the rules, not the analysis format
  2. Care standards and research models look like rivals
  3. Every data holder maps zibs on its own
  4. Each permit becomes a bespoke extract
  5. A new access body by 2029, with little time
- **Numbers to quote:** 123 · €69M · 2029 · 92 · 10 · 50
- **Value in numbers:** 22,000 · ~250M · 18
- **Next steps:**
  1. Name a lead for the zib-to-OMOP question
  2. Meet OHDSI NL and its Dutch mappers
  3. Run a joint zib/FHIR-to-OMOP mapping pilot
  4. Test and publish it at a Nictiz plugathon
