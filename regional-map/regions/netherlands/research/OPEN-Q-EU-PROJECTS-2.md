# Open questions: EU projects, part 2 (researched 4 Dec 2026)

Compiled by a Claude subagent from public online sources only. Builds on DARWIN-EU.md, DIGIONE.md and
EU-PROJECTS-SWEEP.md (3 Dec 2026); facts already in those notes are not repeated. "Search summary" means
the fact was seen only in a web-search result summary, not on the page itself: treat it as weak evidence.

---

## [darwin] DARWIN EU

**Question:** Which Dutch data holders (Nivel, PHARMO, hospitals) could join in 2027; who runs the Coordination Centre after the 2026 tender? Current Dutch data partners?

**Status:** Partly answered (current partners confirmed earlier; the 2027 candidates and the tender outcome need a person)

**Findings:**
- Current Dutch data partners are still only IPCI and the Netherlands Cancer Registry (IKNL), per the EMA list of 16 June 2026 (already in DARWIN-EU.md). Nothing newer found.
- Tender: TED notice 366419-2026 (published 28 May 2026) is a change notice to the "DARWIN EU® Coordination Centre 2" competition. It only extends the deadline for requests to participate by one week, to 23 June 2026. It names no winner. https://ted.europa.eu/en/notice/366419-2026/html, read 4 Dec 2026.
- No contract award notice or EMA announcement of the winner was found. EMA's DARWIN EU page still names Erasmus MC as the current Coordination Centre (search summary). https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu, read 4 Dec 2026.
- Onboarding: darwin-eu.org still says onboarding is complete with 40 data partners and that EMA and the Coordination Centre will communicate about new onboarding in 2027. No 2027 call has been published (search summary). https://darwin-eu.org/index.php/data/how-to-join-the-network, read 4 Dec 2026.
- PHARMO: no public source found that says PHARMO has converted its data to OMOP. Not found online.
- Nivel: no public source found that says the Nivel Primary Care Database is mapped to OMOP. The HMA-EMA catalogue entry (https://catalogues.ema.europa.eu/node/1108) returned "429 Too Many Requests" again on 4 Dec 2026, so its CDM field is still unchecked.
- No Dutch hospital was found that has publicly said it plans to join DARWIN EU.

**Ask:**
- Who runs the Coordination Centre after the tender: Erasmus MC, Department of Medical Informatics (DARWIN EU Coordination Centre; Peter Rijnbeek is publicly named as Executive Director), or EMA.
- 2027 candidates: Nivel and the PHARMO Institute (their OMOP plans), and the DARWIN EU Coordination Centre (whether Dutch hospital sources are wanted).

**Map impact:** Update facts on `darwin`. Proposed sentence: "EMA's tender for the next Coordination Centre (EMA/2025/CPN/0009; requests to participate closed 23 June 2026) had no published award by 4 Dec 2026 (TED 366419-2026, read 4 Dec 2026)."

---

## [greg] GREG (IHI)

**Question:** Which Dutch data partners will WP6 recruit; roles of The Hyve, GetReal Institute and Erasmus University Rotterdam?

**Status:** Partly answered (roles of the three partners found; Dutch data partners not named online)

**Findings:**
- WP6 (Real-World Data and Federated Analytics) builds its network by leveraging existing infrastructures, the "EHDEN, OncoValue, and EuroHeart networks", and partners from the EHDEN Foundation network. It names no Dutch data source (no IPCI, PHARMO, Nivel or hospital). The Hyve is listed among the organisations making "essential contributions" to WP6, with no role described. The page says WP6 is led by Erasmus MC and Pfizer, and a later paragraph also names Servier as a lead. https://ihi-greg.eu/news/meet-the-work-package-wp6/ (dated 25 Nov 2026), read 4 Dec 2026.
- Erasmus University Rotterdam is named as a contributor to WP1 (practical guidance on using real-world data for HTA and regulatory decisions) and WP3 (real-world evidence for health technology assessment, led by NICE with Medtronic). No specific task is described. https://ihi-greg.eu/news/meet-the-work-package-wp1/ and https://ihi-greg.eu/news/meet-the-work-package-wp3/, read 4 Dec 2026.
- GetReal Institute is named as a contributor to WP1 and WP8 (communications, training and sustainability, led by ESC and Sanofi). The WP8 page says that the GetReal platform will host GREG's training materials after the project ends. https://ihi-greg.eu/news/meet-the-work-package-wp1/ and https://ihi-greg.eu/news/meet-the-work-package-wp8/, read 4 Dec 2026.
- EU contributions (IHI factsheet): Erasmus MC €3,532,317; Erasmus Universiteit Rotterdam €967,500; EHDEN Foundation €423,125; The Hyve €400,000; GetReal Institute €397,500; Stichting EUPATI €659,750. W. L. Gore's Dutch entity is a third party. https://www.ihi.europa.eu/projects-results/project-factsheets/greg, read 4 Dec 2026. (These figures differ slightly from the CORDIS figures in EU-PROJECTS-SWEEP.md, for example Erasmus MC €3,459,375 there.)
- A 2025 Erasmus School of Health Policy & Management PhD vacancy on real-world evidence in HTA mentions helping write international guidance (search summary). It does not name GREG, so the link is not confirmed. https://www.eur.nl/en/vacancies/phd-students-real-world-evidence-health-technology-assessment, read 4 Dec 2026.

**Ask:** Which Dutch data partners WP6 will recruit: Erasmus MC, Department of Medical Informatics (WP6 lead), or the EHDEN Foundation.

**Map impact:** Update facts on `greg`. Proposed sentence: "WP6 builds its data network from the EHDEN, OncoValue and EuroHeart networks, with The Hyve contributing; Erasmus University Rotterdam contributes to the HTA guidance work (WP1, WP3), and the GetReal Institute to guidance and to training, which its platform will host after the project (WP1, WP8) (ihi-greg.eu work-package pages, read 4 Dec 2026)."

---

## [umbrella] UMBRELLA (stroke, IHI)

**Question:** How far are Amsterdam UMC and Erasmus MC with OMOP harmonisation; what do Philips, Nicolab, Trianect and EATRIS do?

**Status:** Partly answered (EATRIS's role found; site progress and the companies' roles need a person)

**Findings:**
- EATRIS leads the long-term sustainability and exploitation plan for the U-platform and the FL (federated learning) platform. It also supports the roadmap to regulatory approval and the IP management strategy (WP9). https://eatris.eu/projects/umbrella-unleashing-a-comprehensive-holistic-and-patient-centric-stroke-management-for-a-better-rapid-advanced-and-personalised-stroke-diagnosis-treatment-and-outcome-prediction/, read 4 Dec 2026.
- The OHDSI Rehabilitation Workgroup (led by Ruud Selles and Esther Janssen) presented UMBRELLA on the OHDSI community call of 18 Aug 2026. The slides say UMBRELLA and PREPARE both build a federated platform "exploiting the OMOP CDM and OHDSI tools". They list the Dutch partners with their cities: Amsterdam UMC, EATRIS ERIC and Nico-Lab (Amsterdam), Erasmus MC (Rotterdam), Philips Medical Systems (Best) and Trianect (Utrecht). The workgroup's own challenges slide says "We need to proceed from data preparation to study execution". This is about the workgroup and its two EU projects, not specifically UMBRELLA, so it is weak evidence that the work is still at the data-preparation stage. https://www.ohdsi.org/wp-content/uploads/2026/08/OHDSI-Workgroup-Rehabilitation-presentation-OHDSI-Community-Call-18082026.pdf, read 4 Dec 2026.
- The OHDSI Europe community call of 8 Jan 2026 featured UMBRELLA. It says OMOP gives the common structure while data stay at local sites, but it gives no site status. https://www.ohdsi.org/wp-content/uploads/2026/01/20260108_OHDSI-EU-Community-Call_Summary.pdf, read 4 Dec 2026.
- umbrella-ihi.eu shows partner logos only (it links Amsterdam UMC's logo to vumc.nl) and does not mention OMOP or progress. https://umbrella-ihi.eu/, read 4 Dec 2026.
- The roles of Philips, Nicolab and Trianect in UMBRELLA were not found online. Nicolab's StrokeViewer is a stroke triage tool that Philips has integrated into its stroke pathway (search summary of Philips pages), but no source ties this to UMBRELLA.
- Amsterdam UMC's and Erasmus MC's OMOP progress for UMBRELLA was not found online.

**Ask:** Site progress: Erasmus MC, Department of Rehabilitation Medicine (Ruud Selles is publicly named as the OHDSI Rehabilitation Workgroup lead who presented UMBRELLA), and Amsterdam UMC (UMBRELLA site team, not publicly named). Company roles: the UMBRELLA coordinator (VHIR), or Philips, Nicolab and Trianect directly.

**Map impact:** Update facts on `umbrella`. Proposed sentence: "EATRIS leads the plan to keep the U-platform and the federated-learning platform running after the project (EATRIS project page, read 4 Dec 2026); Erasmus MC rehabilitation researchers presented UMBRELLA's OMOP and OHDSI approach on the OHDSI community call of 18 Aug 2026 (OHDSI Rehabilitation Workgroup slides, read 4 Dec 2026)."

---

## [ueh] UroEvidenceHub

**Question:** Own legal entity or part of EAU? Which Dutch hospitals send data to ProReg?

**Status:** Partly answered (legal entity answered; Dutch ProReg sites need a person)

**Findings:**
- It is its own foundation: the uro-evidencehub.com footer reads "© 2026 Stichting EAU UroEvidenceHub", with the address Mr. E.N. van Kleffensstraat 5, 6842 CV Arnhem (the EAU's address). https://www.uro-evidencehub.com/proreg/ and https://www.uro-evidencehub.com/pioneer/, read 4 Dec 2026.
- The NHS Health Research Authority summary of ProReg names the sponsor as Stichting EAU UroEvidenceHub (search summary). https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/uroevidencehub-prostate-cancer-real-world-data-registry-proreg/, read 4 Dec 2026.
- A Dutch business directory (third-party aggregator, not the KvK register) gives KvK number 91980100 for Stichting EAU UroEvidenceHub (search summary; to confirm in the KvK register). https://drimble.nl (company listing seen in search results), read 4 Dec 2026.
- The EAU calls it "an open collaboration and ecosystem of excellence in urology created by the EAU". So it is a separate stichting, set up by and closely tied to the EAU. https://uroweb.org/news/now-live-new-uroevidencehub-website (24 Jul 2025), read 4 Dec 2026.
- The OHDSI 2026 brief report lists authors from "UroEvidenceHub, Arnhem" separately from the EAU Guidelines office and EAU Policy office. ProReg has data on more than 6,600 patients from 10 data sites, and is in contact with more than 50 more sites at different stages of onboarding. No site is named. https://www.ohdsi.org/wp-content/uploads/2026/10/10-De-Meulder-UroEvidenceHub-brief-report-Bertrand-De-Meulder.pdf, read 4 Dec 2026.
- HMA-EMA catalogue network entry "EAU UroEvidenceHub (UEH)" (network 1000000781, last updated 30 Oct 2025): its countries include the Netherlands. Its listed institutions are AstraZeneca, Erasmus MC (the only Dutch institution), Novartis and the EAU. No data sources are registered and no CDM is stated. https://catalogues.ema.europa.eu/network/1000000781, read 4 Dec 2026.
- No Dutch ProReg hospital is named in any public source found. ProReg "is currently onboarding centres across Europe" (uro-evidencehub.com/proreg, read 4 Dec 2026).

**Ask:** Dutch ProReg sites: UroEvidenceHub (datainnovation@uroweb.org, the contact given on the ProReg page). Susan Evans Axelsson is publicly named as a UEH co-author and the catalogue's alternate contact.

**Map impact:** Update facts on `ueh` (org). Proposed sentence: "Run by its own foundation, Stichting EAU UroEvidenceHub, at the EAU office in Arnhem; ProReg has more than 6,600 patients from 10 sites and is onboarding more than 50 more (uro-evidencehub.com footer and OHDSI 2026 brief report #10, read 4 Dec 2026)."

---

## [pioneer] PIONEER

**Question:** Does UroEvidenceHub still run the PIONEER OMOP platform; are Erasmus MC datasets still in it?

**Status:** Partly answered (the OMOP work continues; the original platform and the Erasmus MC datasets need a person)

**Findings:**
- The OHDSI 2026 brief report says PIONEER+ is the sustainability phase of PIONEER, which "established the basis of the UEH by gathering and exploiting a large network of both centralized and federated data sites mapped to the OMOP CDM". It adds that UEH is "establishing a complete ETL and analytics environment" to harmonise all UEH data assets to the latest OMOP CDM. Each project keeps governance and custodianship of its data under a GDPR-compliant hybrid data-sharing model. PIONEER+ has more than 65 members from 21 countries, and recent PIONEER+ papers (2024–2025) used cohort characterisation, incidence and treatment-trajectory analyses. https://www.ohdsi.org/wp-content/uploads/2026/10/10-De-Meulder-UroEvidenceHub-brief-report-Bertrand-De-Meulder.pdf, read 4 Dec 2026.
- Whether the original platform The Hyve built is still the one in use is not stated. The uro-evidencehub.com PIONEER page says only that PIONEER+ innovations are "now being maintained and evolved within the UEH ecosystem". https://www.uro-evidencehub.com/pioneer/, read 4 Dec 2026.
- The brief report's authors include BDM Consulting (France) for the technical work, and Erasmus MC (Monique Roobol) as co-author. The Hyve is not among the authors (same PDF).
- The map's claim is confirmed: in Feb 2020, Erasmus MC uploaded PRIAS and ERSPC Rotterdam to the PIONEER platform. https://www.eortc.org/blog/2020/02/19/press-release-significant-pioneer-milestone-first-two-datasets-uploaded-into-the-pioneer-big-data-platform/, read 4 Dec 2026.
- Whether PRIAS and ERSPC are still in the platform: not found online.
- The 2023 IHI news says more than 20 anonymised datasets with more than 3.5 million patients were added to the PIONEER platform, and that lessons from PIONEER are being used in the UroEvidenceHub. https://www.ihi.europa.eu/news-events/newsroom/imi-projects-bring-urology-big-data-hub-life (11 May 2023), read 4 Dec 2026.

**Ask:** UroEvidenceHub (datainnovation@uroweb.org). For the datasets: Erasmus MC, Department of Urology (PRIAS and ERSPC Rotterdam teams).

**Map impact:** Update facts on `pioneer`. Proposed sentence: "PIONEER+ is its sustainability phase in the UroEvidenceHub, which in 2026 was building an ETL and analytics environment to bring all its data, PIONEER's included, to the latest OMOP CDM (OHDSI 2026 brief report #10, read 4 Dec 2026)."

---

## [digione] DigiONE

**Question:** IQVIA's formal role in DIGICORE; is Maastricht UMC+ in the 18-centre scale-up; other Dutch hospitals?

**Status:** Partly answered (IQVIA is a DIGICORE member; the 18-centre list needs a person)

**Findings:**
- DIGICORE is a European Economic Interest Grouping (EEIG), set up in Brussels on 1 April 2021. Its members are 30 cancer centres from 17 countries and 2 national cancer networks, plus two industrial partners, one of which is IQVIA. https://fondationuniversitaire.be/en/content/digicore, read 4 Dec 2026.
- DIGICORE's own members page shows IQVIA's logo among nine member logos. MUMC (Maastricht) is the only Dutch member shown. It has an "Industrial Members" category, but the page does not say that IQVIA is in it. https://www.digicore-cancer.eu/membership/members, read 4 Dec 2026.
- So IQVIA is formally an industrial member or partner of the DIGICORE grouping. No source found calls it a co-founder or the network operator. The earlier claim that IQVIA "helped create DIGICORE in 2020" remains unconfirmed.
- The DigiONE Pilot was an "Industry-funded Pilot" under DIGICORE's "Platinum Technology Fund" (Jan 2023, 12 months), coordinated by DIGICORE. It had 6 centres: Frankfurt, Leeds, Maastricht University Medical Center, Oslo, Saint-Luc and San Raffaele. OMOP is named as one of its interoperability technologies. https://www.digicore-cancer.eu/projects/5, read 4 Dec 2026.
- DigiONE I3 (from 1 Nov 2023, 30 months) was coordinated by DIGICORE with 15 hospitals, 8 tech vendors and 1 non-profit in 9 EU countries. No hospital is named. https://www.digicore-cancer.eu/projects/7, read 4 Dec 2026. (TU Dresden said 11 countries, see DIGIONE.md; the counts differ.)
- An ISPOR Europe 2026 abstract reports harmonised OMOP datasets across 18 hospitals (about 140,000 patients, 13 tumour types) (search summary only; the page returned 404 earlier). No list of the 18 hospitals was found, so whether MUMC+ is among them is not confirmed.
- No other Dutch hospital was found in DigiONE or DIGICORE.

**Ask:** DIGICORE office (Brussels), or Maastro / MUMC+ (Andre Dekker is publicly named as a DigiONE author and the Maastricht co-author).

**Map impact:** Update facts on `digione`. Proposed sentence: "DIGICORE, which coordinates DigiONE, is a Brussels-based European Economic Interest Grouping (since April 2021) of cancer centres with IQVIA as one of two industrial partners; MUMC+ is its only Dutch member (fondationuniversitaire.be and digicore-cancer.eu, read 4 Dec 2026)." This replaces the wording "public–private partnership with IQVIA".

---

## [oncovalue] ONCOVALUE

**Question:** How far are NKI-AVL and Rijnstate with OMOP; what happens to the network after March 2027?

**Status:** Needs a person (site progress not found online; the network after 2027 is partly answered)

**Findings:**
- The CORDIS periodic report (1 Jun 2024 – 30 Nov 2025) describes OMOP harmonisation "in each hospital" as ongoing work. It gives no per-hospital status and does not name NKI or Rijnstate. The project runs 1 Dec 2022 – 31 Mar 2027. https://cordis.europa.eu/project/id/101095245/reporting, read 4 Dec 2026.
- An ISPOR Europe 2025 survey of 10 ONCOVALUE-linked cancer centres (with an NKI co-author) found that all centres could contribute clinical data to federated research. 7 of 10 would need a data transfer agreement and 8 of 10 would need permits to install AI software. It does not mention OMOP status. https://www.ispor.org/heor-resources/presentations-database/presentation-cti/ispor-europe-2025/poster-session-4-2/one-research-objective-many-realities-mapping-data-availability-and-governance-diversity-in-oncology-research, read 4 Dec 2026.
- One search summary lists Rijnstate (Stichting Rijnstate Ziekenhuis) as a third party with €100,000. This is weak evidence (the source was not opened) and differs from the earlier note, which lists Rijnstate as a participant.
- After March 2027:
  - GREG WP6 names "OncoValue" among the existing networks it builds on (https://ihi-greg.eu/news/meet-the-work-package-wp6/, read 4 Dec 2026).
  - CORDIS mentions a "Knowledge Hub" for trainings and a federated dashboard as aims (CORDIS reporting, read 4 Dec 2026).
  - BC Platforms says that once the EHDS is in place, the technologies could expand to new EU data partners (https://www.bcplatforms.com/?p=6923, updated 12 Nov 2025, read 4 Dec 2026).
  - No funded continuation was found.

**Ask:** NKI-AVL (ONCOVALUE team; Kevin Tittel is publicly named as an NKI co-author of the ISPOR 2025 abstract, not as lead), Rijnstate (research office), and HUS Helsinki as coordinator for the post-2027 plans.

**Map impact:** Update facts on `oncovalue`. Proposed sentence: "After the project ends in March 2027, its hospital network is one of the existing networks GREG's data work package builds on (ihi-greg.eu WP6 page, read 4 Dec 2026)."

---

## New map candidates

None. No new, clearly current OMOP initiative with Dutch members was found. PRAISE-U and PRAISE-U+ are named in the UEH brief report as projects that use UEH as their sustainability platform, but no source read says they use OMOP themselves or names Dutch partners in them.
