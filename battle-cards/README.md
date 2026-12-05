# OHDSI Battle Cards

An OHDSI Battle Card is a one-page, print-ready (A4 landscape) pitch of OHDSI and the OMOP Common
Data Model for one kind of stakeholder. Each card has the same layout:

- who the stakeholder is, their role and why they should care, and a 30-second value pitch
- five rows of Problem → Solution → Proof, each one argument
- four use cases with the OHDSI tools behind them
- value in numbers and numbers to quote, every figure with a numbered source
- four next steps: where to start

Each card exists as a PDF (print), an editable slide (PPTX, works in PowerPoint and Google Slides)
and the HTML it is rendered from. The cards and their structure come from lesson 6 of the free
10xSpeaker public speaking course, and were first presented at the OHDSI Global Symposium 2026 in
the Change Leaders & Leadership tutorial.

## The series

| # | Stakeholder | Region |
| --- | --- | --- |
| 00 | Blank card to fill in | – |
| 01 | Data Partner (v2, based on the EHDEN Data Partner Call) | Europe-led, global figures |
| 02 | Pharma & Biotech | Global |
| 03 | University Hospital Leadership | Europe |
| 04 | Regulators & National Authorities | EU, US, UK |
| 05 | Patient Organizations | Global |
| 06 | Academic Research Institutions | Global |
| 07 | Dutch Health Insurers | Netherlands |
| 08 | Dutch University Medical Centers | Netherlands |
| 09 | Dutch Research Funders | Netherlands |
| 10 | Dutch Health Infrastructure & Standards | Netherlands |
| 11 | Dutch EHR Vendors (v1 and v2) | Netherlands |
| 12 | Dutch Teaching Hospitals | Netherlands |
| 13 | Dutch OMOP Service Providers | Netherlands |
| 14 | Dutch Primary Care Data Holders | Netherlands |
| 15 | Dutch Government & EHDS Bodies | Netherlands |

Shared deck with every card (anyone with the link can view):
https://docs.google.com/presentation/d/14Cdh6ybSHnSVjfzjr1hzUEbIUBpCw_xlK5iP0bJQqsA/edit

## What's here

| Path | Contents |
| --- | --- |
| `cards/` | Every card as `.pdf`, `_slide.pptx` and `.html`, plus combined files for 00–06 |
| `specs/` | The JSON spec of each card: edit these, then re-render |
| `input-docs/` | The research document behind each card from 02 on (stakeholder, sources, settings) |
| `MAINTAINING.md` | What each card is based on, version notes, and how the shared Google Slides decks are kept in step |
| `SESSION_LOG.md` | History of the session that built cards 00–06: what was tried and why |
| `skill/ohdsi-battle-cards/` | The tools: renderer, slide builder, packager, spec extractor, content guide, Claude Code skill |

## Build your own card

### With Claude Code (easiest)

Open this repository in Claude Code; the `ohdsi-battle-cards` skill loads from `.claude/skills/`.
Ask for the card you need, for example "a battle card for Belgian hospital boards" or "a version
of card 08 for German university hospitals". The skill asks up to three clarifying questions
(stakeholder, lead angle, geography), researches current figures, writes the input document, then
builds and checks the card.

### By hand

```bash
python3 -m venv .venv
.venv/bin/pip install -r battle-cards/requirements.txt
.venv/bin/python -m playwright install chromium

# start from the closest spec, edit it, then render
cp battle-cards/specs/03_University_Hospital_Leadership_v1.json my_card.json
.venv/bin/python battle-cards/skill/ohdsi-battle-cards/scripts/render_card.py my_card.json battle-cards/out
.venv/bin/python battle-cards/skill/ohdsi-battle-cards/scripts/build_pptx.py battle-cards/out/my_card_slide.pptx battle-cards/out/NN_OHDSI_Stakeholder_Battle_Card_<Slug>_v1.html
```

`render_card.py` writes the HTML and PDF (named after the card's number, title and version) and prints a QA report (text too long, tiles overflowing,
content past the margin). Read [`references/spec_format.md`](skill/ohdsi-battle-cards/references/spec_format.md)
for the fields and their length limits, and
[`references/content_guide.md`](skill/ohdsi-battle-cards/references/content_guide.md) for how to write
a card that persuades.

Before you share a card:

- set `contact` in the spec to your own name and email (the default is the series author);
- set `model` to the AI model you used, if any (it is named in the disclaimer);
- check every figure against its source.

### Link your cards from a regional map

Add each card to `battleCards.cards` in your region's `region.json` (a link to the PDF or the slide)
and say which categories or organisations it fits. See [`regional-map/README.md`](../regional-map/README.md).
