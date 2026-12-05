# Open questions: funders, policy and gaps (researched 4 Dec 2026)

Method: web search, plus pages and PDFs read directly (curl + text extraction where WebFetch could not read a PDF). The ZonMw project database (projecten.zonmw.nl) was searched with its own search box (`/nl/projecten?input=…`); NWO projects were searched through the NWOpen API (`nwopen-api.nwo.nl/NWOpen-API/api/Projects?summary=…`). Site searches of Health-RI, Zorginstituut, CBG-MEB, NZa and Rijksoverheid were tried but those sites load results by script (Health-RI returned "No results found" for OMOP; the others gave no readable result list), so their absence of OMOP is weak evidence. "Read" = page or PDF read; "snippet" = search-result text only.

## zonmwrwd

**Question:** "Appropriate care with real-world data": which organisation holds the ZonMw grant, what is the project title, does it use OMOP?

**Status:** Needs a person

**Findings:**
- No matching project found in the ZonMw project database. Searches for "OMOP", "real-world data richtlijn", "real-world data methodologie", "routinezorgdata", "methodologie passende zorg" returned no Radboudumc project on real-world data and guidelines (projecten.zonmw.nl search, read 4 Dec 2026). The only Radboudumc projects starting in 2026 in those results are "Dimentiemodel: op weg naar erkenning" (2026–2028, ZonMw programme Passende Zorg) and "Passende zorg lijn voor academische werkplaatsen huisartsenzorg (PZL-AWH)" (2026–2030); neither is about real-world data for guidelines (https://projecten.zonmw.nl/nl/project/dimentiemodel-op-weg-naar-erkenning, https://projecten.zonmw.nl/nl/project/passende-zorg-lijn-voor-academische-werkplaatsen-huisartsenzorg-pzl-awh, read 4 Dec 2026).
- The most likely funding round is ZonMw "Methodologieontwikkeling ten behoeve van Passende Zorg": new methodology for research into, or assessment of, appropriate care under the Zvw; max EUR 300,000 per project, max 24 months, total budget raised to EUR 6.6M; applications due 31 March 2026; decision end of August 2026; projects must start by 31 December 2026 (https://www.zonmw.nl/nl/subsidie/methodologieontwikkeling-ten-behoeve-van-passende-zorg, read 4 Dec 2026). No list of awards for this round was found online (ICT&health announced the call on 17 Dec 2025, no awards: https://www.icthealth.nl/nieuws/onderzoektechniek-passende-zorg-verbeteren-met-zonmw-subsidie, read 4 Dec 2026). This link between the grant and the round is my inference, not a source.
- Another live ZonMw route is the Kaderprogramma Passende Zorg call (May 2026, decision by 1 Dec 2026) (search snippet only, 4 Dec 2026). Not confirmed as the source of this grant.
- No OMOP link found online.

**Ask:** Radboudumc (the node member who reported it at the 1 Dec meeting): project title, ZonMw round and project number, lead organisation, and whether OMOP is used. Once the project number is known it will appear on projecten.zonmw.nl.

**Map impact:** None yet. Keep "Funded (to confirm)". If confirmed from the methodology round, the status could read "Funded (ZonMw, Methodologieontwikkeling Passende Zorg, 2026); starts by end 2026".

## fairproms

**Question:** Any public trace of the "FAIR PROMs" grant (nearly final); which patient organisations take part?

**Status:** Not found online

**Findings:**
- No public trace. ZonMw project database searches for "PROMs FAIR", "PROM-data" and "patient-reported outcome FAIR" gave nothing matching (projecten.zonmw.nl, read 4 Dec 2026). Web searches combining FAIR, PROMs, OMOP, Radboudumc, LUMC, Maastricht, IKNL and patient organisations found nothing (searches 4 Dec 2026).
- Related context only (not this grant): the H2O PROMOP report on mapping PROMs to OMOP (https://www.ohdsi.org/wp-content/uploads/2025/10/139-hoogendam-Mapping-PROMs-to-the-OMOP-CDM-Insights-and-Lessons-from-the-ICHOM-Hand-and-Wrist-Conditions-Standard-Set-and-the-PROMOP-H2O-Project_report-Aniek-Markus.pdf, snippet only); EORTC has a commissioned call on representing EORTC QoL items in common data models (https://qol.eortc.org/projectqol/facilitating-the-representation-of-eortc-qol-modules-and-items-in-common-data-models/, snippet only). Expected, since the grant is "nearly final" and not yet awarded.

**Ask:** The grant's lead applicant (one of Radboudumc, LUMC, MUMC+ or IKNL, as reported at the 1 Dec meeting): funder, title, and the names of the patient organisations.

**Map impact:** None.

## hainl

**Question:** HAI NL (RIVM): which hospitals take part; is OMOP hosted per hospital; any RIVM link to OHDSI?

**Status:** Partly answered

**Findings:**
- HAI NL = "Harmonized Automated Surveillance of Hospital Infections on a National Level", a project under the RIVM Strategic Programme (SPR). RIVM's page names no hospitals; it says source-data translation to standards such as SNOMED CT was integrated "in het OMOP standaard datamodel". Contact sprhainl@rivm.nl. No OHDSI mention (https://www.rivm.nl/infectieziektebestrijding/surveillance/federatieve-geautomatiseerde-surveillance, read 4 Dec 2026).
- Connectathon letter (16 May 2025): RIVM asked 3–5 hospitals to join a one-day connectathon in November 2025 at RIVM (Utrecht Science Park), use case PAS ORTHO (deep surgical site infection after hip/knee replacement). Each hospital extracts its own EHR data and transforms it locally into "a standard data model" (CDM) with ETL tools ("the most suitable ETL tool is still being selected"), then loads it into an RIVM web application; source data stay in the hospital. The letter says "CDM"/"standaard datamodel", not OMOP by name. No hospitals named (https://www.rivm.nl/sites/default/files/2025-06/250516%20Informatiebrief_Connectathon.pdf, read 4 Dec 2026).
- Test letter (3 Sep 2025): hospitals invited to test a proof-of-concept web application with test data only; in this phase data are "not yet harmonised" and follow current PREZIES specifications; a later pilot with real EHR data is planned. No hospitals named (https://www.rivm.nl/sites/default/files/2025-09/Informatiebrief_test-ziekenhuizen_def-TEST-FEDERATIEF-GEBRUIK.pdf, read 4 Dec 2026).
- So "hosted per hospital": the design is local transformation and local execution (federated, no central storage of source data), per the two letters. Whether each hospital runs a persistent OMOP database is not stated.
- Context: RIVM stops the PREZIES programme from 2027 (https://www.rivm.nl/prezies/laatste-nieuws, read 4 Dec 2026). The underlying concept paper is van Rooden et al., "Federated systems for automated infection surveillance: a perspective", Antimicrob Resist Infect Control 2024;13:113, with RIVM, UMC Utrecht (van Mourik, Haitjema), Karolinska, Statens Serum Institut and Charité authors; it argues for a common data model based on international standards (FHIR/SNOMED examples) but does not name OMOP (Europe PMC full text PMC11438042, read 4 Dec 2026).
- RIVM link to OHDSI: none found beyond the OHDSI Europe 2025 poster already in OHDSI-ABSTRACTS-SWEEP.md.

**Ask:** RIVM HAI NL team (sprhainl@rivm.nl; publicly named contacts on RIVM pages are S.M. van Rooden and S. van Wingerden): which hospitals joined the connectathon, which ETL tool and OMOP version, whether hospitals keep an OMOP instance, and interest in OHDSI NL.

**Map impact:** Update facts on hainl. Proposed sentence: "In a one-day connectathon at RIVM (November 2025, use case PAS ORTHO: infections after hip and knee replacement) 3–5 hospitals transformed their own EHR data locally into the common data model and ran RIVM's algorithm in a web application, without sharing source data; RIVM stops its PREZIES programme from 2027 (RIVM connectathon letter, May 2025; rivm.nl/prezies, read 4 Dec 2026)." UMC Utrecht co-authored the 2024 perspective paper; not enough to add it as a HAI NL member.

## Funders (ZonMw, NWO, Health-RI, Health~Holland)

**Question:** Any ZonMw, NWO, Health-RI or Health~Holland funded projects that use OMOP/OHDSI?

**Status:** Partly answered

**Findings:**
- ZonMw database search "OMOP" returns exactly two projects (projecten.zonmw.nl/nl/projecten?input=OMOP, read 4 Dec 2026):
  1. **NCDC** ("The path towards primary prevention of dementia", project 73305095005, 2019–2025, Memorabel round 6, project leader W.J. Jansen, Amsterdam UMC location VUmc). Listed products include "Scripts and mappings to harmonise dementia cohorts into the OMOP Common Data Model" (https://zenodo.org/records/18316379) and a cognitive data harmonisation manual (https://projecten.zonmw.nl/nl/project/path-towards-primary-prevention-dementia, read 4 Dec 2026). Already on the map as `ncdc`.
  2. **TREAT NL registry** ("TREatment of ATopic eczema (TREAT) Registry Taskforce", project 848034004, 2017–2023, programme Goed Gebruik Geneesmiddelen 2, round Patiëntenregistratie 4, project leader Prof. P.I. Spuls, Amsterdam UMC location AMC). A registry of patients with moderate-to-severe atopic eczema on systemic or light therapy, implemented at LUMC, Erasmus MC and UZ Gent among others; one listed product is titled "OMOP common data model" (author: TREAT NL register) (https://projecten.zonmw.nl/nl/project/treatment-atopic-eczema-treat-registry-taskforce, read 4 Dec 2026). The page gives no detail on what the OMOP product is. Not on the map.
- NWO: the NWOpen API finds 0 projects with "OMOP" or "OHDSI" in the summary (https://nwopen-api.nwo.nl/NWOpen-API/api/Projects?summary=OMOP, read 4 Dec 2026). The NWO-funded NCC (on the map) is a roadmap infrastructure award and does not show up there. The website search on nwo.nl does not filter by term (returns all 38,000 items), so it was not usable.
- Health-RI: no Health-RI-funded OMOP project found. Health-RI's site search returns "No results found" for OMOP (https://www.health-ri.nl/en/search?search=OMOP, read 4 Dec 2026).
- Health~Holland (TKI LSH PPP allowance): no OMOP/OHDSI project found (searches 4 Dec 2026).

**Ask:** Amsterdam UMC (TREAT NL register team, dermatology AMC): is TREAT NL data in OMOP, and is it still maintained? ZonMw: is the passende-zorg grant (zonmwrwd) visible yet?

**Map impact:** Update facts on zonmw: "Funded the TREAT NL eczema registry (Amsterdam UMC, 2017–2023), whose deliverables include an OMOP common data model (ZonMw project 848034004, read 4 Dec 2026)." Update facts on amc: "Leads the TREAT NL registry for atopic eczema (ZonMw-funded, 2017–2023), which lists an OMOP common data model among its products (projecten.zonmw.nl, read 4 Dec 2026)." Update facts on ncdc: "ZonMw project 73305095005 (Memorabel, 2019–2025, led by Amsterdam UMC) published its scripts and mappings to OMOP on Zenodo (zenodo.org/records/18316379) (projecten.zonmw.nl, read 4 Dec 2026)." NWO: no change.

## EU projects on the OHDSI Europe collaborations page (BigData@Heart, HONEUR, PV Clinical, FHIN, UHealthHub, GREGG)

**Question:** Dutch partners and whether they do OMOP work.

**Status:** Answered (HONEUR partly)

**Findings:**
- **GREGG** is the same project as GREG: the collaborations list entry "GREGG" links to https://ihi-greg.eu/ (https://www.ohdsi-europe.org/assets/json/projects.json, read 4 Dec 2026). Already on the map as `greg`.
- **BigData@Heart** (IMI2 116074, ended Feb 2023): CORDIS reporting says the consortium "successfully converted large databases into a common data model known as OMOP" and mapped CALIBER and ABUCASIS to OMOP; it names UMC Utrecht as coordinator and Erasmus University Rotterdam as a third party; it does not say who did the conversion (https://cordis.europa.eu/project/id/116074/reporting, read 4 Dec 2026). Dutch partners UMC Utrecht, The Hyve and MLC Foundation are already in EU-PROJECTS-SWEEP.md. A UCL / The Hyve / UMC Utrecht heart-failure phenotyping study used OMOP (snippet only). No current OMOP activity: ended.
- **HONEUR** (Janssen-led haematology network on OMOP): no Dutch partner found. The EMA catalogue lists only Belgium as network country (https://catalogues.ema.europa.eu/network/2221265, snippet only); Janssen partner announcements name UK, Czech and Spanish sites (snippets only; the Janssen page returned HTTP 530). Weak evidence.
- **PV Clinical**: Greek national project; the 2021 paper on its OMOP/OHDSI platform has Greek authors; no Dutch partner (https://ebooks.iospress.nl/pdf/doi/10.3233/SHTI210232, snippet only).
- **FHIN**: members page lists only Belgian hospitals (AZ Delta, AZ Klina, AZ Sint-Jan, CHU Liège, Imelda, UZA, UZ Brussel, UZ Gent, ZOL); no Dutch member; the page does not mention OMOP (https://www.fhin.be/about/fhin-members, read 4 Dec 2026).
- **UHealthHub** (eHealth Hub for Cancer): University of Limerick with Queen's University Belfast; no Dutch partner; site has "OHDSI Ireland" links (https://www.ehealth4cancer.ie/, read 4 Dec 2026).

**Ask:** Janssen / J&J Innovative Medicine (HONEUR) only if a Dutch haematology site is suspected.

**Map impact:** None (BigData@Heart already listed as optional, ended).

## Policy (Zorginstituut, CBG-MEB, NZa, VWS, Nictiz, Health-RI)

**Question:** Public statements by these bodies about OMOP (EHDS secondary use, national data model choice).

**Status:** Partly answered

**Findings:**
- **Zorginstituut:** its "DHDS Maturity Model – data availability for primary and secondary use" (Regie op Registers voor Dure Geneesmiddelen, published 17 Apr 2023) puts "automatic data exchange between sources based on ZIB and OMOP" at level 4 ("Corporate adoption") of 5 (https://www.zorginstituutnederland.nl/binaries/zinl/documenten/publicatie/2023/04/17/visie-databeschikbaarheid-en-maturity-model/Visie+databeschikbaarheid+en+Maturity+Model+-+ROR+DGM.pdf, read 4 Dec 2026). The only OMOP statement found from Zorginstituut.
- **Health-RI:** the Health-RI data station specification says the sector "has been converging on openEHR, OMOP and FHIR as the leading information models" and describes OMOP as forcing data into one universal table format for research; it does not choose or require a model; public consultation planned for 2026 (https://health-ri.github.io/data-station-specification/en/informatie, read 4 Dec 2026). An OECD 2022 review said Health-RI "is exploring the use of the OMOP CDM" (snippet only of https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/02/towards-an-integrated-health-information-system-in-the-netherlands_72e82a0a/a1568975-en.pdf; page blocked HTTP 403). No national data-model decision found.
- **Nictiz:** report of the Nictiz EHDS day (17 June 2026): EHR data are often not structured for secondary use, so "transformation, mapping and good metadata are necessary. Think of connecting to standards such as OMOP or HL7 FHIR" (https://www.nictiz.nl/document/algemeen-verslag-ehds-dag-17-juni-2026pdf, read 4 Dec 2026). Nictiz's TEHDAS2 feedback report (2026) and ICT&health 4/2026 article do not mention OMOP (read 4 Dec 2026).
- **VWS:** no Kamerbrief mentioning OMOP found. The 18 May 2026 letters on EHDS implementation say the ADG (primary use) and HDAB (secondary use) tasks go into one new body, the Gezondheidsdata-autoriteit (GDA); HDAB-NL is a programme of VWS, ICTU, CBS, RIVM and Health-RI (search snippets; the EHDS implementation letter PDF https://www.eerstekamer.nl/brief_in/20260518/stand_van_zaken_implementatie/f=/vmxndtqbuiy3.pdf was read and has no OMOP mention).
- **CBG-MEB, NZa:** no public OMOP statement found (web searches 4 Dec 2026; site searches not readable). Indirect: Erasmus MC runs the DARWIN EU coordination centre (EMA, already on map).
- Comparator (not NL): Sweden's government asked Socialstyrelsen to examine OMOP for national registers; its report is dated Nov 2026 (https://www.socialstyrelsen.se/contentassets/b8cce50fea8a4078aa83bfbd323fb096/2026-11-10575.pdf, snippet only). Peter Rijnbeek gave "Implementing the EHDS: the role of OMOP & OHDSI in secondary use" at the OHDSI Europe call of 12 Mar 2026 (https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf, read 4 Dec 2026; no NL policy statement in it).

**Ask:** Health-RI (data station specification team / national data model): is OMOP being considered for the national infrastructure or HDAB-NL? VWS (EHDS / GDA programme): any position on a common data model? Zorginstituut (Regie op Registers): is the ZIB+OMOP maturity aim still current?

**Map impact:** Update facts on zin: "Its 2023 maturity model for data availability (Regie op Registers voor Dure Geneesmiddelen) names automatic data exchange based on ZIB and OMOP as a level-4 goal (zorginstituutnederland.nl, read 4 Dec 2026)." Update facts on healthri: "Its data station specification names openEHR, OMOP and FHIR as the leading information models without choosing one; public consultation planned for 2026 (health-ri.github.io/data-station-specification, read 4 Dec 2026)." Update facts on nictiz: "Its EHDS day (17 June 2026) concluded that secondary use needs transformation and mapping to standards such as OMOP or HL7 FHIR (nictiz.nl, read 4 Dec 2026)." No change for CBG-MEB, NZa or VWS.

## New map candidates

- **TREAT NL registry (weak candidate, check before adding):** ZonMw-funded atopic eczema registry led by Amsterdam UMC (AMC), implemented at LUMC and Erasmus MC (and UZ Gent); lists an "OMOP common data model" among its deliverables. Dutch members: amc, lumc, erasmus, zonmw. Areas: etl. Status: "Funding ended 2023; registry continues; OMOP status to confirm". Source: https://projecten.zonmw.nl/nl/project/treatment-atopic-eczema-treat-registry-taskforce, read 4 Dec 2026. Evidence is one product title only, so it is safer to add it as a fact on amc and zonmw until Amsterdam UMC confirms.
- Otherwise none.
