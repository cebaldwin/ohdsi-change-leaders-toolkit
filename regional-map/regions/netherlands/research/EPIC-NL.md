# Epic in the Netherlands and Epic → OMOP

Research note for the OMOP Landscape NL map (OKR 1). Started 4 Dec 2026. Public sources only.
Every fact has a source and the date it was read. "Page read" means the page itself was opened;
"snippet" means the fact comes only from a search-result summary and should be checked before it
goes on the map. Prompted by a reviewer's note that Epic is missing from the map.

Name clash to keep in mind: **EPIC-NL** on the map (RIVM, NCC) is a population cohort (European
Prospective Investigation into Cancer), not the Epic EHR. Keep the two apart in labels and search.

## Summary

- Epic is the second EHR vendor in Dutch hospitals: about 14% of the market against ChipSoft's 71%
  on 1 Jan 2024, about 11 hospitals (M&I/Partners inventory via Computable, page read).
- Epic UMCs: **Radboudumc** (since 2013), **Amsterdam UMC** (AMC 2015, VUmc 2016), **UMCG** (contract
  2015, live about 2017) and **Maastricht UMC+** (live 29 Nov / 1 Dec 2024). UMC Utrecht, LUMC and
  Erasmus MC use ChipSoft (HiX), not Epic.
- Epic general hospitals: St. Antonius (Oct 2017), ETZ (Mar 2018), OLVG, Spaarne Gasthuis, Amphia,
  St Jansdal, Ziekenhuis Amstelland (2022, on Amsterdam UMC's install), Frisius MC (formerly MCL).
  Ommelander Ziekenhuis and Treant are joining UMCG's Epic; the appeal court allowed this in Apr 2026.
- **Dutch Epic → OMOP work:** almost nothing public. The only trace is one OHDSI forum post (Sep 2025)
  by a user who is "converting clarity data to OMOP CDM for our hospital in Amsterdam" (hospital not
  named, so Amsterdam UMC or OLVG). No Dutch paper, abstract, GitHub repo or EHDEN listing ties
  Epic data to OMOP. The map already has the planned "Reusable HiX and Epic pipelines" (Erasmus MC,
  Amsterdam UMC, SEIN), which is the right home for this.
- **International pipelines exist and are reusable:** Epic has no turnkey OMOP export that I could
  find, but US sites share Clarity and Caboodle → OMOP code through Epic's customer forum UserWeb
  (Corewell Health, CDM v5.4, v6 code for both Clarity and Caboodle, Apr 2026), and UT Southwestern
  builds OMOP inside Caboodle with Epic's own ETL framework (25 CDM tables, updated daily). Stanford,
  UCSF, UC Davis and Rochester run Clarity → OMOP. Dutch Epic hospitals could reuse the UserWeb code.
- **Epic NL and policy bodies:** no public link found between Epic and OHDSI, Health-RI or the EHDS
  secondary-use work. Epic's Dutch interoperability page lists Nictiz standards for care exchange,
  not research.

## Dutch hospitals on Epic

| Hospital | Epic since / go-live | Source (read 4 Dec 2026) | Evidence |
|---|---|---|---|
| Radboudumc (Nijmegen) | Go-live 27 Oct 2013 (programme started 2012) | TED tender notice https://ted.europa.eu/en/notice/109012-2013/pdf ; TU/e project page https://tue.nl/studeren/graduate-school/engd-clinical-informatics/opleiding-tot-klinisch-informaticus/ontwerpprojecten/next-gen-imaging-workflow-and-speech-recognition ; CWZ article 20 Dec 2016: "Het ziekenhuis wilde overgaan op Epic-software, omdat het Radboudumc daar ook mee werkt." https://www.computable.nl/?p=248778 | Go-live date: snippet. Epic use: page read (Computable) |
| Amsterdam UMC, location AMC | Live 25 Oct 2015; AMC and VUmc chose Epic together in Oct 2013 | Computable https://www.computable.nl/?p=67294 and https://www.computable.nl/?p=154656 | Snippet |
| Amsterdam UMC, location VUmc | Live 13 Mar 2016 | Same as above | Snippet |
| UMCG (Groningen) | Contract after a 2015 European tender, runs to at least 2029; due to be live end 2017; "sinds 2015 door het UMCG wordt gebruikt" | Dutch IT Channel 22 Apr 2026 https://www.dutchitchannel.nl/news/730331/chipsoft-verliest-hoger-beroep-over-regionaal-patiëntendossier ; court news https://www.rechtspraak.nl/organisatie-en-contact/organisatie/gerechtshoven/gerechtshof-arnhem-leeuwarden/nieuws/groninger-ziekenhuizen-hoeven-elektronisch-patientendossier-niet-opnieuw-aan-te-besteden ; Computable https://www.computable.nl/?p=154757 | Contract: page read (Dutch IT Channel). Exact go-live: not found (snippet says end 2017) |
| Maastricht UMC+ | Chose Epic 28 Mar 2023, replacing SAP/Cerner and other systems; switch on 29 Nov 2024 (announced) / "Op 1 december heeft het Maastricht UMC+ de overstap gemaakt" (ICT&health, 6 Dec 2024) | Computable https://www.computable.nl/?p=163522 ; Security.NL 13 Nov 2024 https://www.security.nl/posting/865899/ ; ICT&health https://www.icthealth.nl/nieuws/digitale-zorg-parnassia-nieuw-epd-mumc-en-bestuurswisselingen | Page read. Note: the map says "Moving to Epic"; MUMC+ has been live since late Nov 2024 |
| St. Antonius Ziekenhuis (Nieuwegein/Utrecht) | Live night of 12–13 Oct 2017 | Computable 24 Oct 2017 https://computable.nl/2017/10/24/wachttijd-st-antonius-neemt-toe-na-overstap-op-epic | Page read |
| ETZ (Elisabeth-TweeSteden, Tilburg) | Live 31 Mar 2018 | Smarthealth https://smarthealth.live/2017/11/02/elisabeth-tweesteden-ziekenhuis-etz-epd-patientenportaal ; Epic news https://www.epic.com/epic/post/elisabeth-tweesteden-hospital-implements-bi-directional-integration-with-infusion-pumps/ | Snippet |
| OLVG (Amsterdam) | Date not found | Radboudumc referrals news, 3 Jun 2025 (lists OLVG among "Epic-ziekenhuizen") https://www.radboudumc.nl/verwijzers/nieuws/tweedelijns-verwijzingen-via-epd-voor-alle-specialismen-beschikbaar ; OLVG FAQ https://olvg.nl/en/your-visit-to-olvg/frequently-asked-questions-about-medical-data/ | Page read (Radboudumc) |
| Spaarne Gasthuis (Haarlem/Hoofddorp) | Date not found | Radboudumc referrals news (as above) | Page read |
| St Jansdal (Harderwijk/Lelystad) | Date not found | Radboudumc referrals news (as above); job ad "EPD Databasebeheerder (EPIC)" https://magnet.me/nl-NL/vacature/1024986/epd-databasebeheerder-epic----autorisatiebeheerder--smartaim- | Page read (Radboudumc) |
| Ziekenhuis Amstelland (Amstelveen) | 2022, from SAP/Cerner, "als onderdeel van de installatie van AUMC" | M&I/Partners inventory via Dutch IT Channel https://www.dutchitchannel.nl/news/419338/epd-marktinventarisatie-ziekenhuizen-2024-consolidatie-epd-markt-zet-door | Page read |
| Frisius MC (MCL Leeuwarden + Tjongerschans Heerenveen, merged 1 Jan 2025) | MCL on Epic (date not found); one shared EHR for both locations is planned, date not set | Radboudumc referrals news lists MCL as Epic; Skipr on the merger https://skipr.nl/nieuws/fusie-tjongerschans-met-mcl-definitief-nieuwe-naam-frisius ; M&I expected "confrontatie" Epic vs ChipSoft if they pick one EHR https://www.computable.nl/?p=328322 | MCL Epic: page read. Tjongerschans vendor and the shared-EHR choice: not found |
| Amphia (Breda) | Date not found | On the 2025 Dutch Epic user-group (UGM) programme committee https://2025.epicugm.nl/programmacommissie/ ; Emerce: first hospital to link Epic to community pharmacies https://www.emerce.nl/nieuws/eerste-ziekenhuis-koppeling-tussen-epd-systemen-apotheken | UGM page read; Emerce snippet |
| Ommelander Ziekenhuis Groningen, Treant (Emmen, Hoogeveen, Stadskanaal) | Joining UMCG's Epic; appeal court (Arnhem-Leeuwarden) ruled in Apr 2026 that no new tender is needed; completion early 2027 | Dutch IT Channel 22 Apr 2026 (as above); "early 2027": search snippet only | Ruling: page read. 2027: snippet |

Not Epic (for completeness, to stop repeat checks): UMC Utrecht and LUMC signed with ChipSoft in 2011
(https://www.computable.nl/?p=65831, snippet); Erasmus MC went live on HiX on 23 Jun 2017
(https://www.chipsoft.com/en/news/largest-dutch-hospital-takes-next-step-in-healthcare-innovation/, snippet).
CWZ (Nijmegen) chose HiX over Epic in 2016 (Computable, page read). Antoni van Leeuwenhoek, Catharina,
Isala and Rijnstate: vendor not checked (not found in this search; believed ChipSoft, unverified).

Market context: "Op de epd-markt is Chipsoft de dominante leverancier met een marktaandeel van 71
procent, gevolgd door het Amerikaanse Epic (14 procent) en het Duitse Nexus (11 procent)", figures for
1 Jan 2024 from M&I/Partners (Computable, 24 Jan 2024, https://www.computable.nl/?p=328322, page read).
The count of 11 Epic hospitals comes from a search summary of the same inventory (snippet). No 2025
or 2026 edition found.

Dutch Epic user community: the 2025 Epic UGM NL programme committee has members from Amsterdam UMC,
Amphia, ETZ, Frisius MC, OLVG, Radboudumc, Spaarne Gasthuis, St. Antonius, St Jansdal, UMCG, MUMC,
"Epic Vereniging Nederland" (user association) and Epic itself (https://2025.epicugm.nl/programmacommissie/,
page read). The page does not mention OMOP, research data or secondary use.

## Dutch Epic→OMOP work

- **OHDSI forum, 16 Sep 2025:** user "Dagmar" in the EHR data to OMOP CDM Work Group thread: "I am
  converting clarity data to OMOP CDM for our hospital in Amsterdam."
  https://forums.ohdsi.org/t/ehr-data-to-omop-cdm-work-group/5222?page=14 (page read). Clarity is
  Epic's reporting database, so this is Epic data. The hospital is not named; the Amsterdam Epic
  hospitals are Amsterdam UMC and OLVG (Amstelland runs on Amsterdam UMC's install). CDM version not
  stated. Weak evidence for the map: one forum post, no organisation.
- **Amsterdam UMC's public OMOP work is not from Epic:** AmsterdamUMCdb (ICU database) has an open
  ETL to OMOP CDM 5.4 (AMSTEL, https://amsterdamumc.github.io/AMSTEL, snippet), and dementia cohorts were
  harmonised to OMOP (https://pure.amsterdamumc.nl/ws/files/150102839/Data-harmonization-and-federated-learning-for-multi-cohort-dementia-research-using-the-omop-common-data-model.pdf, snippet). Both are already on the map.
- **UMCG, Radboudumc, MUMC+, St. Antonius, OLVG, ETZ:** no public Epic → OMOP work found (searches
  "UMCG OMOP Epic Caboodle", "Radboudumc OMOP CDM Epic", "OMOP Epic Amsterdam UMC OR UMCG OR
  Radboudumc OR Maastricht UMC OR OLVG OR St. Antonius"). Not found online.
- **OHDSI Europe symposium abstracts, EHDEN, GitHub:** no Dutch Epic → OMOP abstract found; GitHub
  search for "epic omop", "clarity omop", "caboodle omop" returned only small personal or synthetic
  demo repos, none Dutch (gh search, 4 Dec 2026).
- **Known only from the OHDSI NL meeting (already on the map):** Erasmus MC plans reusable HiX and
  Epic building blocks with Amsterdam UMC (map item "pipeline", 2027); UMCG uses Epic and has the shared
  Z-Index mapping; MUMC+ is on Epic. Whether UMCG or MUMC+ feed their OMOP data for the IBD pilot
  from Epic, and from Clarity or Caboodle, is not public.

## Reusable Epic→OMOP pipelines (international)

- **No Epic product export to OMOP found.** No Epic press release or documentation on a native
  OMOP output was found; Epic Cosmos (Epic's pooled US dataset) does not allow row-level export and
  no OMOP format is mentioned (searches; Cosmos description via https://www.sgim.org/resource/cosmos/,
  snippet). Not found online.
- **Caboodle, inside Epic's ETL framework (UT Southwestern, "OMOP Anywhere", OHDSI 2023):** 25 OMOP
  CDM tables built as custom Caboodle Data Model Components, in a custom schema, leaving Epic-released
  code untouched; condition_occurrence of >200M rows refreshed daily in under an hour; "Caboodle DMC
  migration to another health system mirrors the migration process between local environments."
  https://www.ohdsi.org/wp-content/uploads/2023/10/10-Willett-BriefReport.pdf (page read). Extended to
  Texas Health Resources (AMIA 2025: DQD scores 97% and 98%, weekly and daily refresh)
  https://amia.secure-platform.com/symposium/gallery/rounds/82021/details/20157 (page read).
- **Clarity and Caboodle, shared on Epic UserWeb (Corewell Health, formerly Spectrum Health):**
  Clarity → OMOP code rewritten as SELECT-only modules in Dec 2022
  https://forums.ohdsi.org/t/epic-clarity-to-omop-the-spectrum-code-reboot/17886 (page read); Apr 2026
  "OMOP VI: The Undiscovered Caboodle": validated across all 16 OMOP CDM v5.4 domains, Caboodle
  recommended for production, "We've posted version 6 code for both Caboodle AND Clarity" on Epic
  UserWeb https://forums.ohdsi.org/t/omop-vi-the-undiscovered-caboodle/25210 (page read). UserWeb is
  open only to Epic customers, so Dutch Epic hospitals can reach it.
- **Clarity → OMOP at US academic centres:** Stanford STARR-OMOP from two Epic Clarity instances, CDM
  v5.3.1 (https://starr.stanford.edu/data-models/omop, snippet); UCSF (https://pmc.ncbi.nlm.nih.gov/articles/PMC8791245, snippet);
  UC Davis monthly from Clarity (https://health.ucdavis.edu/data/sources.html, snippet); Rochester from
  Caboodle and Clarity, monthly (https://www.urmc.rochester.edu/clinical-translational-science-institute/services-and-support/electronic-health-record-data-for-research, snippet).
- **Cost marker:** Johns Hopkins reportedly needed more than 2,000 developer hours to map Clarity to
  OMOP; a pre-packaged ETL (Critical Path Institute, OHDSI 2022) reported a 90% labour cut at an alpha site
  (https://www.ohdsi.org/wp-content/uploads/2022/10/40-Smith-Heavner_Lowering-the-OMOP-ETL-Barrier_2022symposium-Smith-Heavner.pdf, snippet).
- **Vendors (Odysseus, The Hyve, IQVIA):** no public Epic-specific OMOP product found. Not found online.
- **Caveat for NL:** all of these are US builds on US Epic content (US code sets, US billing).
  Dutch Epic sites use Dutch code systems (e.g. Z-Index/G-Standaard, DHD diagnosis thesaurus), so the
  table logic may be reusable but the vocabulary mapping is not; that is where the shared Dutch
  mappings on the map come in.

## Epic NL and policy bodies

- Epic's Dutch presence: Epic Europe B.V., registered in Roosendaal, founded 29 Oct 2013
  (https://www.liza.nl/en/59111380/epic-europe, snippet).
- Epic's Netherlands interoperability page lists Dutch care-exchange standards: CDA "Basisgegevensset
  Zorg", "Dutch HL7 v3 Standards (MP6)" with Nictiz listed as an integration, LSP/AORTA medication
  history certified with VZVZ, Perined, Vecozo. It does not mention zibs, research, OMOP or EHDS.
  https://open.epic.com/International/Netherlands (page read).
- OHDSI, Health-RI, EHDS secondary use: no public involvement of Epic found (searches on Nictiz and
  EHDS pages). A Nictiz EHDS day (17 Jun 2026) concluded that EHR systems are not automatically fit
  for secondary use (https://www.nictiz.nl/document/algemeen-verslag-ehds-dag-17-juni-2026pdf, snippet). Not found online for Epic.
- Dutch Epic user group: "Epic Vereniging Nederland" sits on the UGM NL committee (page read above);
  no website of its own found.

## Needs a person

| Question | Ask |
|---|---|
| Which Amsterdam hospital is converting Clarity data to OMOP (forum post, Sep 2025), which CDM version, and is it the same work as the "reusable HiX and Epic pipelines"? | Amsterdam UMC data/OMOP team (via Erasmus MC or the OHDSI NL node); else OLVG |
| Do UMCG and MUMC+ build their OMOP data (IBD pilot) from Epic, and from Clarity or Caboodle? Do they use the Corewell/UTSW UserWeb code? | UMCG and MUMC+ data teams (IBD pilot researchers) |
| Does Radboudumc have Epic data in OMOP (it is on the map for PREPARE-REHAB, not for EHR data)? | Radboudumc research data / Digital Research Environment team |
| Would Epic Europe (or the Dutch Epic user association) support a shared Dutch Epic → OMOP package, and is OMOP on Epic's EHDS roadmap? | Epic Europe B.V.; Epic Vereniging Nederland via the UGM NL committee |
| Which EHR will Frisius MC use for both locations, and when? | Frisius MC |

## Map impact

**1. Add an organisation `epic`, category `ind` (Industry & EHR vendors), status `none`**
(no public OMOP work by Epic in NL; mirrors `chipsoft`). Proposed facts, as exact sentences:

- "Second EHR vendor in Dutch hospitals: about 14% of the market on 1 Jan 2024, after ChipSoft at 71% (M&I/Partners via Computable, 24 Jan 2024)."
- "Dutch UMCs on Epic: Radboudumc (2013), Amsterdam UMC (AMC 2015, VUmc 2016), UMCG (contract 2015) and Maastricht UMC+ (live end Nov 2024) (Computable, ICT&health, Dutch IT Channel)."
- "Other Epic hospitals include St. Antonius, ETZ, OLVG, Spaarne Gasthuis, Amphia, St Jansdal, Ziekenhuis Amstelland and Frisius MC; Ommelander Ziekenhuis and Treant are joining UMCG's Epic (Radboudumc referrals news, Jun 2025; Epic UGM NL 2025; Dutch IT Channel, Apr 2026)."
- "No turnkey OMOP export from Epic was found; US sites share Clarity and Caboodle to OMOP code (CDM v5.4) through Epic's customer forum UserWeb (OHDSI forums, Corewell Health, Apr 2026; UT Southwestern, OHDSI 2023)."
- "No public link found to OHDSI, Health-RI or EHDS secondary use (research, 4 Dec 2026)."

Display name: "Epic" / full name "Epic Systems (Epic Europe B.V.)" / short label avoid "EPIC" capitals
to keep it apart from the EPIC-NL cohort.

**2. Existing organisations: Epic facts to add or fix**

- `mumc`: replace "Moving to Epic (OHDSI NL meeting, 1 Dec 2026)." with "Went live on Epic at the end of November 2024, replacing SAP/Cerner (Security.NL, ICT&health)." (the meeting wording suggests a future move; the switch already happened).
- `umcg`: add "On Epic since a 2015 tender; Ommelander Ziekenhuis and Treant are joining its Epic system, allowed by the appeal court in Apr 2026 (Dutch IT Channel)."
- `amc`: add "On Epic since 2015 (AMC) and 2016 (VUmc); Ziekenhuis Amstelland runs on the same install (Computable; M&I/Partners)." Optionally: "An OHDSI forum user is converting Epic Clarity data to OMOP for a hospital in Amsterdam (OHDSI forums, Sep 2025)." — only after Amsterdam UMC confirms it is theirs.
- `radboud`: add "On Epic since Oct 2013 (Computable; EU tender notice)."
- `antonius`, `etz`, `olvg`, `amphia` (status stay `none`): add one fact each, "Uses the Epic EHR (since Oct 2017 / Mar 2018 / – / –)" with the sources in the table. Spaarne Gasthuis, St Jansdal, Frisius MC and Ziekenhuis Amstelland are not on the map; add only if the map wants all Epic hospitals.

**3. Initiatives**

- `pipeline` ("Reusable HiX and Epic pipelines"): add `epic` (and `umcg`, `mumc` only if they confirm) as linked orgs; add to the description: "Epic hospitals can draw on Clarity and Caboodle to OMOP code (CDM v5.4) shared by US sites on Epic's UserWeb."
- **No new Dutch Epic → OMOP initiative**: the evidence (one unnamed forum post) is not clear enough. Revisit after the Amsterdam UMC question in "Needs a person".
- Add to OPEN-QUESTIONS-INDEX: the Amsterdam Clarity → OMOP question and the UMCG/MUMC+ Clarity-vs-Caboodle question.
