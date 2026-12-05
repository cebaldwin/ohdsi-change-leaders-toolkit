# Content guide — how to write a battle card

## Contents
1. Clarifying questions (always ask first)
2. The input document (always write before the card)
3. Section-by-section writing rules
4. Tone and language
5. Figure verification and footnotes
6. Verified figure library (as of Oct 2026) — re-verify before reuse

---

## 1. Clarifying questions

Ask up to three, with tappable options, before writing anything. Pick the three that most change
the card. The answers become the card's `constraints` line verbatim (shortened to ≤ 2 lines).

Patterns that worked:

- **Sub-type of stakeholder** — which kind to lead with (e.g. disease-specific vs umbrella patient
  orgs; independent institute vs university faculty; medicines regulators vs HTA vs public-health
  bodies), or "both — card should work for either".
- **Lead angle** — the 3 value strands for that audience plus "balanced across all three"
  (e.g. research income / care quality / regulatory readiness; grant income / scientific
  leadership / talent & infrastructure).
- **Geography** — Europe-led (EHDS, DARWIN EU, EHDEN) vs global balanced (EU/US/UK) vs one country.
- **Goal / starting point** where relevant — e.g. no OMOP yet vs scaling an existing OMOP; adopt
  OMOP vs accept OMOP-based evidence; "both".

If the user supplies a source document (like the EHDEN Data Partner Call), use it as the base and
state that in the constraints.

## 2. The input document

Before the card, write a Claude Doc (or markdown file if Docs tools are unavailable) titled
"OHDSI for <Stakeholder> — input document for Battle Card NN", mirroring the EHDEN call structure:

1. Introduction — purpose, audience, how this card differs from neighbouring cards
2. What this stakeholder needs to know about OHDSI and OMOP (plain language for non-technical audiences)
3. Why now — regulatory, funding and market context with sources
4. Why engage — benefits grouped under the lead-angle strands, plus cost and risk
5. What it takes — table of decision, people, infrastructure, timeline, governance, support; "what is not required"
6. Use cases — table: function | use case | typical question | OHDSI method/tool | example
7. Proof points and numbers to quote — table: claim | figure | source link; list what could NOT be verified
8. Decisions, next steps, and "Settings for Battle Card NN" — title, WHO, ROLE, WHY, 5 pain rows, numbers, value numbers, 4 steps

The card is then a condensation of section 8 plus the strongest proof points.

## 3. Section rules

- **Title**: stakeholder name only. **Kicker**: "OHDSI STAKEHOLDER BATTLE CARD NN".
- **Constraints**: "(Constraints: …)" in small grey italics under the title, ≤ 2 lines.
- **WHO**: who the stakeholder is. **ROLE**: 2–3 ideal target roles to approach, each with what they
  own in brackets. **WHY**: one sentence — the essence of what's in it for them. WHY badge is orange.
- **Elevator pitch**: a *value* pitch anyone could deliver in under 30 seconds to trigger interest:
  (1) the stakeholder's situation or tension in one line, (2) what OMOP/OHDSI changes, (3) concrete
  value they get, ending on a hook. Second person is fine. Not an academic abstract, not a hard sell.
- **Table** (5 rows + 1 blank write-in row of equal height):
  - Pain / Problem: bold lead + 1–2 sentences; red theme pill with 3 themes.
  - Potential / Solution: bold lead + 1–2 sentences addressing *that row's* problem; green pill of linked tools.
  - Proof / Evidence: amber label + facts that sell *that row's* solution for *that row's* problem, each with a footnote.
  - Check alignment row by row: problem → solution → proof must form one argument.
- **Use cases**: 4 cards, title + one line + linked tools.
- **Value in numbers**: 3 tiles (big figure, label, small italic source line); standard set:
  up to 90%+ less time to evidence; ~100× larger cohorts; 22,000 estimates from one package.
- **Numbers to quote**: 6 tiles of stakeholder-relevant verified figures; include 100% open source.
- Empty shaded input tiles under both grids are added automatically.
- **Where to start / Next steps**: 4 short numbered steps; usually "join a workgroup / chapter",
  "scope/map", "train / deploy", "join or run a first network study".
- **Footer**: numbered sources with links; version tag; disclaimer naming the model; contact line.

## 4. Tone and language

- US spelling (standardize, characterize, organization, catalog, license) — except proper names
  (HMA-EMA catalogue, DrugUtilisation package).
- Table and use cases: informative and educational, third person, no slogans.
- Pitch: value pitch as above. Avoid hype words ("revolutionary", "unlock", "game-changing").
- Never invent figures. If a number is useful but unsourced, leave it out and list it in the input
  document's "not verified" note.

## 5. Figure verification and footnotes

- Verify every figure against a primary source found via web search/fetch (OHDSI.org, EHDEN, EMA,
  github.com/OHDSI, peer-reviewed papers). Prefer the newest source.
- Qualify comparisons honestly ("up to 90%+", "~100×").
- Every figure in Proof, Value and Numbers gets a footnote `[^n]`; the `sources` list is numbered in
  the footer with short labels and links.

## 6. Verified figure library (Oct 2026 — re-verify, numbers drift)

| Figure | Value | Source label → URL |
| --- | --- | --- |
| OHDSI community | 4,800+ collaborators, 88 countries | ohdsi.org 2026 → https://www.ohdsi.org/wp-content/uploads/2026/01/OHDSI-Ryan-2026-Kick-off-13jan2026.pdf |
| OHDSI network | 544 sources, 54 countries, 974M+ records | same |
| Publications | >750 incl. Lancet, JAMA, Nature Med, JACC | OHDSI 2024 review → https://www.ohdsi.org/wp-content/uploads/2024/12/OHDSI-Ryan-2024-Year-in-Review-10dec2024-1.pdf |
| DARWIN EU | ~40 partners, ~250M patients, ~110 studies since 2022 | EMA DARWIN EU → https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/real-world-evidence/data-analysis-real-world-interrogation-network-darwin-eu |
| DARWIN EU speed | median 5.8 months protocol → results; 19 PRAC studies | EMA RWD report → https://www.ema.europa.eu/system/files/documents/report/3rd-rwd-study-report-feb-2024-feb-2025-v40_en.pdf |
| EHDEN | 187 partners, 29 countries, ~830M records; 200+ sources; 100+ Foundation partners | ehden.eu → https://www.ehden.eu/ehden-f-data-partners/ ; partners → https://www.ehden.eu/?p=4179 |
| EHDEN SMEs | 64 certified SMEs, 22 countries | EHDEN Y4 → https://www.ehden.eu/wp-content/uploads/2023/05/Year-4-partner-report_final.pdf |
| LEGEND-HTN | 4.9M patients, 9 DBs, 22,000 estimates; 3.2M vs 31K in RCTs (~100×) | Lancet 2019 → https://pmc.ncbi.nlm.nih.gov/articles/PMC6924620 |
| Time to evidence | 257-day surveyed avg vs days–60 days | OHDSI 2018 → https://www.ohdsi.org/wp-content/uploads/2018/10/OHDSI-LightningTalk2018-FeeneyKostka.pdf |
| DQD | ~4,000 checks; entry criterion EHDEN & DARWIN EU | OHDSI GitHub → https://github.com/OHDSI/DataQualityDashboard |
| FDA BEST | on OMOP since 2017; $10M OHDSI contract (2020) | FDA BEST → https://www.ohdsi.org/ohdsi-news-updates/ohdsi-fda-120120/ |
| FinOMOP | 5 university hospitals + THL; 3.2M people, 60% of Finland | FinOMOP → https://www.ehden.eu/?p=8188 |
| EHDS | secondary use from 26 Mar 2029 (rest 2031) | EHDS obligations → https://biotalk.twobirds.com/post/102k70n/health-data-holders-obligations-under-the-ehds-what-when-and-how-will-we-know |
| OHDSI Europe & EHDS | aligning HDABs on OMOP; Belgium chose OMOP | OHDSI EU EHDS → https://www.ohdsi.org/wp-content/uploads/2026/03/EHDS_OMOP_Rijnbeek_v1.pdf |
| MHRA CPRD | converted and validated on OMOP | CPRD–OMOP 2014 → https://link.springer.com/doi/10.1007/s40264-014-0214-3 |
| NICE / HTA | common data models in HTA | NICE/EHDEN HTA → https://www.ehden.eu/?p=4587 |
| Rare disease | 446M people worldwide; NARSE registry on OMOP | NARSE → https://www.egms.de/static/en/meetings/gmds2024/24gmds172.shtml |
| Registries on OMOP | Cure Mito; 3 PH registries; 5 biologics registries (54,458 pts) | Cure Mito → https://www.curemito.org/wp-content/uploads/2024/10/omop-poster.pdf ; PH → https://pmc.ncbi.nlm.nih.gov/articles/PMC8565035 ; ARD 2021 → https://ard.bmj.com/content/80/Suppl_1/58.2 |
| Funders on OMOP | NIH All of Us, N3C, eMERGE | OHDSI Book 2021 → https://www.ohdsi.org/wp-content/uploads/2021/09/OHDSI-Book2021-Final.pdf |
