# Changelog

All notable changes to the OHDSI Change Leaders Toolkit are listed here, newest first.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Every change a user of the maps or cards
would notice gets a line under "Unreleased" in the same commit.

## [Unreleased]

### Added

- Map: the feedback sheet starts with an "Instructions" tab (find your row, what the colours mean, how to write a
  correction, what happens next; `build --contact` names who to ask), and `feedback_sheet.py locks` writes the
  Google Sheets requests that lock the map's text and the map team's columns, so reviewers write only in the
  orange columns.
- Map: the build report gives the real wall-clock time of a build, from `build_report.py REGION start` to the
  last logged step, next to the time logged per step, which adds up agents that ran in parallel.
- Map: `tools/build_report.py` writes a build report for a new map: every step of the new-region prompt with
  its status (complete, issues to fix, needs you, skipped, not started), what was done and how long it took,
  and a to-do list to finish the map. It checks the builder's log against the region files, so a step logged as
  complete that the audit or the comparison shows is not gets "Issues to fix".
- Map: opt-in settings in `region.json`, each off unless set, so existing maps build to the same bytes:
  `changelog` writes a dated "Change log" section (newest day open) with a menu entry; `sectors` groups the
  categories into sectors, writes a "Who takes part, by sector" Pareto table and adds a Sector filter;
  `hub.logoOpacity` and `hub.labelOutline` show a logo in its own colours with the name readable over it;
  `feedback.missingSheet` sends "Know a database that is missing?" to the "Add something missing" tab; and
  `{{feedback.<key>}}` in an HTML part is filled with that sheet link at build time.
- Map: `tools/feedback_sheet.py` builds the feedback sheet for any region (a Verify tab per kind of item, Score
  sources, Answer open questions, Add something missing; dropdowns and colours that survive the upload to Google
  Sheets), writes its links into the region (`link`), and keeps a live sheet in step with the map, in place
  (`sync`, `check`). `regional-map/PUBLISHING.md` has the steps to upload, link, share and update a map.
- Map: `tools/audit.py` checks a region before it is shared: data integrity, the status rule, every number in the
  texts, dates, each feedback row link, the built page (anchors, duplicate ids, menu targets), and with `--links`
  every link and DOI (through the doi.org handle API), listing sites that block scripts for a browser check.
  `tools/parity.py` lists the features a reference region has and a new one lacks, in one command.
  `tools/checkslib.py` gives a region's `checks.py` helpers that count by the right field.
- `regional-map/NEW-REGION-PROMPT.md`: a prompt template with placeholders (country, requester, centre label,
  deadline, scope, names policy, reference region) that walks a new map through set-up, research, publications,
  checks and hand-over in order, and records every open question as it is found.
- Map: research scripts for any region in `regional-map/tools/`, with the country settings in a region's
  `research.json`: `collect_publications.py` (fails loudly when a source is down, and searches full text for the
  region's own database names), `paper_text.py`, `load_publications.py` (asks to add databases used by a paper
  that are not on the map) and `score_items.py` (official sources and national domains from `research.json`;
  keeps approval dates and each file's format; counts the views the map has). `research/PAPER-CHECK-BRIEF.md`
  asks checkers for the full text and marks "abstract only" papers for a recheck.
- Map: a second example region, `regions/_full-example`, with invented data and every optional feature: four
  views, "Report an error" and "Answer" links everywhere, the human verification box, the OHDSI Battle Cards
  section, key findings with suggestions, sectors, umbrella layer, contact pages, open-to-join, database details,
  quick views, a change log, a centre logo, its research files and an example feedback sheet. `_starter` stays minimal.
- Research guides in `regional-map/research/`: `SOURCE-KINDS.md` (the kinds of sources a map should cover, EU-wide
  ones filled in, a column for the national equivalent, and the standard questions for the regional contact) and
  `RESEARCH-PLAYBOOK.md` (copy-paste briefs for research agents, the A–E grades and one status rule for every map).
- Map: `tools/logo_fit.py` computes the `hub.logoBox` that makes a logo as large as the centre circle allows,
  and the README has a recipe for a logo in the centre (a private first draft may show it; ask the logo owner's OK before sharing the map more widely).
- Map: optional `hub.labelY` and `hub.labelSize` in `region.json` move and resize the name in the centre circle,
  so a larger logo fits above it. Maps without them look the same as before.
- Map: an optional third view, **Publications** (`publications.json` in a region folder): bubbles sized by
  the number of papers per organisation and database, a "Publications (n)" part in the side panels, and a
  filterable list of papers below the map with a papers-per-year chart, split into "data used" and "authors only".

### Changed

- Map: the Publications list shows each paper's authors when `publications.json` has an `authors` list, and its search finds papers by author too (the matching author is highlighted); the side panels' paper lists show the first three authors as well. With `authorKeys` (surname and first initial per author), each name is a button that lists all papers by that person. The map search also finds authors: they get their own group in the search results, with their number of papers. With `orgAuthors` an organisation's side panel counts its own authors (by affiliation) and names those with the most papers. A database's side panel does the same for the authors at the organisations that hold it, on the papers that used it. An initiative's side panel counts the authors at any organisation on the map, on the papers that name it.
- Map: the view switch stands out more: the buttons sit in a lightly tinted panel and the selected view is filled in teal.

### Fixed

- Map: the page declares its character set (`<meta charset="utf-8">`), so letters such as å, ä, ö and ë show correctly when the HTML file is opened from disk or served without a charset header.

## [0.1.0] - 2026-12-10

First public version: everything from 5 to 10 December 2026.

### Added

- **Regional map builder** (`regional-map/build.py`, `regional-map/engine/`): an interactive map of who
  works with OMOP in a region, with organisations on the rim, initiatives inside and the OHDSI node in
  the middle, built from a region folder. Ships with a made-up starter region (`regions/_starter`).
- **OHDSI Battle Cards 00–06** (blank template, data partners, pharma and biotech, university hospital
  leadership, regulators, patient organisations, academic research institutions) as HTML, PDF and
  editable slides, with their specs, input documents and the `ohdsi-battle-cards` Claude Code skill.
- Map: a second view, **OMOP databases**, with databases on maturity rings, coloured and filtered by source data.
- Map: checking and trust, with verification levels, a confidence score with a slider, source trust
  grades A to E, a "Show only trusted sources" switch, linked source lists in the side panels, a
  "Report an error" button on every card and panel, and links to each item's row in a feedback sheet.
- Map: optional node-member layer (member dot, Connection filter, coverage section), kept in a
  private overlay that stays with the node (`build.py --overlay`).
- Map: search with an info tip, Study partners filter and a "For researchers" box, organisational
  layers (umbrella bodies and their members), phase badges, last-checked dates, "open to new partners",
  contact links and Quick views.
- Map: region options to rename or hide filter rows, view buttons and maturity levels, an optional
  slot under the map, a Jump to menu, and an optional `checks.py` that stops the build when a number in
  the text no longer matches the data.
- Map: Expand all / Collapse all, collapsible sections, and filters folded behind "Show more filters".
- `SECURITY.md` for reporting sensitive problems privately, `CITATION.cff`, and issue templates
  "Bug or correction" and "Suggest a stakeholder or initiative".

### Changed

- The repository holds the process only: the first node's own map data and its regional cards 07–15
  moved to the node's own repository (8 December 2026).
- README: who the toolkit is for, a starter-map screenshot, AI use, where the content comes from,
  feedback, maintainers and how to cite. `CLAUDE.md` rewritten as a short guide for Claude and contributors.

### Security

- Every commit is checked for secrets (gitleaks pre-commit hook) and for possible personal data
  (`tools/pii_scan.py`, warning only). A weekly GitHub Action keeps a "Weekly PII review" issue that
  lists file, line and category only; reviewed exceptions live in `pii-allowlist.yml`.
- `.gitignore` covers secrets, key files and local reports; `.claude/settings.json` stops Claude from
  reading them.

[Unreleased]: https://github.com/cebaldwin/ohdsi-change-leaders-toolkit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/cebaldwin/ohdsi-change-leaders-toolkit/releases/tag/v0.1.0
