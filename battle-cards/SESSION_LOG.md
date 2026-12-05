# Session log — OHDSI Stakeholder Battle Cards

A condensed record of the claude.ai session ("OHDSI Battle Cards", Oct–Nov 2026, 226 turns) in
which the card series, the slides and the `ohdsi-battle-cards` skill were built. It follows the
chat in order: what was asked, what was tried, what was rejected and why. Turn numbers refer to
the original chat..

The chat itself could not be moved into Claude Code (`claude --teleport` failed: "Couldn't load
the history of cloud session"). This file, `README.md` and `CLAUDE.md` carry what a new session
needs.

---

## Phase 1 — Card 01, Data Partner (turns 0–105)

**Brief (t0).** One-page A4-landscape stakeholder profile for an in-person workshop, starting with
"Data Partner", based on the attached EHDEN Data Partner Call v3.1 plus ohdsi.org / ehden.eu.
Sections: name, one-line scope, 2–3 sentence elevator pitch, problems / solutions / proof as a
3-column table in the middle, 3–4 use cases.

**v1 (t1).** HTML rendered to PDF with Playwright Chromium. Header + pitch box, 5-row table,
4 use cases, "Numbers to quote", next steps. First render overflowed to two pages; spacing was
tightened until it fit. Flagged that some figures (3,500+ DQD rules, 70+ countries) came from
general knowledge, not a fetched source.

**Making it a worksheet (t2–t6).** Added a write-in row under the table, pen checkboxes next to
every item, and name/date fields. The name/date fields first went to the footer and weren't
visible there (t6) — fixed.

**First slide version (t8).** Built a slide from the OHDSI 2026 PPTX template. Later (t22)
**rejected the template approach**: "replicate exactly what is in the print version … no need to
sync with the pptx template." From then on the slide mirrors the PDF.

**Branding and print safety (t10–t14, t36–t38, t100).** OHDSI logo added and enlarged several
times (to match the height of the title text); the template's coloured footer strip added; all
text kept inside the printable area. Footer text ran off the page more than once (t36, t38) —
the recurring fix was shorter footer text.

**Row alignment (t16–t20).** Each row must be one argument: the solution answers *that* problem
and the proof sells *that* solution. Column headers renamed Pain/Problem · Potential/Solution ·
Proof/Evidence; the redundant table title above the headers removed.

**Write-in row clean-up (t24–t28, t76).** Last row broke in the slide (t24); middle and bottom
writing lines removed so only the table border remains; placeholder text made fainter; row made
taller.

**Google Slides attempt (t30–t32).** Tried to create the slide directly in Google Slides; you
stopped it — downloading the PPTX and uploading to Drive is fine.

**Small fixes (t42).** Pink background in the last column removed.

**Value numbers (t50–t62).** Added "Value in numbers" (you proposed: time to evidence −90%+,
10–50× cohort size, 5× productivity). Split into two blocks, "Numbers to quote" and "Value in
numbers", bottom right; next steps moved to the bottom (t52). Numbers verified against EHDEN,
DARWIN EU, ohdsi.org and github.com/OHDSI (t58). "Numbers to quote" expanded to 6 boxes with
DARWIN EU studies (~110) and partners (~40) separate, 100% open source kept last (t60). The two
grids aligned row by row; the "Where to start" block stopped overlapping (t62).
*Result:* only figures with a primary source survived; "5× research productivity" had none and
"10–50×" became "~100× larger cohorts" (LEGEND-HTN vs guideline RCTs); "90%+" kept but as
"up to 90%+" because it compares a survey average with best-case network studies.

**WHY line (t54).** One-sentence "Why:" under "Who:" — what is in it for the stakeholder.

**Tone, round 1 (t56 → t80).** You asked for less "salesy", more informative/educational
language. Applied card-wide, and the pitch box became "In Brief". At t80 you **reverted the pitch
only**: back to "Elevator Pitch", and it may have a sales feel. The rest of the card stayed
informative. (This is where the rule "pitch = persuasive, tables = informative" comes from.)

**Sources (t64–t66).** Footer sources linked to the exact URLs; version bumped to **v2**; links
kept on one line.

**Tools and themes (t68–t74).** Reviewed github.com/OHDSI and added the relevant tools as green
pills in the Solution column and use cases. Then the same idea for column 1: red theme pills
classifying each problem (t70), placed on their own line under the text (t72). Text indented so
lines 2–3 align with line 1 and the checkbox stands alone (t74); same for Who/Why (t78).

**Naming (t84).** "Card 01" → "Battle Card 01"; the series is "Stakeholder Battle Cards".

**Header layout (t82, t88–t98, t104).** Who/Why highlighted as badges (t82); ROLE line added with
2–3 target roles for approaching data partners about mapping or querying (t88); Who/Role/Why and
pitch meet in the middle of the page (t90); name / organisation / date moved under the pitch
(t98); WHY badge given its own colour (t104 → orange #EB6622).

**Wording (t92–t96, t102).** "Europe chapter" → "regional chapter"; "join a quick-win OHDSI
study" became its own step 4 in "Where to start"; **US spelling** throughout (t102), except
proper names.

## Phase 2 — Card 02 Pharma & Biotech, and the blank card (turns 106–125)

**Input document first (t106–t108).** You asked for a pharma equivalent of the EHDEN call, to use
as input for the card. Written as a Claude Doc on stated assumptions: OHDSI community voice (no
funding offered), audience = RWE/epi/PV/medical affairs/regulatory, global; structure mirrors the
EHDEN call. It ended with three open points (ROLE line, pre-competitive framing as a separate
benefit, OHDSI industry workgroup as the response channel) — you accepted all three ("ok for all
3 points") and they were written into the doc.

**Card 02 (t110–t112).** Built from the doc; files renamed "Pharma & Biotech".

**Blank template (t114–t124).** Stripped-down fill-in card. Pitch box made light blue so
handwriting shows; writing lines removed everywhere (they looked busy); identical slide version;
"Where to start" → "Where to start / Next Steps" on all cards (t120); lines removed from use
cases, next steps and sources; the "blank template" labels at top and bottom removed (t124).

## Phase 3 — Cards 03–06 (turns 126–143)

Same process for each: up to 3 clarifying questions → input Claude Doc (8 sections, ending
"Settings for Battle Card NN") → card → slide. Your answers became the card's constraints.

| Card | Turns | Your answers |
| --- | --- | --- |
| 03 University Hospital Leadership | t126–t128 | Europe (EHDS, DARWIN EU, EHDEN); balanced research income / care quality / EHDS readiness; works for no-OMOP-yet and scaling |
| 04 Regulators & National Authorities | t130–t132 | Medicines regulators first (EMA, FDA, MHRA); global EU/US/UK; both adopting OMOP and accepting OMOP evidence |
| 05 Patient Organizations | t134–t136 | Disease-specific orgs running registries; balanced contributors / governance partners / beneficiaries; global |
| 06 Academic Research Institutions | t138–t140 | Independent institutes (epi, public health, biobank); balanced grant income / scientific leadership / talent; global (NIH, Horizon, UKRI) |

t142: a copy-paste list of the stakeholders and card numbers.

## Phase 4 — Series-wide refinements (turns 144–197)

From here on, a change asked "on all cards" was **made on Card 01 first**, reviewed, then rolled
out.

- **Disclaimer (t144–t146).** Footer note asking readers to cross-check figures with the cited
  source or an established OHDSI lead; it names the model that generated the summaries.
- **Footnotes (t148).** Sources numbered in the footer; superscript footnote numbers on every
  figure in the card.
- **Feedback line (t150, t178).** "Battle Card feedback or questions … contact Chris Baldwin,
  Baldwin_ce@iCloud.com", later extended with "…or if you would like the battle card to be
  constrained to your specific requirements (eg. region, country, stakeholder or specific area of
  focus)".
- **Roll-out (t152).** Applied to all cards; the blank card gets the feedback line only, no
  disclaimer.
- **Write-in row (t154).** As tall as the content rows above it.
- **Input tiles (t156–t158).** Empty shaded tiles under both number grids for people's own
  numbers, same light blue as the tiles above.
- **Tool links (t160–t164).** Every tool in the Solution pills and use cases links to its GitHub
  repo (or home page). In the PPTX the links had turned default blue — fixed so they keep the
  green colour (hyperlink colour override + dotted underline).
- **Elevator pitch, rounds 2 and 3 (t168–t170).** Round 2: toned down for an academic audience,
  "trigger their interest to learn more" — **rejected**: "I liked the old elevator pitches
  better". Round 3, accepted ("much better"): a *value* pitch, not a sales pitch, that anyone can
  deliver in under 30 seconds — situation → what OMOP/OHDSI changes → value, ending on a hook,
  60–75 words.
- **Constraints line (t172–t176).** Your clarifying-question answers shown under the title as
  "(Constraints: …)"; tried on Card 01, then all cards; capped at 2 lines; checked that nothing
  runs off the bottom right.
- **Packaging (t180–t184, t194).** Download list of all cards as PDF + PPTX; a combined PDF of
  cards 01–06 (blank stays separate) and a combined PPTX with the blank card first; file names
  lead with the card number (00_ for blank). Release zip = single PDFs + combined PDF + combined
  PPTX (single PPTX files not needed).
- **Slide fixes (t186–t192).** Space between title and constraints; pills no longer overlap text
  (drawn in a second pass, smaller text); Card 03 pitch text kept inside its box (smaller font);
  footnote numbers one size bigger; pills anchored to the bottom of their cell with a small gap,
  in both columns.
- **Blank card borders (t196).** Missing light-grey borders on rows 1–3 of the PDF table restored
  (drawn as inset box-shadows so Chromium doesn't drop them).

## Phase 5 — Skill and hand-off to Claude Code (turns 198–225)

- **Skill (t198–t202).** The process was turned into the `ohdsi-battle-cards` skill: spec-driven
  renderer with layout QA, native PPTX builder (measures the HTML, rebuilds every element),
  packager, spec extractor, content guide with verified figures, tool-URL map. You saved it.
- **Import into ~/OHDSI (t204–t218).** Files written to `battle-cards/` through the desktop link.
  Writing to `.claude/` is blocked for remote tools, so the skill copy went to
  `battle-cards/skill/` and you ran the `cp` into `.claude/skills/` from Terminal (Terminal
  can't be typed into remotely; commands were put on the clipboard for you to paste). Render
  dependencies installed in `.venv` (test render of Card 01: `"pass": true`). Committed and
  pushed as `fa2e695`; `meetings/` deliberately left untracked.
- **Teleport (t222–t224).** `claude --teleport session_01BWVw3PUdhjkaB1rAben7wZ` failed; this log
  and the input documents in `input-docs/` were added instead.

---

## What was rejected, in one place

| Tried | Outcome | Why |
| --- | --- | --- |
| Slide built on the OHDSI PPTX template | Dropped (t22) | The slide should be an exact copy of the print card |
| Creating the slide directly in Google Slides | Stopped (t32) | Download + upload to Drive is enough |
| Informative, non-sales "In Brief" pitch | Reverted (t80) | The pitch may sell; the rest of the card stays informative |
| Academic, toned-down pitch | Rejected (t170) | The earlier pitches were better |
| Value pitch, <30 s, ends on a hook | **Kept** (t172) | — |
| "5× research productivity", "10–50× cohort size" | Not used | No primary source; replaced with sourced figures |
| Writing lines in tables and blank card | Removed | Looked busy; white space is better for handwriting |
| Name/date fields in the footer | Moved | Not visible; now under the pitch |
| Long footer / version text | Shortened | Pushed text off the printable page |
