---
name: ohdsi-battle-cards
description: Create OHDSI Stakeholder Battle Cards — one-page, print-ready A4-landscape handouts (PDF) plus matching editable slides (PPTX/Google Slides) that pitch OHDSI and the OMOP Common Data Model to a specific stakeholder (data partners, pharma/biotech, hospital leadership, regulators/HTA, patient organizations, research institutes, payers, funders, vendors, etc.). Use this skill whenever the user asks for a battle card, stakeholder card, stakeholder profile or one-pager about OHDSI/OMOP for an audience, wants a new card in the existing series, wants to edit, re-constrain (region, country, focus) or re-export existing cards, or wants the blank fill-in template or a combined deck/zip of the cards — even if they don't say "battle card".
---

# OHDSI Stakeholder Battle Cards

Each card is one A4-landscape page with a fixed layout: header (logo, kicker, title,
constraints, WHO / ROLE / WHY, elevator pitch, Name/Organization/Date fields), a
Pain → Solution → Proof table (5 rows + a write-in row), 4 use cases, Value-in-numbers and
Numbers-to-quote tiles (with empty input tiles), a 4-step "Where to start / Next steps"
strip, and a footer with numbered, linked sources, a disclaimer and a contact line.
The design is frozen in `assets/card_head.html`; content comes from a JSON spec.

Existing series (examples in `assets/examples/`): 01 Data Partner · 02 Pharma & Biotech ·
03 University Hospital Leadership · 04 Regulators & National Authorities ·
05 Patient Organizations · 06 Academic Research Institutions · 00 Blank Template.
New cards continue the numbering (07, 08 …) unless the user says otherwise.

## Workflow

Follow these steps in order. Read `references/content_guide.md` before step 3 and
`references/spec_format.md` before step 4.

1. **Ask clarifying questions** (≤ 3, tappable options): stakeholder sub-type, lead angle
   (three value strands or "balanced"), geography, and goal/starting point where relevant.
   Skip only if the user already answered them. Their answers become the constraints line.
2. **Research and verify.** Web-search current figures for this stakeholder (OHDSI.org,
   EHDEN, EMA/DARWIN EU, github.com/OHDSI, peer-reviewed papers). Start from the figure
   library in the content guide but re-check anything you quote. Never invent numbers.
3. **Write the input document** (Claude Doc if available; else markdown) using the
   8-section structure in the content guide, ending with "Settings for Battle Card NN".
   Share it; the user may want to adjust before the card is built.
4. **Write the card spec** JSON — start from the closest file in `assets/examples/`.
   Respect the length budgets; every figure carries a footnote `[^n]`; tool names must be
   keys of `assets/tool_urls.json` (add missing tools with their GitHub/home URL).
5. **Render and QA:**
   `python scripts/render_card.py spec.json OUTDIR`
   It writes HTML + PDF, auto-fits the write-in row, and prints a QA report. If `pass` is
   false, shorten the offending text (constraints > 2 lines, pitch overflow, tile overflow,
   content past the bottom/right margin) and re-run. Then view the PDF as an image and check
   it visually — the QA script can't judge alignment of argument or readability.
6. **Build slides:** `python scripts/build_pptx.py OUT.pptx card.html` (several HTML files →
   one deck in that order). Validate with the pptx skill's validator and render a thumbnail
   to confirm text sits inside its boxes.
7. **Deliver.** Default file naming: `NN_OHDSI_Stakeholder_Battle_Card_<Slug>_vN.pdf` and
   `…_slide.pptx`. For a full set, run
   `python scripts/package_set.py OUTDIR 01.html 02.html …` → blank 00 PDF, combined PDF
   (filled cards only), combined PPTX (blank first), and a zip of all single PDFs + the two
   combined files. Present files with `present_files`.

## Editing existing cards

Turn a delivered HTML card back into a spec with
`python scripts/extract_spec.py card.html spec.json`, edit, then re-render (steps 5–7).
When the user asks for a change "on all cards", make it on Card 01 first, show it, then
roll out — that is how this series was refined.

## Rules that are easy to get wrong

- Problem → Solution → Proof must form one argument per row; proof sells *that* solution.
- The elevator pitch is a 30-second spoken *value* pitch (situation → what changes → value,
  ending on a hook), 60–75 words — not an abstract, not a hard sell.
- Table and use-case copy is informative and third-person; US spelling throughout.
- Keep the version tag and source labels short: long footers push text off the right edge.
- The disclaimer must name the model that generated the content — set `model` in the spec to
  your exact model name and version.
- Contact line defaults to Chris Baldwin (Baldwin_ce@iCloud.com); change via `contact` only
  if the user asks.
- In slides, PowerPoint/LibreOffice keep the green link colour; Google Slides may recolour
  links blue on import — mention this if the user plans to use Google Slides.

## Files

- `scripts/render_card.py` — spec → HTML/PDF with QA and auto-fit
- `scripts/build_pptx.py` — HTML → native, link-preserving PPTX (filled or blank)
- `scripts/package_set.py` — blank, combined PDF/PPTX and zip
- `scripts/extract_spec.py` — HTML card → editable spec
- `assets/card_head.html` (design/CSS), `assets/blank_template.html`, `assets/ohdsi_logo.png`,
  `assets/tool_urls.json`, `assets/examples/*.json`
- `references/content_guide.md`, `references/spec_format.md`

Dependencies: python-pptx, playwright (Chromium), pypdf, Pillow, lxml, beautifulsoup4.
