# HRDS (Health Research Data Space Zuidwest-Nederland)

**Full name:** Health Research Data Space (HRDS) Zuidwest-Nederland [1][2][3]. Health-RI also writes "HRDS Rotterdam" [6], and the hrds.nl researchers page once writes "Health Research Data Services" [4]. The main name on hrds.nl, BeterKeten and Health-RI is "Health Research Data Space".

**In one line:** A regional health data network of the six BeterKeten hospitals in greater Rijnmond (Rotterdam, Dordrecht and surroundings), started in May 2024 and coordinated by Stichting BeterKeten. It aims to make routine hospital care data (EHR data) safely reusable for research, through a federated set-up in which data stays at each hospital [1][2][5].

Last researched: 3 December 2026
*Compiled by a Claude subagent. Verify before publishing.*

---

## How we confirmed this is the right "HRDS"

- The acronym HRDS has a dedicated website (hrds.nl) that names the BeterKeten hospitals, including the three hospitals on the map (Albert Schweitzer, Maasstad, Franciscus) and Erasmus MC [1][3].
- The BeterKeten governance page names the first four partners that build the infrastructure: Albert Schweitzer Ziekenhuis, Erasmus MC, Maasstad and Franciscus Gasthuis & Vlietland [5]. This matches the four organisations in the map text (OKR 1 team, feedback sheet, 30 Nov 2026).
- No other Rotterdam-region initiative called HRDS was found.

## 1. Key facts

| Item | Value | Source |
|---|---|---|
| Full name | Health Research Data Space (HRDS) Zuidwest-Nederland | [1][2][3] |
| Type | Regional data hub ("regionaal dataknooppunt") and research programme of BeterKeten | [3][7] |
| Coordinator | Stichting BeterKeten (Rotterdam), a governance partnership and project office of six hospitals, founded 2011. It "facilitates and coordinates" HRDS | [2][8] |
| Members | The six BeterKeten hospitals: Albert Schweitzer Ziekenhuis, Erasmus MC, Franciscus Gasthuis & Vlietland, Maasstad Ziekenhuis, Ikazia Ziekenhuis, IJsselland Ziekenhuis | [5][8] |
| Active build partners | First four: Albert Schweitzer, Erasmus MC, Maasstad, Franciscus. Ikazia and IJsselland to join "as soon as possible" | [5][7] |
| Start | Letter of intent signed 22 May 2024 in Rotterdam by the hospital boards and research deans | [2][9] |
| Pilot with Health-RI | Agreement between HRDS (represented by BeterKeten), the STZ hospitals in Groot-Rijnmond and Health-RI for a shared regional data steward. Health-RI news dated 24 July 2025 | [6][10] |
| Data steward | Started January 2026, working for the four pilot hospitals (one day a week in each of Albert Schweitzer, Franciscus and Maasstad, per the vacancy) | [11][12] |
| Steering group chair | Prof. Angelique Weel-Koenders (also "kwartiermaker"). Programme leader: Dr. Natalie Terzikhan. Programme secretary/director: Marlise Schouten (BeterKeten) | [3][5] |
| Website | https://hrds.nl/ | [1] |
| Funding | Not stated. hrds.nl says HRDS funds and facilitates research talent (PhDs) via Stichting BeterKeten [4]. BeterKeten's own funding source is not stated [8]. To confirm | [4][8] |
| Status (Dec 2026) | Building. The March 2025 FAQ put HRDS in phase 2 of 3 (initiation, elaboration, implementation) and expected implementation to start "in September" (2025) [7]. In Sept 2026 STZ reported the short-term goals as an overall HRDS data-reuse contract between the four hospitals and an HRDS access portal [12]. The researcher application committee is in a pilot phase [4] | [4][7][12] |

## 2. What it is

- A regional collaboration that makes routine care data from the hospitals available for scientific research and innovation, with shared governance and privacy safeguards [1][3].
- The stated aim is "valuable care": care that is less burdensome for the patient and the care system, and less low-value care ("niet-zinnige zorg") [2][3][4].
- Four working groups: agreements and support; research projects; privacy and regulation; technical infrastructure [5].
- Governance: a steering group (a board member and a research dean from each hospital, plus a BeterKeten programme secretary and **a project coordinator from Erasmus MC**), a coordination team, a sounding board and each hospital's own constituency [5].
- For researchers: one application to one regional HRDS committee instead of separate applications per hospital (pilot phase); access to data from their own work environment, inside a secure digital research environment; support with methods, data quality and PhD trajectories [4].
- Data: real-world data from the hospitals' EHRs and registration systems [7]. "In principle everything you can find in an EHR" [12]. The focus for now is retrospective research [7].
- Federated approach: "data stays at the source and is not stored centrally". Exchange runs through Data and Research Environments (DREs) [7].

## 3. How it uses OMOP / OHDSI

**Stated in sources:**
- The 2025 vacancy for the HRDS data steward asks for familiarity with "metadata, FAIR and OMOP" [11]. This is the only public source we found that mentions OMOP in connection with HRDS.
- The hrds.nl "Over ons" page promises researchers "standardised and well-documented care data" but names no data model [3].

**Not found (to confirm):**
- No public source says HRDS uses the OMOP CDM as its common data model, or that Erasmus MC helps the other hospitals map to OMOP. The map's statement rests on the OKR 1 team (feedback sheet, 30 Nov 2026) only.
- No source names the DRE or platform, the OHDSI tools used, or the CDM version.
- No OHDSI Europe or Global symposium abstract, OHDSI forum post or LinkedIn post about HRDS was found.
- No per-hospital OMOP progress was found for Albert Schweitzer, Maasstad or Franciscus. No OMOP vacancies at these three hospitals were found [search, 3 Dec 2026].

**Context (inferred, not HRDS-specific):** Erasmus MC's Department of Medical Informatics leads EHDEN and the OHDSI Europe chapter and has OMOP expertise [13]. Erasmus MC also recruited a data engineer for its own "OMOP research database" in 2025 [14]. That makes the map's description plausible, but it is not a source for HRDS itself.

## 4. Dutch partners and roles

| Organisation | City | EHR | Role in HRDS | Source |
|---|---|---|---|---|
| Erasmus MC | Rotterdam | HiX (ChipSoft), contract signed early 2016, go-live planned mid-2017 [15] | One of the first four build partners. Supplies the project coordinator on the steering group. Its board chair signed the letter of intent. Role in OMOP mapping for the others: to confirm (feedback sheet only) | [2][5][15] |
| Albert Schweitzer Ziekenhuis | Dordrecht (also Zwijndrecht, Sliedrecht) | HiX likely: it is one of eleven Rotterdam-region institutions that "can all look into each other's EHR (HiX)" [16]. Not confirmed by an ASZ source; to confirm | First four build partners; data steward one day a week | [5][11][16] |
| Maasstad Ziekenhuis | Rotterdam | HiX (ChipSoft), one shared EHR with Ikazia, Spijkenisse MC and Van Weel-Bethesda in the Zorg op Zuid cooperation (planned for 2017 per a July 2017 article [17]). A search snippet says the switch was on 6 Oct 2017 and that Maasstad hosts it; to confirm | First four build partners; data steward one day a week | [5][11][17] |
| Franciscus Gasthuis & Vlietland | Rotterdam / Schiedam | HiX (ChipSoft), chosen Dec 2015 [18] | First four build partners; data steward one day a week. Its board chair (Niels Honig) chairs BeterKeten and signed the Health-RI agreement | [5][6][18] |
| Ikazia Ziekenhuis | Rotterdam | HiX (shared Zorg op Zuid EHR) [17] | BeterKeten member; to join "as soon as possible" | [5][17] |
| IJsselland Ziekenhuis | Capelle aan den IJssel | HiX likely (one of the eleven HiX-sharing institutions) [16]; to confirm | BeterKeten member; to join "as soon as possible". Its director (Ruud Nellen) co-signed the Health-RI agreement | [5][6][16] |
| Stichting BeterKeten | Rotterdam | n/a | Coordinates and facilitates HRDS; employs the data steward | [2][8][11] |
| Health-RI | national | n/a | Partner in the data-steward pilot; EHDS preparation | [6][10] |
| STZ (Samenwerkende Topklinische Ziekenhuizen) | national | n/a | Party to the pilot for the STZ hospitals in Groot-Rijnmond | [6][12] |

**Long-term candidates (not members yet):** organisations from primary and secondary care, such as regional care and welfare partners, GP groups, Spijkenisse Medisch Centrum and Van Weel-Bethesda Ziekenhuis [5]. Both of the latter two already use the shared Zorg op Zuid HiX [17].

**Why EHRs matter:** All four build partners appear to run ChipSoft HiX [15][16][17][18]. A single HiX-to-OMOP ETL could therefore be reused across the region, and Erasmus MC's experience with its own HiX data would transfer directly. This is an inference; to confirm with HRDS.

## 5. Status and timeline

| Date | Event | Source |
|---|---|---|
| 2011 | Stichting BeterKeten founded | [8] |
| 22 May 2024 | Letter of intent for HRDS signed by the six BeterKeten hospitals; first results expected in 2025 | [2][9] |
| 7 Mar 2025 | FAQ (BeterKeten call): HRDS in phase 2 of 3; implementation phase expected to start in September (2025); federated, DRE-based | [7] |
| 2025 | Vacancy for HRDS data steward (mentions OMOP) | [11] |
| 24 Jul 2025 | Health-RI news on the pilot agreement (HRDS / BeterKeten, STZ, Health-RI) for a shared regional data steward | [6] |
| Jan 2026 | Data steward starts for the four hospitals | [12] |
| 11 Sep 2026 | STZ article: next goals are an overall HRDS contract on data reuse between the 4 hospitals and an HRDS access portal | [12] |

## 6. Links to other initiatives

- **Health-RI:** Pilot partner (shared data steward) [6]. hrds.nl says HRDS works with national initiatives such as Health-RI and future HDAB (health data access body) structures [3]. Whether HRDS is (or will be) a formal Health-RI regional node: to confirm.
- **EHDS:** The data steward helps prepare for EHDS implementation [6]. The FAQ says the further development of the federated model depends on national initiatives and the EHDS [7].
- **EHDEN, DARWIN EU, OHDSI Europe:** No link found in any HRDS source. The only connection is indirect, through Erasmus MC (EHDEN coordinator, DARWIN EU coordination centre) [13].
- **Zorg op Zuid / regional HiX data availability:** Separate from HRDS, but relevant: eleven Rotterdam-region institutions can view each other's HiX records [16][17]. This is for care, not research.

## 7. Suggested map changes

- **Name:** "HRDS (Health Research Data Space Zuidwest-Nederland)".
- **Description (suggested):** "Regional health data space of the six BeterKeten hospitals around Rotterdam, started in May 2024 and coordinated by Stichting BeterKeten. Albert Schweitzer Ziekenhuis (Dordrecht), Erasmus MC, Maasstad Ziekenhuis and Franciscus Gasthuis & Vlietland (Rotterdam) are building the first shared, federated data environment; Ikazia and IJsselland are to follow. A pilot with Health-RI and STZ funds a shared regional data steward (since January 2026). Erasmus MC helps the hospitals get their data into OMOP (OKR 1 team, feedback sheet, 30 Nov 2026)."
- **Members:** add Ikazia Ziekenhuis and IJsselland Ziekenhuis as members that join later; add Stichting BeterKeten as coordinator; Health-RI as pilot partner.
- **Support areas:**

| Support area | Fit | Reason |
|---|---|---|
| Mapping & ETL | Yes (keep) | Feedback sheet says Erasmus MC helps with OMOP mapping; vacancy names OMOP [11]. All four build partners appear to use HiX, so a shared HiX ETL is an obvious fit |
| Awareness & education | Yes (keep) | New data steward, researcher support and PhD trajectories [4][11] |
| Infrastructure & tools | Probably (add, to confirm) | Federated DREs and a planned access portal [7][12] |
| Primary–secondary data use / governance | Probably (add, to confirm) | Shared HRDS contract, single application committee, EHDS preparation [4][6][12] |

- **Status:** Building (pilot phase).
- **Open questions (for the map):**
  - Is OMOP the agreed HRDS data model, and who does the ETL (Erasmus MC, each hospital, or a vendor)?
  - How far along is each hospital with the OMOP mapping?
  - Which DRE/platform is used?

## 8. Open questions / gaps

- No public source confirms OMOP as the HRDS data model; only a vacancy mentions OMOP [11]. Ask HRDS (programme leader or data steward) directly.
- Per-hospital OMOP progress is unknown for all four build partners.
- Albert Schweitzer's and IJsselland's EHR (HiX) is inferred from the ChipSoft article, not confirmed per hospital [16].
- Funding of HRDS and of BeterKeten is not stated; the Health-RI pilot funding is not stated [6][8].
- Whether the "implementation phase" did start in September 2025 is not confirmed; the Sept 2026 STZ article still lists the HRDS contract and portal as goals [7][12].
- Name variants (Space / Services; Zuidwest-Nederland / Rotterdam) [4][6].
- We did not find HRDS at OHDSI Europe 2026 (Rotterdam) or in OHDSI community calls.

## 9. Sources

1. HRDS website, home. https://hrds.nl/home (accessed 3 Dec 2026)
2. BeterKeten, "Startschot voor Health Research Data Space (Zuidwest-Nederland)" (22 May 2024). https://beterketen.nl/startschot-voor-health-research-data-space (accessed 3 Dec 2026). Same text at https://hrds.nl/startschot-hrds
3. HRDS website, Over ons. https://hrds.nl/over-ons (accessed 3 Dec 2026)
4. HRDS website, Onderzoekers. https://hrds.nl/onderzoekers (accessed 3 Dec 2026)
5. BeterKeten, "Governance HRDS - Health Research Data Space". https://beterketen.nl/health-research-data-space/governance (accessed 3 Dec 2026)
6. Health-RI news, "Versterking datagedreven zorgonderzoek door bundeling krachten" (24 Jul 2025). https://www.health-ri.nl/nieuws/versterking-datagedreven-zorgonderzoek-door-bundeling-krachten (accessed 3 Dec 2026). Same item on hrds.nl: https://hrds.nl/versterking-datagedreven-zorgonderzoek-door-bundeling-krachten
7. BeterKeten, "Wat is de Health Research Data Space?" FAQ for the BeterKeten call (PDF, file dated 7 Mar 2025). https://beterketen.nl/files/wetenschap/faqs-hrds-beterketen-call.pdf (accessed 3 Dec 2026)
8. BeterKeten, Over ons. https://beterketen.nl/over-ons (accessed 3 Dec 2026)
9. ICT&health, "Health Research Data Space van start voor doeltreffende zorg" (3 Jun 2024). https://www.icthealth.nl/nieuws/health-research-data-space-van-start-voor-doeltreffende-zorg (accessed 3 Dec 2026)
10. HRDS website, Uitgelicht (news list). https://hrds.nl/nieuws (accessed 3 Dec 2026)
11. BeterKeten, "Vacature datasteward HRDS" (2025). https://beterketen.nl/vacature-datasteward-hrds (accessed 3 Dec 2026)
12. STZ, "Data delen is de toekomst: niets doen is geen optie" (11 Sep 2026). https://www.stz.nl/nieuws/data-delen-is-de-toekomst-niets-doen-is-geen-optie/ (accessed 3 Dec 2026)
13. Erasmus MC, Department of Medical Informatics. https://www.erasmusmc.nl/en/research/departments/medical-informatics (seen in search results 3 Dec 2026; not read in full)
14. Erasmus MC vacancy, "Data Engineer OMOP Research database" (closed 25 Mar 2025). https://werkenbijerasmusmc.nl/en/vacancy/1151687/data-engineer-omop-research-database-683 (seen in search results 3 Dec 2026; not read in full)
15. Dutch IT Channel, "Erasmus MC en ChipSoft tekenen EPD-samenwerkingscontract" (4 Apr 2016). https://www.dutchitchannel.nl/news/52734/erasmus-mc-en-chipsoft-tekenen-epd-samenwerkingscontract (accessed 3 Dec 2026)
16. ChipSoft news, "Grootschalige databeschikbaarheid binnen elf samenwerkende ziekenhuizen" (undated; mentions 2024 targets). https://www.chipsoft.com/nl-nl/nieuws/grootschalige-databeschikbaarheid-binnen-elf-samenwerkende-ziekenhuizen (accessed 3 Dec 2026)
17. Computable, "Nominatie voor ZiZo!-zorginformatiesysteem" (3 Jul 2017). https://www.computable.nl/?p=65549 (accessed 3 Dec 2026)
18. Consultancy.nl, "Franciscus Gasthuis & Vlietland kiest nieuw EPD-systeem" (28 Dec 2015). https://www.consultancy.nl/nieuws/11617/franciscus-gasthuis-vlietland-kiest-nieuw-epd-systeem (accessed 3 Dec 2026)
