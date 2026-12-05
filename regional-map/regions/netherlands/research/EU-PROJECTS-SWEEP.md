# EU projects sweep (OHDSI Europe collaborations page + CORDIS "OMOP" search)

**In one line:** The OHDSI Europe "Collaborations" page lists 23 projects that use OMOP, plus a "Your Logo" placeholder. Nine of them are already on the map. Of the other 14, seven have Dutch partners: PIONEER, BigData@Heart, SOPHIA, GREG, SYNTHIA, UMBRELLA and CancerWatch. The other seven are national or single-country networks with no Dutch partner [1][2].

Last researched: 2026-12-03
Compiled by Claude subagent; verify before publishing.

**How the list was read:** The collaborations page builds its project grid in JavaScript from `/assets/json/projects.json`, so the visible page shows no projects [1]. The list below comes from that JSON file, which gives each project's name, logo and website [2]. Project facts (grant, dates, coordinator, Dutch participants with city and EC contribution) come from the CORDIS project record, read as JSON (`?format=json`) [3]. "Status" is judged against today, 3 Dec 2026, using the CORDIS end date.

## 1. Overview

Already on the map: DARWIN EU, INDICATE, PHEMS, PREPARE, H2O, OPTIMA, IDERHA, CAPABLE, EHDEN. These are not repeated below except for corrections in section 5.

| Project | Dates | OMOP use | Dutch partners | Already on map? |
|---|---|---|---|---|
| PIONEER (IMI2, 777492) | May 2018 – Oct 2023 (ended; continues as PIONEER+ in the EAU UroEvidenceHub) | OMOP/OHDSI platform for prostate cancer data, built by The Hyve [4][5] | EAU (Arnhem, coordinator), Erasmus MC, Radboudumc, The Hyve, PNO Life Sciences & Health, Astellas Pharma Europe [4] | No |
| BigData@Heart (IMI2, 116074) | Mar 2017 – Feb 2023 (ended) | Deliverables on an OHDSI platform and the CDM; mapped CALIBER and ABUCASIS to OMOP [7][8] | UMC Utrecht (coordinator), The Hyve, MLC Foundation [7] | No |
| SOPHIA (IMI2, 875534) | Jun 2020 – Feb 2026 (ended) | Federated obesity database: 16 cohorts converted to OMOP CDM v5.4, analysed with DataSHIELD [9][10] | Erasmus MC, Maastricht University, Obesitas Nederland (third party) [9] | No |
| GREG (IHI, 101191967) | May 2025 – Apr 2030 (running) | WP6 uses federated analytics on the OMOP CDM, aligned with DARWIN EU and EHDEN [12][13] | Erasmus MC (coordinator), Erasmus University Rotterdam, EHDEN Foundation, The Hyve, GetReal Institute, EUPATI, Medtronic Bakken Research Center, W. L. Gore (third party) [11][15] | No |
| SYNTHIA (IHI, 101172872) | Sep 2024 – Aug 2029 (running) | OMOP CDM standardisation across the first federated nodes (period 1 report) [17] | LUMC, Erasmus MC [16][18][19] | No |
| UMBRELLA (IHI, 101172825) | Oct 2024 – Sep 2029 (running) | Hospital stroke data harmonised to the OMOP CDM to form the federated "U-Platform" [21] | Amsterdam UMC, Erasmus MC, Philips Medical Systems Nederland, Nicolab, Trianect, EATRIS [20][21] | No |
| CancerWatch (EU4Health joint action) | Sep 2025 – Aug 2028 (running) | WP6, led by IKNL, includes "pilots using the OMOP Common Data Model" [24] | IKNL (beneficiary, WP6 lead, WP2 co-lead); PALGA and DHD (affiliated entities) [24][25][26][28] | No (IKNL, PALGA and DHD are on the map as organisations) |
| PV Clinical | Sep 2018 – Sep 2021 (ended) | Paper on OMOP-CDM and OHDSI for pharmacovigilance [29] | None (Greek) | No |
| DigiOne | 2019 – spring 2026 | Not stated on its site (to confirm) [30] | None (Finnish) | No |
| FHIN | Running | Lung cancer data mapped to OMOP (to confirm) [31][32] | None (Belgian) | No |
| MIRACUM | Running (to confirm) | OMOP/OHDSI pilot in German university hospitals (to confirm) [33] | None (German) | No |
| HERON UK | Running | UK OMOP network [34] | None (UK) | No |
| HONEUR | Running (to confirm) | Janssen-led haematology network on OMOP (to confirm) [35] | None found (to confirm) | No |
| UHealthHub (All-Island eHealth Hub for Cancer) | Running | OMOP and an OHDSI Ireland link (to confirm) [36][37] | None (Ireland and Northern Ireland) | No |

## 2. Projects with Dutch partners

### PIONEER

| Item | Value | Source |
|---|---|---|
| Full title | Prostate Cancer DIagnOsis and TreatmeNt Enhancement through the Power of Big Data in EuRope | [4] |
| Programme / grant | H2020, IMI2 (call IMI2-2016-10), grant 777492 | [4] |
| Dates | 1 May 2018 – 31 Oct 2023; CORDIS status CLOSED | [4] |
| Coordinator | Stichting European Urological Foundation, Arnhem (the EAU) | [4] |
| OMOP use | The CORDIS objective names OMOP among its analytics methods. The Hyve set up the PIONEER OMOP/OHDSI platform "for population-based registries and epidemiological research" | [4][5] |
| Status | Ended. PIONEER+ tools are "now being maintained and evolved" in the EAU UroEvidenceHub (Stichting EAU UroEvidenceHub, Arnhem). That page does not name OMOP | [6] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| Stichting European Urological Foundation (EAU) | Arnhem | Coordinator (EC €797,439) | [4] |
| Erasmus MC | Rotterdam | Participant (EC €415,349). Uploaded the first two datasets to the platform (PRIAS and ERSPC), Feb 2020 | [4][5] |
| The Hyve | Utrecht | Participant, SME (EC €400,000). Built the OMOP/OHDSI platform | [4][5] |
| Radboudumc | Nijmegen | Participant (EC €124,922) | [4] |
| PNO Life Sciences & Health B.V. | Rijswijk | Participant (EC €237,500); role to confirm (probably project management or dissemination) | [4] |
| Astellas Pharma Europe B.V. | Leiden | EFPIA participant (no EC funding) | [4] |

### BigData@Heart

| Item | Value | Source |
|---|---|---|
| Full title | Big Data 4 Better Hearts | [7] |
| Programme / grant | H2020, IMI2 (call IMI2-2015-07), grant 116074 | [7] |
| Dates | 1 Mar 2017 – 28 Feb 2023; CLOSED | [7] |
| Coordinator | UMC Utrecht | [7] |
| OMOP use | CORDIS lists the deliverables "First prototype of OHDSI data discovery and analysis platform with mapped data sources" and "Final version and evaluation of OHDSI, the Common Data Model and developed disease phenotypes". It also lists a UK Biobank to OMOP publication. The final report says the CALIBER and ABUCASIS datasets were mapped to OMOP (search summary of the CORDIS report; to confirm) | [7][8] |
| Status | Ended. Successor not checked (to confirm). The project website returned 403 | — |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| UMC Utrecht | Utrecht | Coordinator (EC €3,296,187) | [7] |
| The Hyve | Utrecht | Participant, SME (EC €376,250); OMOP mapping co-author on the CALIBER work (to confirm) | [7][8] |
| Stichting MLC Foundation | Utrecht | Participant, SME (EC €116,812); what it does is to confirm | [7] |

### SOPHIA

| Item | Value | Source |
|---|---|---|
| Full title | Stratification of Obesity Phenotypes to Optimize Future Therapy | [9] |
| Programme / grant | H2020, IMI2 (call IMI2-2019-17), grant 875534 | [9] |
| Dates | 1 Jun 2020 – 28 Feb 2026 (CORDIS status still "SIGNED"; the end date has passed) | [9] |
| Coordinator | University College Dublin | [9] |
| OMOP use | The SOPHIA federated database links 16 cohorts. Each cohort was transformed to OMOP CDM v5.4 and is analysed remotely with DataSHIELD/Opal. Dutch cohorts in it: the Maastricht Study, the Rotterdam Study and NOK Discovery (Nederlandse Obesitas Kliniek) | [10] |
| Status | Ended Feb 2026. Whether the federated database continues is to confirm | [9] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| Erasmus MC | Rotterdam | Participant (EC €307,000). Authors from Epidemiology and Medical Informatics; the Rotterdam Study is in the database | [9][10] |
| Maastricht University | Maastricht | Participant (EC €295,799). Authors from MaCSBio, BISS and CARIM; the Maastricht Study is in the database | [9][10] |
| Obesitas Nederland B.V. (Nederlandse Obesitas Kliniek) | Huis ter Heide | Third party; NOK Discovery cohort | [9][10] |
| UMC Utrecht (Julius Global Health) | Utrecht | Author affiliation on the paper only, not a CORDIS participant | [10] |

### GREG

| Item | Value | Source |
|---|---|---|
| Full title | Testing, improving, and co-creating Guidance and Tools for Real World Evidence Generation in Europe and use for Decision-Making in Europe | [11] |
| Programme / grant | Horizon Europe, IHI JU (call HORIZON-JU-IHI-2024-06), grant 101191967; total cost about €26.3M | [11] |
| Dates | 1 May 2025 – 30 Apr 2030 | [11] |
| Coordinator | Erasmus MC | [11][13] |
| OMOP use | WP6, "Real-World Data and Federated Analytics", is GREG's "data backbone". It recruits data partners, maps their data to a common model and runs "federated analytics using the OMOP Common Data Model", aligned with DARWIN EU and building on EHDEN. WP6 is led by Erasmus MC with Pfizer. The EHDEN Foundation says GREG "supports the use of the OMOP Common Data Model". GREG presented at the OHDSI Europe Symposium 2026 | [12][13][14] |
| Status | Running | [11] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| Erasmus MC | Rotterdam | Coordinator (EC €3,532,317); WP6 lead | [11][12] |
| Erasmus University Rotterdam | Rotterdam | Participant (EC €967,500); role to confirm (possibly HTA/health economics) | [11] |
| Stichting European Health Data and Evidence Network (EHDEN Foundation) | Rotterdam | Participant (EC €423,125). Brings federated RWD and OMOP experience | [11][13] |
| The Hyve | Utrecht | Participant, SME (EC €400,000); role to confirm | [11] |
| GetReal Institute | Utrecht | Participant (EC €397,500); role to confirm | [11] |
| Stichting EUPATI Foundation | Utrecht | Participant (EC €659,750). Leads WP7, patient engagement | [11][14] |
| Medtronic Bakken Research Center B.V. | Maastricht | Industry participant (no EC funding) | [11] |
| W. L. Gore & Associates B.V. | Tilburg | Third party (no EC funding) | [11] |

### SYNTHIA

| Item | Value | Source |
|---|---|---|
| Full title | Synthetic Data Generation Framework for Integrated Validation of Use Cases and AI Healthcare Applications | [18] |
| Programme / grant | Horizon Europe, IHI JU (call HORIZON-JU-IHI-2023-05), grant 101172872 | [18] |
| Dates | 1 Sep 2024 – 31 Aug 2029 | [18][19] |
| Coordinator | Fundación para la Investigación del Hospital Universitario La Fe, Valencia; GE Healthcare is the industry lead | [16][18] |
| OMOP use | The period 1 report says OMOP CDM standardisation was implemented across the first federated nodes, with three data provider nodes linked. Use cases: lung and breast cancer, multiple myeloma, DLBCL, Alzheimer's disease and type 2 diabetes | [17] |
| Status | Running | [18] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| LUMC (Academisch Ziekenhuis Leiden) | Leiden | Participant (EC €509,375); role and use case to confirm | [16][18][19] |
| Erasmus MC | Rotterdam | Participant (EC €507,500); role to confirm | [16][18][19] |

### UMBRELLA

| Item | Value | Source |
|---|---|---|
| Full title | Unleashing a CoMprehensive, Holistic and Patient Centric Stroke Management for a Better, Rapid, AdvancEd and PersonaLised Stroke Diagnosis, TreAtment and Outcome Prediction | [20] |
| Programme / grant | Horizon Europe, IHI JU (call HORIZON-JU-IHI-2023-05), grant 101172825; EC €14.8M | [20] |
| Dates | 1 Oct 2024 – 30 Sep 2029 | [20] |
| Coordinator | Vall d'Hebron Research Institute (VHIR), Barcelona; co-led with Siemens Healthineers | [20][22] |
| OMOP use | In the UMBRELLA prospective study, routine clinical, imaging, lab, ECG and patient-reported data are stored on a server at each hospital and "harmonised to the OMOP Common Data Model" (with FHIR), forming the federated U-Platform. AI models are trained by federated learning on a CERN platform. Study keyword: "OMOP common data model" | [21] |
| Status | Running. The prospective study has been recruiting since 28 Sep 2026, with completion estimated for 30 Sep 2029. The period 1 report (to Sep 2025) says the federated platform objectives were "in preparatory stages" | [21][23] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| Amsterdam UMC | Amsterdam | Participant (EC €929,250); a clinical site in the prospective study | [20][21] |
| Erasmus MC | Rotterdam | Participant (EC €764,250); a clinical site in the prospective study | [20][21] |
| Philips Medical Systems Nederland B.V. | Best | Participant (EC €1,750,938); role to confirm | [20] |
| Nicolab B.V. | Amsterdam | Participant, SME (EC €309,000); stroke imaging AI (to confirm) | [20][21] |
| Trianect B.V. | Utrecht | Participant, SME (EC €407,250); role to confirm | [20] |
| EATRIS ERIC | Amsterdam | Participant (EC €253,000); role to confirm | [20] |

### CancerWatch

| Item | Value | Source |
|---|---|---|
| Full title | CancerWatch JA – Improving Quality and Timeliness of Cancer Registry Data feeding into the European Cancer Information System | [27] |
| Programme / grant | EU4Health joint action (call EU4H-2024-JA-IBA-02). ENCR gives the grant as CR-g-24-40; the EC page shows the number 101219450 in a portal link (which is the grant ID is to confirm). EC €13.0M | [26][27] |
| Dates | 1 Sep 2025 – 31 Aug 2028 | [26][27] |
| Coordinator | Norwegian Institute of Public Health (NIPH). Gijs Geleijnse of IKNL is scientific coordinator, seconded 50% | [24][26][28] |
| OMOP use | WP6 (data quality and accessibility) includes, under data linking, "pilots using the OMOP Common Data Model to achieve interoperability" | [24] |
| Status | Running | [27] |

| Dutch partner | City | Role | Source |
|---|---|---|---|
| IKNL (Stichting Integraal Kankercentrum Nederland) | Utrecht | Beneficiary ("competent authority"). Leads WP6 (Matthijs Sloep) and co-leads WP2 (communication) | [24][25] |
| PALGA (Dutch nationwide pathology network and registry) | Houten (city to confirm) | Affiliated entity | [26][28] |
| DHD (Foundation Dutch Hospital Data) | Utrecht (city to confirm) | Affiliated entity | [26][28] |

## 3. Projects without Dutch partners (one line each)

- **PV Clinical**: "Active Pharmacovigilance in Clinical Environments", a Greek national project (Research–Create–Innovate, code T1EDK-03789, Sep 2018 – Sep 2021) led by CERTH, with a paper on using OMOP-CDM and the OHDSI stack for EHR data. No Dutch partner [29].
- **DigiOne**: a Finnish municipal project (Vantaa and others, with Business Finland funding), 2019 – spring 2026. Its site does not name OMOP (to confirm). No Dutch partner [30].
- **FHIN**: Federated Health Innovation Network, a Belgian hospital network (FHIN VZW in formation), with Vantage6 and lung cancer data in OMOP (to confirm). No Dutch partner [31][32].
- **MIRACUM**: a German Medical Informatics Initiative consortium (BMBF) of university hospitals with an OMOP/OHDSI pilot (to confirm; the site blocked the fetch). No Dutch partner [33].
- **HERON UK**: HDR UK's OMOP network of seven UK data partners (CPRD Aurum, GOSH, Leeds, Lancashire, UCLH, Barts, DataLoch). No Dutch partner [34].
- **HONEUR**: Haematology Outcomes Network in Europe, set up by Janssen, on OMOP. No Dutch partner found (to confirm) [35].
- **UHealthHub**: the site links to the University of Limerick All-Island eHealth Hub for Cancer (Shared Island fund, with Queen's University Belfast), with an OHDSI Ireland section. No Dutch partner [36][37].

## 4. Other EU projects with Dutch partners that use OMOP (CORDIS search)

CORDIS searches for "OMOP" and "OHDSI" across projects and results (periodic reports, publications) [38] found these extra projects with Dutch participants. Only projects whose CORDIS record states OMOP use are listed. "Strength" means how central OMOP is in the CORDIS text.

| Project (grant) | Dates / status | OMOP evidence | Dutch participants (CORDIS) | Strength |
|---|---|---|---|---|
| ONCOVALUE (101095245, Horizon Europe) | Dec 2022 – Mar 2027, running; coordinator HUS Helsinki | "is using … OMOP common data model" to harmonise each hospital, for a federated RWD source for HTA and regulators [39]. GREG WP6 names OncoValue as an existing network [12] | NKI-AVL (Amsterdam, EC €1.16M), Rijnstate (Arnhem), IQVIA Solutions B.V. (Amsterdam), Elevate B.V. (Utrecht, terminated), PNO Life Sciences & Health (third party) [39] | Strong |
| IDEA4RC (101057048, Horizon Europe) | Sep 2022 – Aug 2026, ended; coordinator INT Milan | Rare cancer data ecosystem "aligning with industry standards like OMOP and FHIR" [40] | IKNL (Utrecht), TNO (The Hague), Utrecht University [40] | Medium |
| PROTECT-CHILD (101137423, Horizon Europe) | Jun 2024 – Nov 2028, running; coordinator UPM Madrid | First CDM iteration maps clinical variables to OMOP; text-to-SQL on OMOP databases [41] | University of Twente (Enschede); IKNL (terminated) [41] | Strong |
| ImmUniverse (853995, IMI2) | Jan 2020 – Jun 2026, ended; coordinator Humanitas | Four retrospective cohorts and the UC/AD prospective data transformed to OMOP CDM [42] | Radboudumc, Amsterdam UMC, Erasmus MC [42] | Strong |
| HemaFAIR (101159589, Horizon Europe) | Jul 2024 – Jun 2027, running; coordinator Cyprus Institute of Neurology and Genetics | "initiated OMOP CDM mapping" for rare haematological diseases [43] | LUMC, Amsterdam UMC [43] | Medium |
| PRIME-ROSE (101104269, Horizon Europe) | Jul 2023 – Jun 2028, running; coordinator Oslo University Hospital | "OMOP-model-based data-sharing platform" for DRUP-like trial data [44] | LUMC (EC €1.81M), NKI-AVL, Radboudumc (associated partner) [44] | Medium |
| iPROLEPSIS (101095697, Horizon Europe) | Jan 2023 – Dec 2027, running; coordinator AUTh | Retrospective PsA cohorts harmonised into the OMOP CDM (which cohorts are Dutch is to confirm) [45] | Erasmus MC, Stichting CICERO (Rotterdam, terminated) [45] | Medium |
| ProCAncer-I (952159, H2020) | Oct 2020 – Mar 2025, ended; coordinator FORTH | Extended OMOP-CDM for imaging metadata (MI-CDM) and takes part in OHDSI [46] | Radboudumc (Radboud University terminated) [46] | Medium |
| REALM (101095435, Horizon Europe) | Jan 2023 – Dec 2026, ending; coordinator Maastricht University | CORDIS lists five OHDSI Europe Symposium 2024/2025 contributions on OMOP (COPD AI models on OMOP data, OMOP model cards, an OMOP vocabulary mapping pipeline) [47] | Maastricht University (coordinator), Yaghma B.V. (Delft) [47] | Medium (which partner's data is in OMOP is to confirm) |
| LUCIA (101096473, Horizon Europe) | Jan 2023 – Dec 2026, ending; coordinator Technion | Health data platform "aligned with the OMOP Common Data Model" [48] | Yaghma B.V. (Delft) [48] | Weak for NL |
| Weaker, one OMOP publication or mention | — | EuCanImage (952103; Maastricht University, Erasmus MC), TeamPerMed (101060011; Erasmus MC, EUR), ORCHESTRA (101016167; UMCG), VALUE-Dx (820755; UMCU, UMCG, ZonMw), EU-PEARL (853966; Erasmus MC, EATRIS), SEARCH (101172997; Corsano Health) [38] | — | Weak |

## 5. Corrections to existing map entries (spotted in passing)

- **CAPABLE** (875052) ended on 31 Jan 2024 (CORDIS status CLOSED). The map shows "Running". Its CORDIS report describes a "Data Platform" giving "a persistent data layer using the OMOP Common Data Model", which answers the map's open question on whether CAPABLE used OMOP (for the platform; Dutch data use still to confirm) [49].
- **OPTIMA** (101034347) ends 31 Mar 2027 per CORDIS search results [38]; the map just says "Running".
- **PREPARE** (101080288): CORDIS also lists the European Society of Physical and Rehabilitation Medicine (Stichting ESPRM, Rotterdam) as an associated partner, not on the map [50].
- **EHDEN Foundation** (Rotterdam) is not on the map as an organisation, although the EHDEN initiative is. It is a GREG beneficiary [11].

## 6. New organisations for the map

Priority (clear OMOP role):

| Organisation | City | Suggested category | Why | Source |
|---|---|---|---|---|
| EHDEN Foundation | Rotterdam | infra | GREG partner for federated RWD and OMOP; legal home of the EHDEN network | [11][13] |
| EAU / EAU UroEvidenceHub (Stichting European Urological Foundation) | Arnhem | umbrella or reg | Coordinated PIONEER (OMOP/OHDSI platform); hosts PIONEER+ | [4][6] |
| Maastricht University (separate from MUMC+) | Maastricht | umc or reg | SOPHIA (Maastricht Study in OMOP); coordinator of REALM (OMOP work) | [9][10][47] |
| Rijnstate | Arnhem | hosp | ONCOVALUE hospital harmonising its data to OMOP | [39] |
| PALGA (already on the map, status "none") | — | reg | Affiliated entity in CancerWatch (OMOP pilots in WP6); suggest status "engaged" (to confirm) | [26][28] |
| University of Twente | Enschede | reg | PROTECT-CHILD (OMOP CDM, text-to-SQL) | [41] |

Second tier (partner in an OMOP project; own OMOP role unclear): Nicolab (Amsterdam), Trianect (Utrecht), EATRIS ERIC (Amsterdam) in UMBRELLA [20]; GetReal Institute, EUPATI (both Utrecht) and Erasmus University Rotterdam in GREG [11]; MLC Foundation (Utrecht) in BigData@Heart [7]; PNO Life Sciences & Health (Rijswijk) in PIONEER and ONCOVALUE [4][39]; Nederlandse Obesitas Kliniek in SOPHIA [10]; TNO and Utrecht University in IDEA4RC [40]; Yaghma (Delft) in REALM and LUCIA [47][48].

Existing organisations that gain facts: Erasmus MC (PIONEER, SOPHIA, GREG coordinator, SYNTHIA, UMBRELLA, ImmUniverse), The Hyve (PIONEER platform, BigData@Heart, GREG), UMC Utrecht (BigData@Heart coordinator), Radboudumc (PIONEER, ImmUniverse, ProCAncer-I), LUMC (SYNTHIA, HemaFAIR, PRIME-ROSE), Amsterdam UMC (UMBRELLA, ImmUniverse, HemaFAIR), Philips (UMBRELLA), IKNL (CancerWatch WP6 lead, IDEA4RC), NKI (ONCOVALUE, PRIME-ROSE), IQVIA (ONCOVALUE), DHD (CancerWatch), Astellas (PIONEER), Medtronic (GREG; not on map).

## 7. Suggested new initiatives

1. **GREG**: members erasmus, hyve, +ehden-foundation (+eur, getreal, eupati if added); areas study, aware; status "Running; ends Apr 2030". Strongest candidate: Dutch-coordinated, OMOP-based federated analytics [11][12].
2. **UMBRELLA**: members amc, erasmus, philips (+nicolab, trianect, eatris); areas etl, study; status "Running; ends Sep 2029". Two Dutch UMCs harmonise stroke data to OMOP [20][21].
3. **SYNTHIA**: members lumc, erasmus; areas etl, study; status "Running; ends Aug 2029" [16][17].
4. **CancerWatch**: members iknl, palga, dhd; areas etl; status "Running; ends Aug 2028". OMOP pilots in an IKNL-led WP [24][26].
5. **SOPHIA**: members erasmus, +maastricht-university; areas etl, study; status "Ended Feb 2026". Worth noting for the Nederlandse Cohorten Consortium, because the Rotterdam Study and Maastricht Study already have OMOP versions [10].
6. **PIONEER**: members erasmus, radboud, hyve, astellas, +eau; areas etl, study; status "Ended Oct 2023; continues as PIONEER+ (EAU UroEvidenceHub)" [4][6].
7. **ONCOVALUE** (not on the collaborations page): members nki, iqvia, +rijnstate; areas etl, study; status "Running; ends Mar 2027" [39].
8. Optional, lower priority: BigData@Heart (ended 2023; umcu, hyve) [7]; PROTECT-CHILD (twente) [41]; ImmUniverse (radboud, amc, erasmus) [42].

## 8. Open questions

- SYNTHIA and UMBRELLA: what exactly do LUMC, Erasmus MC and Amsterdam UMC do, and are their nodes in OMOP yet? (The UMBRELLA period 1 report says the platform was still preparatory.)
- CancerWatch: which registries run the OMOP pilots in WP6, and is the Netherlands Cancer Registry (already in OMOP) one of them?
- GREG: which Dutch data partners will WP6 recruit, and what do The Hyve, GetReal Institute and EUR do?
- SOPHIA: does the federated OMOP database (including Maastricht Study, Rotterdam Study, NOK Discovery) live on after Feb 2026?
- PIONEER+: does the UroEvidenceHub still run the OMOP/OHDSI platform? The page read does not say.
- What MLC Foundation, Trianect and PNO actually do in these projects.
- HONEUR: any Dutch data partner? MIRACUM, FHIN, DigiOne, UHealthHub: OMOP facts rest on search snippets, not pages read.
- The CancerWatch grant number: CR-g-24-40 (ENCR) or 101219450 (EC portal link)?

## 9. Sources

1. OHDSI Europe, "Collaborations". https://www.ohdsi-europe.org/index.php/about/collaborations. Accessed 2026-12-03 (project grid not in the HTML).
2. OHDSI Europe, project list behind the collaborations page (loaded by /custom/main.js). https://www.ohdsi-europe.org/assets/json/projects.json. Accessed 2026-12-03.
3. CORDIS project records, read as JSON via `https://cordis.europa.eu/project/id/<grant>?format=json`. Accessed 2026-12-03.
4. CORDIS, PIONEER, grant 777492. https://cordis.europa.eu/project/id/777492. Accessed 2026-12-03.
5. EORTC, "Press release: Significant PIONEER milestone – first two datasets uploaded into the PIONEER big data platform", 19 Feb 2020. https://www.eortc.org/blog/2020/02/19/press-release-significant-pioneer-milestone-first-two-datasets-uploaded-into-the-pioneer-big-data-platform/. Accessed 2026-12-03.
6. EAU UroEvidenceHub, "PIONEER" (prostate-pioneer.eu redirects here). https://www.uro-evidencehub.com/pioneer/. Accessed 2026-12-03.
7. CORDIS, BigData@Heart, grant 116074 (including deliverable and publication list). https://cordis.europa.eu/project/id/116074. Accessed 2026-12-03.
8. CORDIS, BigData@Heart periodic reporting (seen only as a search summary; to confirm). https://cordis.europa.eu/project/id/116074/reporting. Accessed 2026-12-03.
9. CORDIS, SOPHIA, grant 875534. https://cordis.europa.eu/project/id/875534. Accessed 2026-12-03.
10. Delfin C et al., "A Federated Database for Obesity Research: An IMI-SOPHIA Study", Life 14(2):262, 2024 (full text read via Europe PMC). https://doi.org/10.3390/life14020262; https://pmc.ncbi.nlm.nih.gov/articles/PMC10890572/. Accessed 2026-12-03.
11. CORDIS, GREG, grant 101191967. https://cordis.europa.eu/project/id/101191967. Accessed 2026-12-03.
12. GREG, "Meet the Work Package: WP6". https://ihi-greg.eu/news/meet-the-work-package-wp6/. Accessed 2026-12-03.
13. EHDEN Foundation, "IHI-GREG" (no date shown). https://www.ehden.eu/?p=8584. Accessed 2026-12-03.
14. GREG project website, home page (WP leads; news item 24 Apr 2026 on the OHDSI Europe Symposium 2026). https://ihi-greg.eu/. Accessed 2026-12-03.
15. GREG, "Consortium" (partner logos, no roles or countries). https://ihi-greg.eu/consortium/. Accessed 2026-12-03.
16. SYNTHIA, "Partners". https://www.ihi-synthia.eu/synthia/partners. Accessed 2026-12-03.
17. CORDIS, SYNTHIA periodic reporting, period 1 (1 Sep 2024 – 31 Aug 2025). https://cordis.europa.eu/project/id/101172872/reporting. Accessed 2026-12-03.
18. CORDIS, SYNTHIA, grant 101172872. https://cordis.europa.eu/project/id/101172872. Accessed 2026-12-03.
19. IHI, SYNTHIA project factsheet. https://www.ihi.europa.eu/projects-results/project-factsheets/synthia. Accessed 2026-12-03.
20. CORDIS, UMBRELLA, grant 101172825. https://cordis.europa.eu/project/id/101172825. Accessed 2026-12-03.
21. ClinicalTrials.gov, NCT07924371, "UMBRELLA – Prospective Clinical Study" (read via the v2 API). https://clinicaltrials.gov/study/NCT07924371. Accessed 2026-12-03.
22. UMBRELLA project website, home page. https://umbrella-ihi.eu/. Accessed 2026-12-03.
23. CORDIS, UMBRELLA periodic reporting, period 1 (1 Oct 2024 – 30 Sep 2025). https://cordis.europa.eu/project/id/101172825/reporting. Accessed 2026-12-03.
24. CancerWatch, "Our work" (work packages and leads). https://cancerwatch.eu/our-work/. Accessed 2026-12-03.
25. CancerWatch, consortium: competent authorities (beneficiaries). https://cancerwatch.eu/categorias/1-beneficiaries/. Accessed 2026-12-03.
26. CancerWatch, consortium: affiliated entities. https://cancerwatch.eu/categorias/2-affiliates/. Accessed 2026-12-03.
27. European Commission, DG SANTE, "CancerWatch JA" project page. https://health.ec.europa.eu/non-communicable-diseases/cancer/europes-beating-cancer-plan-eu4health-financed-projects/projects/cancerwatch-ja_en. Accessed 2026-12-03. ENCR launch news also read: https://www.encr.eu/CancerWatch.
28. Oncologie Up-to-date, "CancerWatch wil kwaliteit en actualiteit van kankerdata verbeteren", 12 Dec 2025. https://www.oncologie.nu/nieuws/cancerwatch-wil-kwaliteit-en-actualiteit-van-kankerdata-verbeteren/. Accessed 2026-12-03.
29. PVClinical project website. https://pvclinical-project.eu/. Accessed 2026-12-03.
30. DigiOne project website. https://www.digione.fi/. Accessed 2026-12-03.
31. FHIN website. https://www.fhin.be/. Accessed 2026-12-03.
32. JMIR 2026 study on FHIN lung cancer OMOP mapping (search result only; to confirm). https://jmir.org/2026/1/e90246. Not read.
33. MIRACUM: website blocked automated access (https://www.miracum.org/). OMOP pilot from a search result (to confirm): https://pmc.ncbi.nlm.nih.gov/articles/PMC6178200. Not read.
34. HERON-UK, "Data partners". https://heron-uk.github.io/heron-uk/data_network/data_partners.html. Accessed 2026-12-03.
35. HONEUR: portal page empty for automated access (https://portal.honeur.org/). OMOP and Janssen facts from search results (to confirm): https://www.janssen.com/emea/our-focus/evolution-healthcare/real-world-evidence/honeur. Not read.
36. eHealth Hub for Cancer website (the UHealthHub link target). https://www.ehealth4cancer.ie/. Accessed 2026-12-03.
37. University of Limerick news on the hub's funding and OMOP (search result only; to confirm). https://www.ul.ie/news/new-data-and-digital-health-research-programme-at-ul-and-queens-to-tackle-future-cancer. Not read.
38. CORDIS search API, queries `contenttype='project' AND 'OMOP'`, `… 'OHDSI'`, `contenttype='result' AND 'OMOP'` and `… 'OHDSI'` (45 and 15 result hits). https://cordis.europa.eu/search?q=contenttype%3D%27result%27%20AND%20%27OMOP%27&format=json. Accessed 2026-12-03.
39. CORDIS, ONCOVALUE, grant 101095245, and periodic reporting (1 Jun 2024 – 30 Nov 2025). https://cordis.europa.eu/project/id/101095245 and https://cordis.europa.eu/project/id/101095245/reporting. Accessed 2026-12-03.
40. CORDIS, IDEA4RC, grant 101057048, and reporting. https://cordis.europa.eu/project/id/101057048/reporting. Accessed 2026-12-03.
41. CORDIS, PROTECT-CHILD, grant 101137423, and reporting. https://cordis.europa.eu/project/id/101137423/reporting. Accessed 2026-12-03.
42. CORDIS, ImmUniverse, grant 853995, and reporting. https://cordis.europa.eu/project/id/853995/reporting. Accessed 2026-12-03.
43. CORDIS, HemaFAIR, grant 101159589, and reporting. https://cordis.europa.eu/project/id/101159589/reporting. Accessed 2026-12-03.
44. CORDIS, PRIME-ROSE, grant 101104269, and reporting. https://cordis.europa.eu/project/id/101104269/reporting. Accessed 2026-12-03.
45. CORDIS, iPROLEPSIS, grant 101095697, and reporting. https://cordis.europa.eu/project/id/101095697/reporting. Accessed 2026-12-03.
46. CORDIS, ProCAncer-I, grant 952159, and reporting. https://cordis.europa.eu/project/id/952159/reporting. Accessed 2026-12-03.
47. CORDIS, REALM, grant 101095435 (publication list). https://cordis.europa.eu/project/id/101095435. Accessed 2026-12-03.
48. CORDIS, LUCIA, grant 101096473, and reporting. https://cordis.europa.eu/project/id/101096473/reporting. Accessed 2026-12-03.
49. CORDIS, CAPABLE, grant 875052, and reporting. https://cordis.europa.eu/project/id/875052/reporting. Accessed 2026-12-03.
50. CORDIS, PREPARE, grant 101080288. https://cordis.europa.eu/project/id/101080288. Accessed 2026-12-03.
