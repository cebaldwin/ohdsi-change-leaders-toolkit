# Primary care (huisarts) data in NL and the OMOP CDM

Research note for the OMOP Landscape NL map, 4 Dec 2026. Question raised by a reviewer: the map shows
little on primary care data, although the huisarts is central in Dutch care. Public sources only.
"Page read" means the page itself was read; "snippet" means only a search-result summary was seen
(weaker evidence). Already on the map (not repeated as new): `ipci` (OMOP since 2019, DARWIN EU),
`nivel` / `pcnode` / `nivelws`, `stizon` (EHDEN data partner), `cumuluz` (IBD pilot), `lhv`,
`pharmapartners`, `mappings` (ICPC-1 to SNOMED, OKR 3), and OPEN-Q-HOSPITALS.md [pcnode].

## Summary

- **Only one Dutch GP database is in OMOP: IPCI** (Erasmus MC). Every other large GP data source found
  uses its own data model: Nivel Zorgregistraties Eerste Lijn (no CDM), the academic GP networks
  (ELAN, JHN, ANHA, AHON, FaMe-Net: a shared "Intercity" data model, not OMOP), and STIZON (its own
  "Common Data Model", based on Microsoft's). PHARMO, which holds GP data for about 3.2M residents,
  lists an OMOP 5.4 ETL as "in progress" in the HMA-EMA catalogue (ConcePTION CDM completed).
- **The data is spread over many holders** that all pull from the same GP information systems (HIS):
  Nivel, IPCI, PHARMO, STIZON (which extracts for ELAN, among others) and five or more academic networks.
  The same practices can feed several of them; no national GP data set exists.
- **ICPC is the main barrier on the vocabulary side.** Dutch GPs code in ICPC-1 (Dutch version, with
  NHG-tabellen for lab, actions and indicators). ICPC is not a vocabulary in the OHDSI Standardized
  Vocabularies (no ICPC folder in OHDSI/Vocabulary-v5.0), so each OMOP conversion needs its own ICPC-1
  to SNOMED mapping; ICPC codes are often broader than SNOMED (one-to-many). The OHDSI NL ICPC-1
  mapping is not in a public OHDSI-NL GitHub repository (checked 4 Dec 2026), so it may be private.
- **No public Dutch initiative found that puts primary care data into OMOP** beyond IPCI (and PHARMO's
  ETL in progress). No federated (Vantage6) GP network found, and no OMOP study with Dutch GP data
  other than IPCI.
- **Governance is cautious but open:** LHV, InEen and NHG say GP data are "onder voorwaarden" available
  for research, without extra admin burden; each network keeps GP-led steering committees. EHDS
  secondary-use rules for EHR data apply from March 2029, which will raise the question nationally.

## GP data sources

| Source | Holder | Size | Data model / CDM status | OMOP? | Source (read 4 Dec 2026) |
|---|---|---|---|---|---|
| IPCI (Integrated Primary Care Information) | Erasmus MC, Medical Informatics | About 350 practices; 2,529,355 patients in the Oct 2021 release (1.39M active on 1 Jul 2021). Map already has 2.8M / 3.1M from later sources | OMOP CDM since 2019; HMA-EMA catalogue: OMOP 5.4, ETL completed, every 6 months (page updated 22 May 2026). ICPC-1 for diagnoses, ATC and national product codes for drugs | Yes | de Ridder et al., IJE 2022, full text via Europe PMC https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9749682/fullTextXML (page read); https://catalogues.ema.europa.eu/node/994/data-flows-and-management (page read) |
| Nivel Zorgregistraties Eerste Lijn (Nivel Primary Care Database) | Nivel, funded by VWS (snippet) | 2025 figures: 394 practices, 1,761,608 registered persons; plus out-of-hours data from 40 GP cooperatives (snippet) | Own model; HMA-EMA catalogue says not converted to a CDM (see OPEN-Q-HOSPITALS.md [pcnode]). Data are requested from the HIS software suppliers (snippet) | No | https://www.nivel.nl/sites/default/files/bestanden/13477.pdf (Jaarcijfers huisartsenzorg 2025, PDF text read); https://catalogues.ema.europa.eu/node/1108/data-flows-and-management (read earlier, OPEN-Q-HOSPITALS.md) |
| PHARMO Data Network, GP database | PHARMO Institute, Utrecht | GP data for 3.2M residents (about 20% of NL); whole network 10M total, 7M active | ConcePTION CDM 2.2 completed (every 6 months); OMOP 5.4 "In progress" (yearly); page updated 19 Dec 2025. GP data linked at patient level (98%) | In progress | https://catalogues.ema.europa.eu/node/997/data-flows-and-management and /quantitative-descriptors (pages read) |
| STIZON | Stichting (foundation) of and for care providers; trusted third party | Not given online. Collects from more than 30 software systems: pharmacies, GPs, labs, outpatient clinics, hospitals; links to IKNL, PALGA, Perined, LBZ | Each provider has a data vault converted to a "Common Data Model" (refers to Microsoft's CDM). Listed as an EHDEN data partner without description | Not stated (EHDEN listing only) | https://www.stizon.nl/ (page read); https://ehden.eu/datapartners/ (page read) |
| ELAN-GP (Extramuraal LUMC Academisch Netwerk), Leiden | LUMC | Not given on the page | Data collected and standardised by STIZON; own ELAN DWH codebook (v2.01) and CBS codebook; ICPC, ATC, NHG tables 15, 16, 45; quarterly to LUMC, yearly to CBS remote access. HIS mainly Medicom, some Promedico. No OMOP mention | No | https://elan-dcc.github.io/researchers/internal/gp_data (page read); ELAN governance uses "STIZON-infrastructuur" (snippet, https://www.lumc.nl/siteassets/over-het-lumc/partners/elan/data-governance.pdf) |
| Julius Huisartsen Netwerk (JHN), Utrecht | UMC Utrecht, Julius Center | About 70 practices, 200 GPs, over 450,000 patients; the Intercity network covers about 1M patients | ICPC, ATC, lab, SOEP free text; "the data infrastructure is the same" as at MUMC, VUmc/AMC and UMCG. No OMOP mention. Says data from its databases "are not linked" | No | https://juliuscentrum.umcutrecht.nl/en/studies-and-cohorts/julius-general-practitioners-network (page read) |
| AHON database, Groningen | UMCG, Primary and Long-term Care | Nearly 680,000 patients from 101 practices (June 2026); quarterly updates | ICPC, ATC, test results; shares a data model with Utrecht, Amsterdam, Maastricht (Intercity network, model not named). No OMOP mention | No | https://www.umcg.nl/-/ahon/database/information-for-researchers (page read) |
| ANHA (Academisch Netwerk Huisartsgeneeskunde Amsterdam UMC) | Amsterdam UMC | No current total found; one study: 269,478 patients in 48 ANH VUmc practices, 2013–2018 | Diagnoses, medication, lab; data 4x a year (2019 leaflet) | Not found online | Snippets: https://www.vumc.nl/home/folder-anha-nl-mei-2024.htm, https://bmchealthservres.biomedcentral.com/track/pdf/10.1186/s12913-018-3528-5 |
| RNH (Registratienet Huisartspraktijken), Maastricht | Maastricht University | No current figures; described in sources from 1990–2000 | Current status not found online (MUMC+ is in the Intercity network per JHN page) | Not found online | Snippets: https://www.henw.org/system/files/download/1990_Februari_Article_05.pdf, https://orbi.uliege.be/bitstream/2268/84892/4/RNH_REGM.pdf |
| FaMe-Net, Nijmegen | Radboudumc | 7 practices, about 40,000 patients (2021 paper); a 2018 study counts 64 practices and 371,028 patients in a wider Nijmegen network (unclear if the same network) | ICPC-2 for reason for encounter, diagnoses, interventions; part of Radboudumc Health Data | No mention found | Snippets: https://www.jabfm.org/content/34/4/709, https://bmchealthservres.biomedcentral.com/track/pdf/10.1186/s12913-018-3528-5, https://www.radboudumc.nl/en/research/technology-centers/health-data |

Note: the HMA-EMA catalogue also has "Longitudinal Patients Database - OMOP" (OMOP 5.3.1, marked
outdated, https://catalogues.ema.europa.eu/node/1130/data-flows-and-management, page read). Country and
holder are not on the page; the OHDSI vocabulary repo has LPD_Belgium and LPD_Australia folders, so it is
probably not Dutch (inference, not confirmed).

## GP EHR vendors and coding

- **Vendors.** No public market-share figures found for Dutch HIS vendors (searches, 4 Dec 2026). Names
  seen in sources: Medicom (PharmaPartners), "predominantly used" in the ELAN region, and Promedico
  (https://elan-dcc.github.io/researchers/internal/gp_data, page read). STIZON collects from more than 30
  software systems (https://www.stizon.nl/, page read). Nivel requests the data directly from the
  software supplier of each participating practice (snippet, Nivel HAP specification,
  https://www.nivel.nl/sites/default/files/algemene-content/Specificaties%20gegevensverzameling%20Nivel%20Zorgregistraties%20Eerste%20lijn%20HAP%2017062025.pdf).
- **No OMOP link found for any vendor** (Medicom/PharmaPartners, Promedico, CGM, MicroHIS): not found online.
- **Data copied to a vendor.** NOS (19 Jul 2023, based on NRC) reported that most Dutch GP patient files
  are copied weekly to Calculus, a Leiden software company owned by a Canadian investor; the LHV said GPs
  remain responsible for what is shared and wants a stronger position against ICT suppliers
  (https://nos.nl/l/2483337, page read). Shows how sensitive vendor-held GP data is.
- **Coding.** Diagnoses and episodes in ICPC-1 (IPCI, Nivel) or ICPC (ELAN, JHN, AHON); FaMe-Net uses
  ICPC-2. Medication in ATC; lab, actions and indicators in NHG-tabellen (tables 45, 15, 16 at ELAN)
  (ELAN page read; IPCI profile read; Nivel episode documentation, snippet,
  https://www.nivel.nl/sites/default/files/documentatie_episodeconstructie_nivel_1juli2016_definitief.pdf).
- **ICPC in OMOP.** There is no ICPC vocabulary in the OHDSI Standardized Vocabularies: the
  OHDSI/Vocabulary-v5.0 repository has no ICPC folder (checked with the GitHub API, 4 Dec 2026). The
  2022 OHDSI Symposium poster by Tom Seinen (Erasmus MC) notes ICPC codes need mapping to the OMOP
  vocabulary and can be one-to-many (e.g. L74, fracture hand/foot bone) and tests automatic
  disambiguation using text (snippet,
  https://www.ohdsi.org/wp-content/uploads/2022/10/112-tom-seinen_ICPCdisambiguation_2022symposium_v2-Tom-Seinen.pdf).
  The IPCI profile says source terminology is retained next to standard concepts but does not describe
  the ICPC mapping (Europe PMC full text, read).
- **OHDSI NL mappings on GitHub.** The public OHDSI-NL GitHub organisation
  (https://github.com/OHDSI-NL) has 7 public repositories (forks of Ariadne, fhir2omop, dbt-synthea, Eos,
  omop-converter, OMOCL, plus .github); none contains an ICPC-1 or Z-Index mapping. The profile says the
  organisation holds "public and private repos" (checked with the GitHub API, 4 Dec 2026). So the shared
  ICPC-1 mapping is probably in a private repository, or elsewhere. Needs a person.
- **Towards SNOMED.** Nictiz material places ICPC (GP) next to ICD-10 (hospital) and SNOMED in the Dutch
  "Eenheid van Taal"; IZA parties confirmed SNOMED CT implementation as a priority (snippets,
  https://nictiz.nl/app/uploads/2023/09/2.-Presentatie-Realisatie-gebruik-SNOMED-pdf-MHC-2023.pdf,
  https://zoek.officielebekendmakingen.nl/blg-858575.pdf). No NHG/Nictiz plan found to replace ICPC-1 in
  the HIS.

## Primary–secondary linkage initiatives

- **CumuluZ**: describes itself as a national, public, non-competitive solution for data integration and
  conformity, for primary and secondary use (https://www.icthealth.org/innovation-partners/cumuluz, page
  read). No mention of OMOP, openEHR or FHIR, and no specific GP data link found online. The map's claim
  that CumuluZ links primary and secondary care data in the IBD pilot has no public source found.
- **Intercity network of academic GP networks** (Utrecht, Groningen, Amsterdam, Maastricht): same data
  infrastructure/model, but JHN says data "are not linked"; exchange happens per research question
  (JHN and AHON pages read). The model is not named publicly.
- **Linkage via trusted third parties and CBS**: ELAN data go yearly to CBS remote access (ELAN page
  read); PHARMO links GP data at patient level to its other sources (EMA catalogue, read); STIZON links to
  IKNL, PALGA, Perined and LBZ (stizon.nl, read). A 2025 JMIR study pooled pseudonymised data from 8
  practices on the CBS platform (snippet, https://www.jmir.org/2025/1/e64628). None of these uses OMOP.
- **Health-RI**: works on infrastructure for reuse of health data with Nictiz (snippet,
  https://nictiz.nl/app/uploads/2024/10/ICThealth_nr5_2024_78-79.pdf); no primary-care-specific programme
  found. Its data station specification (see OPEN-Q-HOSPITALS.md [openehr]) is not GP-specific.
- **Nivel primary care data node / FAIR work**: see OPEN-Q-HOSPITALS.md [pcnode]; no public link to OMOP.
- **Federated GP networks (Vantage6)**: none found online (searches, 4 Dec 2026).
- **Nivel and ELAN "PLATO", "Huisartsgeneeskundige data" projects**: not found online under these names.

## OMOP studies with Dutch GP data

- IPCI is the only Dutch GP source found in OHDSI/OMOP network studies: e.g. COVID-19 vaccine adverse
  events of special interest (8 countries), COVID-19 prediction validated in 14 databases, characterisation
  of 4.5M COVID-19 cases; IPCI is part of EHDEN (IPCI profile, Europe PMC, read), plus about 50 DARWIN EU
  studies (already on the map) and the OHDSI NL breast cancer study-a-thon (map: `studyathon`).
- No OMOP study found using Nivel, PHARMO, STIZON or academic-network GP data (searches, 4 Dec 2026).
  PHARMO's OMOP ETL is in progress, so it could be a second Dutch GP source in OMOP.

## Barriers

- **Dispersion**: one set of GP systems, many data holders (Nivel, IPCI, PHARMO, STIZON, 5+ academic
  networks), each with its own model, steering committee and access route (pages above). Same practices
  may appear in several sources (inference, not checked).
- **Vocabulary**: ICPC-1 is broad and not in OHDSI vocabularies; mapping to SNOMED is one-to-many
  (Seinen poster, snippet). Free text (SOEP) holds much of the detail (JHN page read).
- **Governance**: data stay under GP control; ELAN requests need GP steering committee approval (ELAN
  page read); IPCI GPs can withdraw data per study (IPCI profile, read). LHV, InEen and NHG: GP data are
  "onder voorwaarden beschikbaar voor onderzoek", without more administrative burden ("LHV Uitgangspunten
  Digitalisering huisartsenzorg", Oct 2024, https://lhv.nl/wp-content/uploads/2024/10/LHV-Uitgangspunten-Digitalisering-huisartsenzorg.pdf,
  PDF text read). Vendor-held copies are sensitive (NOS 2023, read).
- **No national CDM**: OECD notes the Netherlands lacks a common data model for health data, so each
  linkage starts from scratch (snippet,
  https://oecd.org/en/publications/towards-an-integrated-health-information-system-in-the-netherlands_a1568975-en/full-report/component-6.html).
- **Policy timing**: EHDS entered into force 26 Mar 2025; secondary-use rules apply to most data
  categories, including EHR data, from March 2029 (https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en,
  page read). KNMG supports EHDS but asks for no extra burden on doctors (snippet,
  https://www.knmg.nl/download/position-paper-ehds-21-augustus-2025). Wegiz (primary-use data exchange) has
  no secondary-use link found.

## Needs a person

| Question | Ask |
|---|---|
| Where is the OHDSI NL ICPC-1 to SNOMED mapping published (private OHDSI-NL repo?), and can it be made public? | OHDSI NL OKR 3 leads (UMC Utrecht / Erasmus MC) |
| Will PHARMO finish its OMOP 5.4 ETL, and does it include GP data? | PHARMO Institute |
| Which data model does the Intercity network (JHN, AHON, ANHA, MUMC+) share, and is OMOP considered? | Julius Center (JHN) or UMCG AHON team |
| Does STIZON's EHDEN work produce an OMOP instance, and for which data (GP, pharmacy)? | STIZON |
| Does CumuluZ really link GP data in the IBD pilot? | IBD pilot researchers (UMCG / MUMC+); CumuluZ |
| Is RNH (Maastricht) still active? | Maastricht University, Dept. of Family Medicine |
| LHV/NHG view on OMOP or federated analysis of GP data | LHV, NHG |

## Map impact

**Updates to existing items (proposed sentences):**
- `nivel`: "Nivel Zorgregistraties Eerste Lijn: 394 GP practices and 1.76M registered persons in 2025 (Nivel Jaarcijfers huisartsenzorg 2025, read 4 Dec 2026)."
- `stizon`: "Collects GP, pharmacy, lab and hospital data from more than 30 software systems, in its own common data model; supplies GP data for ELAN (Leiden) (stizon.nl and elan-dcc.github.io, read 4 Dec 2026)."
- `pharmapartners`: "Medicom is the main GP system in the ELAN region; no OMOP link found (elan-dcc.github.io, read 4 Dec 2026)."
- `mappings`: "ICPC is not in the OHDSI standard vocabularies, so every Dutch GP conversion needs an ICPC-1 to SNOMED mapping; the shared mapping is not in a public OHDSI-NL GitHub repository (checked 4 Dec 2026)." (Check with OKR 3 before publishing the second half.)
- `cumuluz`: add open question "No public source found for its role in the IBD pilot (4 Dec 2026)."

**New organisations (clearly relevant, all "none" OMOP status):**
- `pharmo` is already on the map (status planned, OMOP 5.4 in progress). Add: "Its GP database covers 3.2M residents (about 20% of NL), linked at patient level to its other sources (HMA-EMA catalogue, updated 19 Dec 2025, read 4 Dec 2026)."
- Academic GP networks, as one item or separately: `elan` (LUMC), `jhn` (UMC Utrecht), `ahon` (UMCG), `anha` (Amsterdam UMC), `famenet` (Radboudumc), status none: "Academic GP research database; ICPC/ATC coded; no OMOP link found (4 Dec 2026)." Sizes: JHN over 450,000 patients; AHON nearly 680,000 patients from 101 practices.

**New initiative:** none. No clear Dutch OMOP initiative in primary care beyond IPCI (already on the map);
PHARMO's ETL is a candidate if confirmed.

**Suggested key finding:**
"Primary care is the clearest gap: IPCI (Erasmus MC) is the only Dutch GP database in OMOP, while Nivel,
STIZON and the academic GP networks (Nivel, AHON and JHN alone cover about 2.9 million patients) each use their own data
model, ICPC-1 is not in the OHDSI vocabularies, and access is governed practice by practice; PHARMO's
OMOP conversion is in progress (sources: HMA-EMA catalogue, Nivel, UMCG, UMC Utrecht, read 4 Dec 2026)."
