# Maintaining the OHDSI Battle Cards series

Notes for the maintainers: what each card is based on, and how the shared Google Slides decks are kept
in step. For building cards, see README.md. The source documents behind card 01 (EHDEN Data Partner
Call v3.1) and the OHDSI 2026 slide template are third-party files and are not in this repository.


One-page, print-ready A4-landscape handouts that pitch OHDSI and the OMOP CDM to a specific
stakeholder, built for an in-person workshop. Each card exists as a PDF (print), a native PPTX
slide (editable, Google Slides compatible) and the HTML source the PDF is rendered from.

Built in a claude.ai session (Oct–Nov 2026), kept in a private working repo from 26 Nov 2026 and in this repository since 5 Dec 2026.

## What's here

| Path | Contents |
| --- | --- |
| `cards/` | Final cards 00–06: `.pdf`, `_slide.pptx`, `.html`; plus `01-06_…_Combined.pdf` (filled cards only) and `00-06_…_Combined_slides.pptx` (blank first) |
| `specs/` | The JSON spec for each filled card — edit these, then re-render |
| `input-docs/` | Markdown input documents behind cards 02–06 |
| `SESSION_LOG.md` | Chronological log of the session that built the cards |
| `skill/ohdsi-battle-cards/` | The skill that builds cards: renderer, PPTX builder, packager, content guide, tool-URL map |

## The series

| # | Stakeholder | Version | Constraints (from the clarifying questions) |
| --- | --- | --- | --- |
| 00 | Blank Template | — | Fill-in version, no content; contact line only in footer |
| 01 | Data Partner | v2 | Based on the EHDEN Data Partner Call; Europe-led with global OHDSI figures; mapping and querying |
| 02 | Pharma & Biotech | v1 | OHDSI community voice, no funding offered; RWE/PV/medical affairs/regulatory functions; global |
| 03 | University Hospital Leadership | v1 | Europe-led (EHDS, DARWIN EU, EHDEN); balanced research income / care quality / EHDS readiness; no-OMOP-yet and scaling |
| 04 | Regulators & National Authorities | v1 | Medicines regulators first (EMA, FDA, MHRA); global EU/US/UK; adopting OMOP and accepting OMOP evidence |
| 05 | Patient Organizations | v1 | Disease-specific orgs running registries; contributors / governance partners / beneficiaries; global |
| 06 | Academic Research Institutions | v1 | Independent institutes (epi, public health, biobank); grant income / scientific leadership / talent; global |
| 07 | Dutch Health Insurers | v1 | First Dutch card (Dec 2026, English, US spelling): big four insurers (Zilveren Kruis/Achmea, VGZ, CZ, Menzis); value-based purchasing; first step a co-funded federated outcomes pilot. Last slide of the shared deck (objectId h37b9e8904c9431a_2_75, imported 3 Dec 2026 from the Google Slides file 1YsCZ9425U3nYXxfdvFddWyvO6RxwwCfZqtn4XP1IVVo); not yet in the participant deck |
| 08 | Dutch University Medical Centers | v1 | Dutch version of card 03 (Dec 2026, English, US spelling): boards of the seven UMCs, with or without OMOP; balanced research income / EHDS & Health-RI / care quality; first step join OHDSI NL and a first Dutch network study. Last slide of the shared deck (objectId h37b9e8904c9431a_8_0; Google Slides file 1lRFaQWxbXcYt3F8vdmgSZwZeQZL-DRWNA5dMGnNs1jQ); not in the participant deck |
| 09 | Dutch Research Funders | v1 | Dutch card (3 Dec 2026): ZonMw and NWO; value for money and FAIR reuse; first step an OMOP-ready call piloted with OHDSI NL. Drive slide file 1QrEEJzFp3iq9O5SlJN2EBlLQAtp2KhsgV_Hf9Pu5bkk; deck objectId: h5e30787756a94102_7_0 |
| 10 | Dutch Health Infrastructure & Standards | v1 | Dutch card (3 Dec 2026): Health-RI, Nictiz, CBS, ZorgTTP, BBMRI-NL, DTL, CIBG, CumuluZ; OMOP as the analysis layer beside zib/FHIR/SNOMED; first step a joint zib/FHIR-to-OMOP mapping pilot (no 2027 plugathon date found). Title shortened from "Health Data Infrastructure" to fit one line. Drive slide file 1iAT5fsI-IL20TsWaNbIqZj22QeRFxBPGZLWSJB1v76E; deck objectId: h5e30787756a94102_10_0 |
| 11 | Dutch EHR Vendors | v2 | Dutch card (3 Dec 2026; v2 on 4 Dec 2026 adds Epic: "4 of 7 UMCs" in WHO, US Epic Clarity/Caboodle OMOP code in row 1 proof [13], tile 14% Dutch hospitals on Epic (ChipSoft 71%), source [1] now Computable/M&I 2024; v1 files kept): ChipSoft, Epic, PharmaPartners, Philips, Siemens Healthineers; customer demand and EHDS; first step a reusable OMOP export with one pilot hospital. Value tiles 25 · <1 hr · 22,000 (UT Southwestern Epic-to-OMOP) instead of the standard set. Drive slide file 1I-5URpxX50Ve04s3-HLloEi85zwEBGoaZeAIOc-P1ws; deck objectId: h5e30787756a94102_12_0 |
| 12 | Dutch Teaching Hospitals | v1 | Dutch card (3 Dec 2026): STZ and general hospitals, Santeon, NVZ; balanced; first step join a regional or group collaboration (HRDS, Santeon) and map a first dataset together. HRDS and Santeon are cited for collaboration only, not as OMOP users. Drive slide file 1eW_mE8uNd0aZ-hz1cNNWFUS_Abe5e-SWR9RZzV8e30g; deck objectId: h5e30787756a94102_14_0 |
| 13 | Dutch OMOP Service Providers | v1 | Dutch card (3 Dec 2026): partnership pitch to OMOP service companies; shared Dutch mappings (no G-Standaard in OHDSI vocabularies) and ETLs; names no company. Value tiles ~250M and 22,000 only. Drive slide file 1dJqOUznDQDIqZUziJT4HvQh9TF_0ETncNXl47zNAwUg; deck objectId: h5e30787756a94102_16_0 |
| 14 | Dutch Primary Care Data Holders | v1 | Dutch card (4 Dec 2026): Nivel, PHARMO, STIZON and the academic GP networks; LHV/NHG as governance stakeholders, IPCI as reference case. Balanced angle (European studies, shared ICPC-1 mapping, EHDS); first step a pilot with one holder. Input doc `input-docs/14_Dutch_Primary_Care_input.md`. Drive slide file 18IB8K4-1j-cWIWiSmMWiZHInqi_5hjc9DBn3Ti2fTUQ; deck objectId `h770ee7a06a40b24d_2_0` |
| 15 | Dutch Government & EHDS Bodies | v1 | Dutch card (4 Dec 2026): VWS, the Gezondheidsdata-autoriteit (GDA, future Dutch HDAB), Zorginstituut, RIVM, NZa; AP and IGJ as stakeholders. Lead: EHDS readiness; first step: name OMOP next to FHIR and openEHR in the Dutch EHDS plans. Differs from 04 (medicines regulators) and 10 (infrastructure builders). Input doc `input-docs/15_Dutch_Government_EHDS_input.md`. Row texts shortened to fit the slide. Drive slide file 1MRxn3bnNRm7N554q9ccrJUEtX0qXSjeJLMuR6qmchS0; deck objectId `h1029e858b483be07_2_0` |

## Shared decks in Google Slides

The cards also live in two Google Slides decks (Chris's Drive, anyone with the link can view and download).
These decks are maintained in Google Slides, not built from this folder:

- **OHDSI Battle Cards deck** ("OHDSI Stakeholder Battle Cards - OHDSI Global 2026 - Change Leaders &
  Leadership Tutorial", id `14Cdh6ybSHnSVjfzjr1hzUEbIUBpCw_xlK5iP0bJQqsA`). This is the version to share
  with anyone who asks for the cards. Since 3 Dec 2026 it is organised by region:
  1. title (`p41`)
  2. **OHDSI Battle Cards Menu** (`bc_menu`): links to the intro, the blank card, each region's title
     slide and every card
  3. **Why "Battle Cards"? Every OHDSI journey is an Odyssey** (`bc_why`): OHDSI was inspired by The Odyssey;
     the cards are named in that theme, like ATLAS, ATHENA, ACHILLES, HADES and ARES; they are tools to lead
     change at community, sector, regional and organizational level (added 3 Dec 2026)
  4. intro slide (`bci_slide`)
  5. **Where the cards come from: 10xSpeaker, lesson 6** (`bc_10x`): the cards and their structure come
     from lesson 6 of the free 10xSpeaker public speaking course; rebuilt from slide 40 of the participant
     deck (links to the course, lessons 1 and 6, and the course screenshot)
  6. blank card (`p42`)
  7. region title slide **International** (`bc_sec_int`, "Cards 01–06 · Europe, US & global"): the first six
     cards, chosen for the first OHDSI Change Leaders tutorial, and the reference set when no region is in
     mind; then cards 01–06
  14. region title slide **Netherlands** (`bc_sec_nl`, "Cards 07–15 · built with OHDSI NL"), then cards 07–15

  Each region title slide links back to the menu. When a new card or region is added, add its line
  (and link) to the menu slide, and give a new region its own title slide, built like `bc_sec_nl`
  (layout `p73`; the API only accepts a layout from the master of the slide it is inserted after, so
  create it after the title slide and then move it).
- **Participant deck** (tutorial follow-up slides, id `1N-N3dNgpM0SClI197zKOT2frvSip6hxgzX-WOuyiClw`):
  the cards are slides 41–49. This is the version OHDSI posts for the tutorial.

**Intro slide (added 2026-11-30).** "OHDSI Stakeholder Battle Cards: one page per stakeholder" explains
the cards to readers who weren't at the tutorial. It covers what they are, how constraints tailor
each card, and how they are used. It also shows how a card reads (Why, Pain, Potential, Proof, Next
steps), what comes next (a first Dutch card for university hospital leadership, with OHDSI NL) and
where the cards were first presented. It was first made for the OHDSI NL OKR 1 deck of 1 Dec 2026, then
adapted and added as slide 2 (now slide 4, after the menu and the "Why Battle Cards?" slide) of the OHDSI Battle Cards deck and slide 42 of the participant deck.
There is no spec or PPTX for it here. If the series changes (new cards, versions), update its
footnote (now "Sixteen OHDSI Battle Cards so far…" in the OHDSI Battle Cards deck; since 3 Dec 2026 its "New" line is replaced by "Where the cards come from:" with a link to 10xSpeaker lesson 6 and to slide `bc_10x`; the participant deck still says seven) in both decks.

## How to make or change a card

To have Claude Code load the skill automatically, copy it into the project's skills folder once
(from the repo root):

```bash
mkdir -p .claude/skills && cp -R battle-cards/skill/ohdsi-battle-cards .claude/skills/
```

The scripts also run straight from `battle-cards/skill/`. The short version:

```bash
SK=battle-cards/skill/ohdsi-battle-cards/scripts
python $SK/render_card.py battle-cards/specs/03_University_Hospital_Leadership_v1.json battle-cards/cards   # HTML + PDF + layout QA
python $SK/build_pptx.py battle-cards/cards/03_…_slide.pptx battle-cards/cards/03_….html                  # matching slide
python $SK/package_set.py battle-cards/cards battle-cards/cards/0[1-6]_*.html                              # blank, combined PDF/PPTX, zip
python $SK/extract_spec.py some_card.html spec.json                                                        # HTML card -> editable spec
```

Needs: python-pptx, playwright (Chromium), pypdf, Pillow, lxml, beautifulsoup4.
`render_card.py` exits non-zero if the card breaks a layout rule (more than one page, text past
the margins, constraints over 2 lines, pitch or number tiles overflowing).

## Decisions made along the way (keep these)

**Process**
- New card = ask ≤ 3 clarifying questions (sub-type, lead angle, geography, starting point) →
  research and verify figures → write an input document (8 sections, ending "Settings for
  Battle Card NN") → spec → render → slides.
- A change requested "on all cards" is made on **Card 01 first**, reviewed, then rolled out.

**Content**
- Problem → Solution → Proof must form one argument per row; the proof sells *that* solution.
- Elevator pitch = a 30-second spoken *value* pitch (situation → what OMOP/OHDSI changes → value,
  ending on a hook), 60–75 words, second person OK. Tried a neutral academic version and a hard
  sell; both were rejected.
- Table and use-case copy: informative, third person, no slogans. **US spelling**, except proper
  names (HMA-EMA catalogue, the DrugUtilisation package).
- Every figure carries a footnote to a numbered, linked source in the footer. Never invent figures.
- Every tool name in the Solution pills and use cases links to its GitHub repo (or home page).

**Layout**
- Fixed A4 landscape; footer must stay ≥ ~8 mm from the bottom edge and inside the right margin.
  Keep the version tag short ("v1 · Oct 2026") and source labels short — long ones pushed text
  off the page.
- Constraints line under the title: "(Constraints: …)", max 2 lines.
- WHO / ROLE / WHY badges; WHY is orange (#EB6622).
- Theme pills (red) and tool pills (green) sit anchored to the bottom of their cell.
- Write-in row equals the height of the content rows; empty shaded input tiles sit under both
  number grids.
- Footer: numbered sources · disclaimer naming the generating model · feedback/contact line
  (Chris Baldwin, Baldwin_ce@iCloud.com) that also invites requests to re-constrain the card.
- Slides: built from coordinates measured on the HTML, so they match the PDF. Arial wraps wider
  than the PDF's Helvetica, so slide text runs slightly smaller. Google Slides may recolour the
  green tool links blue on import.

**File naming**
- `NN_OHDSI_Stakeholder_Battle_Card_<Slug>_vN.pdf` / `…_slide.pptx`; blank is `00_`.
- Release zip = all single PDFs + combined PDF + combined PPTX (single PPTX files left out).

## Open items

Figures that would strengthen the cards but couldn't be verified from a primary source:
- Pharma: number of companies with OMOP-converted internal platforms; FDA/EMA submissions that
  included OMOP-based studies.
- Hospital: typical euro cost of a hospital conversion; hospitals reporting coding improvements.
- Regulators: OMOP studies cited in actual FDA/EMA decisions; authorities outside EU/US with
  OMOP programmes.
- Patient orgs: count of patient-organization-owned registries on OMOP; rare-disease workgroup size.
- Research institutes: grant/contract value flowing through OHDSI consortia; institutes holding
  chapter or coordination roles.

Figures are "as of Oct 2026" — re-verify before reusing (the skill's
`references/content_guide.md` has the verified figure library with source URLs).

## Input documents and session log

The research behind cards 02–06 is in `input-docs/` as markdown (exported 2026-11-26 from the
Claude Docs they were written in; the docs themselves are private). Each ends with a "Settings for
Battle Card NN" section that the card's spec was built from:

- 02 Pharma Partner Call: [input-docs/02_Pharma_Partner_Call.md](input-docs/02_Pharma_Partner_Call.md)
- 03 University Hospital Leadership: [input-docs/03_University_Hospital_Leadership.md](input-docs/03_University_Hospital_Leadership.md)
- 04 Regulators & National Authorities: [input-docs/04_Regulators_National_Authorities.md](input-docs/04_Regulators_National_Authorities.md)
- 05 Patient Organizations: [input-docs/05_Patient_Organizations.md](input-docs/05_Patient_Organizations.md)
- 06 Academic Research Institutions: [input-docs/06_Academic_Research_Institutions.md](input-docs/06_Academic_Research_Institutions.md)

`SESSION_LOG.md` is a condensed, chronological record of the claude.ai session that built the
series: what was asked, what was tried, what was rejected and why.

Card 01 was built directly from the EHDEN Data Partner Call Description v3.1 (PDF, not in this repository).
