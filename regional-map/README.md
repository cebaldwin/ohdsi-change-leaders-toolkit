# Regional map

An interactive map of who works with OMOP in a region, and how the local OHDSI node could support
them. One region folder in, one self-contained HTML page out.

- **Rim:** organisations, grouped by category. The dot shows their OMOP status; the coloured ring
  shows how the node could support them.
- **Inside:** initiatives (projects, networks, pilots), coloured by support area and linked to the
  organisations taking part.
- **Centre:** the node. Clicking it resets all filters.
- **Side panel:** details, sources, how each item was checked, and the OHDSI Battle Card that fits.

Examples: [`regions/_starter`](regions/_starter/), a small region to copy, and
[`regions/_full-example`](regions/_full-example/), invented data that shows every optional feature (all four views,
feedback links everywhere, verify box, sectors, change log, centre logo, research files and an example feedback
sheet in `feedback-sheet/`). Copy `_full-example` for a map that should start complete. A node's own region folder can
live outside this repository (`build.py path/to/region`), so its data stays with the node.

## Make a map of your region

For a map that starts complete, with every feature, research, papers, a feedback sheet and an audit, fill in
[`NEW-REGION-PROMPT.md`](NEW-REGION-PROMPT.md) and give it to Claude Code. By hand:

```bash
cp -R regional-map/regions/_starter regional-map/regions/my-region
# edit the files below, then:
python3 regional-map/build.py regional-map/regions/my-region
open regional-map/dist/my-region.html
```

Python 3.8 or newer, standard library only. The build checks the data and stops with a list of
problems (an unknown category, a member id that does not exist, ...) before it writes anything.

To share the map, put the HTML file anywhere that serves web pages (GitHub Pages, your node's
website, a Claude artifact). It loads only the IBM Plex fonts from Google Fonts.

## Files in a region folder

| File | What goes in it |
| --- | --- |
| `region.json` | Titles, labels, the node name and logo, feedback-sheet links and OHDSI Battle Card links |
| `region.json` `dbNewBadge`, `dbNewNote` | Optional: a badge (for example "New!") on the "OMOP databases" view button and a short line beside it, to announce the databases view. Leave them out once the view is no longer new |
| `region.json` `nav` | Optional "Jump to" menu at the top: a list of `{"label", "target"}`, where `target` is the id of a section on the page (for example `findings`, `cardsBySector`, `verifyHelp`, or `mapTools` for the search and filters). Clicking a link scrolls there and opens the section if it is folded. Leave it out for no menu |
| `region.json` `areaLabel` | Optional: replaces the "Support area" label of the filter row, for example to say the support areas are a proposal |
| `region.json` `viewLabel` | Optional: replaces the "Map view" label of the view switch |
| `region.json` `viewButtons` | Optional: renames the two view buttons, for example `{"init": "Initiatives", "db": "Databases"}` |
| `region.json` `searchTip` | Optional: replaces the info text beside "Search the map" |
| `region.json` `areaMore` | Optional: `true` moves the Support area filter row under "Show more filters", as its first row |
| `region.json` `dbLevels` | Optional: renames an OMOP database maturity level or rewrites its explanation, for example `{"mapped": {"label": "Mapped, no known study"}}` |
| `data.json` | Categories, support areas, organisations, initiatives |
| `data.json` source grades | Optional: `factGrades` on an organisation (one letter per fact, from most to least trusted: A official record or paper, B official site or public scientific output, C internal record of the node, D low-trust page, E undated list, `?` no source cited) shows a small tag after each fact and greys facts without a public source. `sources` on an organisation (a list of `{"s": label, "g": grade, "u": "https://…"}`, `u` optional) adds a linked "Sources" list to its side panel, below the facts (rename the heading with `texts.orgSources`); use it for organisations whose facts don't cite a source, or to link the sources behind them. `verify.searched` on an organisation or initiative (a sentence) shows what a public search found, or that it found nothing, under its check level. `verify.basis` on an initiative (a list of `{"s": source, "g": grade}`) adds a "No public source yet" label when none of its sources is A or B. `verify.grade` on an initiative and `grade` plus `basis` on a database (the grade of the best source) turn on a "Source trust" filter row with chips A to E in both views; `region.json` `gradeDefault` (e.g. `["A", "B"]`) sets which grades show at first (and adds a "Show only trusted" link, renamed with `gradeTrustedLabel`, that resets all filters to those grades), and two tick boxes beside "Map view", "Show only trusted sources" (ticked at first; the `gradeDefault` grades, or A and B without it; rename with `gradeTrustedBox`) and "Show all data sources" (every grade), which set only the Source trust filter, and the Overview tiles add "of which N from trusted sources (A or B)" under the initiative and database counts (reword with `texts.trustedOfWhich`, using `{n}` and `{g}`), and `gradeHelp` adds a note under the row. `region.json` `hideStatusChips` (e.g. `["lead"]`) leaves those OMOP statuses out of the status filter row; organisations with them always show. `hideVerifyFilter: true` drops the Source verification filter row; every level then shows, and side panels still show how each item was checked. `hideProgress: true` drops the checking bar above the map. `hideFilterHint: true` drops the how-to-filter line under the filters, for regions whose intro already explains filtering. Rename the grades with `region.json` `factGrades` (`{"A": {"t": "…"}}`) and the legend with `texts.gradeLegend` |
| `region.json` `layers` | Optional: turns on organisational layers. `umbrellaCats` lists categories whose organisations count as umbrella bodies; any organisation that others name in `memberOf`, or that has a `memberList`, counts too (such as a hospital group filed under hospitals). Adds a "Level" filter under "Show more filters" (umbrella bodies and groups / individual organisations) and a box in the side panel: an umbrella lists its members on the map with the source of its member list, a member shows "Member of", and each suggests the kind of outreach that fits (awareness and knowledge sharing through umbrellas, hands-on work with individual organisations). Texts: `label`, `tip`, `umbrella`, `single`, `membersTitle`, `memberOfTitle`, `noMembers`, `approachLabel`, `approachUmbrella`, `approachSingle` (with `{umbrellas}`), `searchMemberOf` |
| `region.json` `startHere` | Optional: a "Quick views" row at the bottom of "Show more filters", with ready-made filter settings. `items` is a list of `{key, label, note}` with `key` one of `meeting` (focuses the search box), `partners` (study partner filter), `join` (initiatives open to new partners that are running or starting), `outreach` (organisations with OMOP work but no member yet); a key whose data is missing is left out. A second click, "Show all" or any filter change ends the preset Add `"before": "<row id>"` (for example `openRow`) to put the row above that filter row instead of at the bottom. |
| `region.json` `changelog` | Optional: a "Change log" section, written by the build: `{"days": [{"date": "19 Dec 2026", "items": ["What changed, and where it came from.", ...]}, ...]}` (or the list of days on its own), newest first. Each day is a folded block with its number of changes; the newest is open. The section goes where `sections.html` has `<!-- CHANGELOG -->`, or at the end. With a `nav` menu, a "Change log" entry is added (set `"nav": "Other label"`, or `false` for none). Rename the texts with `texts` (`title`, `sub`, `show`). Add a line for every change from the first draft on, in the same change |
| `region.json` `sectors` | Optional: groups the categories into sectors. `{"map": {"<category id>": "Research", ...}, "order": ["Research", ...]}`; every category needs a sector. The build writes a "Who takes part, by sector" section (a Pareto table: organisations with known OMOP work per sector, largest first, with share, running total and names; "On the map" counts all) where `sections.html` has `<!-- SECTORS -->`, or at the end, and adds a "Sector" filter row under "Show more filters" (`label`, `tip`; `"filter": false` leaves it out). With a `nav` menu, a "Who by sector" entry is added (`"nav"` renames it, `false` drops it). Rename the table texts with `texts` (`title`, `sub`, `sector`, `omop`, `onMap`, `share`, `running`, `names`). The numbers come from the data, so `checks.py` need not repeat them |
| `{{feedback.<key>}}` in an HTML part | Replaced at build time by that link from `region.json` `feedback` (for example `{{feedback.missingSheet}}`), so the sheet links in `intro.html`, `undermap.html`, `sections.html` and `footer.html` live in one place and `tools/feedback_sheet.py link` updates them all. The build stops if the key is not set |
| `intro.html` | Text under the title: why the map exists, how to use it, how to give feedback |
| `undermap.html` | Optional: shown directly under the map, before the member section and `sections.html` (for example "How this map is generated") |
| `sections.html` | Sections below the map. Keep the elements with `id="bcRows"`, `id="cards"`, `id="dbCards"` and `id="questions"` if you want the cards-per-sector table, the initiative cards, the OMOP database cards (only with `databases[]` in data.json; otherwise its section is removed) and the open questions filled in; leave any of them out to drop that part |
| `footer.html` | Sources |
| `publications.json` | Optional: peer-reviewed papers that show the region taking part in OMOP and OHDSI work. Adds a third map view, "Publications" (beside the databases view, whose layout it reuses): each organisation and database gets a bubble sized by its number of papers and the count after its name, and those without papers are greyed. Side panels of organisations, databases and initiatives get a "Publications (n)" part. A `<div id="pubList">` in `sections.html` (inside a `<section>`) becomes the list: filters (title, journal or author, year, type, involvement, database, organisation, initiative), a papers-per-year chart (click a bar to keep that year) and one row per paper with chips that open the database or organisation on the map. Shape: `{"papers": [{"id", "title", "year", "doi" or "url", "journal", "type", "links": {"dbs": [...], "orgs": [...], "inits": [...]}, "evidence", "read", "checked", "other", "note", "authors"}]}`. `links.dbs` are the region's databases used as data sources; `links.orgs` the region's organisations among the authors' affiliations; each paper needs at least one of them, and every id must be on the map (the build stops otherwise). A paper with `links.dbs` counts as "data used", the rest as "authors only". An organisation's count includes papers that used a database it holds. `read` is `full text` or `abstract only`; `evidence` (where the paper shows the link), `other` and `note` show under "How we checked". `region.json` `publications` renames the texts: `dataLabel`, `authorsLabel`, `dataInText`, `authorsInText` (the labels inside a sentence; default: first letter lower-cased), `title`, `overview`, `panelTitle`, `panelNote`, `topDbsTitle`, `topOrgsTitle`, `evidenceLabel`, `otherLabel`; `viewButtons.pub` renames the view button; `feedback.publicationsSheet` (one paper per row, in publications.json order from row 2) adds a "Report an error" link per paper. `authors` (optional, a list of names as in the paper) shows the first three under the title in the list and in the side panels, with `authorKeys` (optional, one per author in the same order, such as `rijnbeek|p`: surname and first initial, lower-case) makes each name a button that lists all papers with that key, and lets the map search find authors (one result per key, with its number of papers), and `orgAuthors` (optional, `{org id: [author positions]}`: the authors whose affiliation on that paper is that organisation) gives an organisation's side panel the number of its own authors and the names with the most papers, and a database's side panel the authors at its holders on the papers that used it (so also list the holders' ids there), and an initiative's side panel the authors at any map organisation on the papers that name it (so also list its members' ids; reword with `publications.mapAuthorsLabel`) (reword the note with `publications.orgAuthorsNote`), makes the list search find authors, and names any matching authors beyond the first three; leave it out to name organisations only |
| `checks.py` | Optional: keeps the numbers in your text in step with the data. Define `checks(data)` returning a list of `(phrase, value)` pairs, for example `("{} organisations and {} initiatives", (len(data["orgs"]), len(data["initiatives"])))`. After each build, every phrase with `{}` filled in must appear in the page text (tags removed); if one doesn't, the build stops, names it and writes no page |
| `logo.svg` | Optional. The node's logo, drawn faintly in the centre circle (any `viewBox`; shapes without a `fill` are white). See "A logo in the centre" |

The HTML parts are pasted into the page as they are, so you can use the page's own classes
(`box`, `sub`, `lede`, `howto`, `fbgrid`, `fbcard`, ...; see `engine/page_template.html` and the
starter region).

### `data.json`

```json
{
  "categories": [{ "id": "hosp", "label": "Hospitals & care", "short": "Hospitals" }],
  "areas": [
    { "id": "aware",  "label": "Awareness & education" },
    { "id": "etl",    "label": "Mapping & ETL" },
    { "id": "study",  "label": "Studies & study-a-thons" },
    { "id": "bridge", "label": "Primary–secondary data use" }
  ],
  "orgs": [{
    "id": "hospa", "label": "Hospital A", "name": "Example University Hospital A",
    "cat": "hosp", "status": "lead",
    "facts": ["Hosts the regional OHDSI node."],
    "ideas": [],
    "verify": { "level": "node", "note": "", "sheet": null }
  }],
  "initiatives": [{
    "id": "pilot", "label": "Federated pilot", "members": ["hospa"],
    "areas": ["etl", "study"], "status": "Running", "phase": "running",
    "desc": "What it is, in one or two sentences.",
    "open": "An open question, or null.",
    "source": "Where this comes from.",
    "verify": { "level": "toconfirm", "note": "What still needs checking.", "sheet": null }
  }]
}
```

| Field | Values |
| --- | --- |
| `categories[].short` | Short label written on the rim (one or two words) |
| `areas[].id` | Exactly these four: `aware`, `etl`, `study`, `bridge` (each has a fixed colour). You may change the labels. Organisations not in any initiative get `aware` |
| `orgs[].status` | How far the organisation is with OMOP: `lead`, `active` (known OMOP work), `planned`, `declined`, `none` (no known OMOP activity). (`engaged` still works for older data, but use the `engaged` flag below instead) |
| `orgs[].engaged` | Optional `true`: connected with the node (meetings, projects) whatever its OMOP status. Shown as a pink ring beside it and in the "Connection with the node" filter; a node member there (`member`) counts as connected too |
| `orgs[].label` / `name` | Short name on the map / full name in the panel |
| `orgs[].facts` | Short sentences, each ending with its source in brackets where possible |
| `orgs[].ideas` | Optional `{ "type": "...", "text": "..." }` collaboration ideas (shown as not verified) |
| `orgs[].city` | Optional: where the organisation is based, e.g. `"Rotterdam"` or `"Arnhem and Nijmegen"`. Shown in its side panel and found by search |
| `orgs[].member` | Optional `true`: the node has at least one member in this organisation (needs `members` in `region.json`). Usually set from a private overlay, see below |
| `initiatives[].status` | Free text shown on the initiative card, e.g. "Running (test)" |
| `initiatives[].phase` | `running`, `planned` or `ended` (drives the phase filter and the dashed outline) |
| `initiatives[].openTo` | Optional `{v, note, s, g, u}`: whether a new organisation can still join, `v` is `open`, `closed` or `unknown`, with a one-line reason and its graded source. Shows a line on the card and in the panel (an "unknown" links to the initiative's feedback row) and turns on an "Open to new partners" filter under "Show more filters". Texts under `openTo` in `region.json` |
| `initiatives[].contact`, `orgs[].contact` | Optional `{s, u}`: a public contact page (label and https link), shown as "Contact" in an initiative's panel and "Get in touch" in an organisation's panel. Never a personal name or address |
| `initiatives[].checked` | Optional date shown as "Sources last checked"; without it the map takes the latest "read 8 Dec 2026" date in `source` |
| `orgs[].memberOf` | Optional list of `{id, s, g, u}`: umbrella bodies on the map (federation, association, hospital group) this organisation belongs to, with the source of that membership (`s` label, `g` grade, `u` https link). The umbrella's side panel lists its members on the map and lights them up; the member's panel shows "Member of". Turned on by `layers` in `region.json` |
| `orgs[].memberList` | Optional `{n, s, g, u}` on an umbrella body: its total number of members and the member list it comes from, so the panel can say "13 of its 27 members are on the map" |
| `initiatives[].network` | Optional `true`: a data network such as EHDEN or DARWIN EU. Its organisations count as "In a data network" in the "Study partners" filter and side-panel box for researchers; organisations in an initiative with the `study` area count as "In an initiative with OMOP studies". Texts can be changed under `partners` in `region.json` |
| `databases[]` | Optional. Fills a second map view, "OMOP databases": one item per OMOP instance (a database, not a project), placed on a ring by maturity and linked to the organisations that hold it. Fields: `id`, `label` (short, on the map), `name`, `holders` (organisation ids; may be empty if `holderText` is set), `holderText` (holder not on the map yet), `level`, `sources`, and optional texts `size`, `cdm`, `networks`, `studies`, `access`, `note`, `ref` shown in the side panel. Use public sources only |
| `databases[].level` | `study` (study-proven: took part in an OMOP network study with results), `network` (reachable by a federated OMOP network such as EHDEN or DARWIN EU), `mapped` (data in the OMOP CDM), `planned` (planned or under way). The more mature, the closer to the centre |
| `databases[].sources` | Source data types, main one first (it sets the colour; the second sets the outer ring): `ehr_hosp`, `ehr_gp`, `icu`, `claims`, `pharmacy`, `labs`, `registry`, `cohort`, `trial`, `proms`, `genomics` |
| `verify.level` | `confirmed` (checked by someone involved; put who and when in `note`), `node` (from node meetings or notes), `public` (from public sources), `toconfirm` (put what is open in `note`) |
| `verify.sheet` | Optional link to this item's row in a feedback sheet |

Ids are lower-case words; an initiative may share an id with an organisation.

### `region.json`

See [`regions/_starter/region.json`](regions/_starter/region.json) for every field. The main ones:

- `pageTitle`, `searchMeta` (optional; the page's short description for search, built from `title` if left out), `eyebrow` (small label above the title), `title`, `byline` (may contain `<b>`),
  `mapTitle` (for screen readers), `searchPlaceholder`, and optionally `searchPlaceholders` (`{"init": …, "db": …, "pub": …}`: search box examples per map view, shown when that view is picked).
- `hub`: `label` (the node's short name, written in the centre), `logo` (file name or `null`) and
  optionally `logoBox` (`[x, y, width, height]` around the centre, default `[-37, -37, 74, 74]`) to nudge the logo.
  Optionally `labelY` (the name's baseline, default `5`) and `labelSize` (font size in px, default `14`), for
  example to move a smaller name down so a larger logo fits above it.
  Optionally `logoOpacity` (0 to 1; the default is faint, 0.2 in light and 0.16 in dark mode) and `labelOutline`
  (`true`, or `{"color": "#0E1B26", "width": 3.2}`: a dark outline round the name so it reads on a logo in its own
  colours). See "A logo in the centre" below.
- `feedback`: links to a feedback sheet for organisations (`sheet`) and initiatives
  (`initiativesSheet`); `null` hides the feedback links in the panel. Optional `questionsSheet`: a sheet
  tab with one open question per row, in map order from row 2, answers in column D; each open question then gets an
  "Answer" link to its row. Optional `databasesSheet`: a sheet tab with one OMOP database per row, in data.json order
  from row 2, with "Is this correct?" in column K; each database card and side panel then links to its row.
  Every card and side panel shows these row links as a "Report an error" button (in a panel, right under the
  title); optional `reportLabel` changes its text.
  Optional `missingSheet`: the tab for things missing from the map ("Add something missing"). The databases view's
  "Know a database that is missing or wrong?" opens it (without it, `sheet`), and HTML parts can link it with
  `{{feedback.missingSheet}}`. `tools/feedback_sheet.py link` sets every one of these keys; `sourcesSheet` (the
  "Score sources" tab) and `organisationsSheet` are for HTML parts only.
- `statusLabels`, `verify` and `texts`: wording that names your node.
- `extraQuestions`: `[["Topic", "question"]]` added to the open questions.
- `members` (optional): turns on the member layer when some organisations have `"member": true`. Keys:
  `label` (e.g. "node member"), `yes` and `no` (the line in an organisation's panel), `chipYes`
  and `chipNo` (the filter options), `source` (shown under "Where … has members"), and optionally `initPill`
  and `initNo` (an initiative's panel: the pill when members are involved, the line when none are). The layer adds a pink
  dot beside member organisations, a filter row, a line in the panel and a coverage section below the map
  (members per sector, members without known OMOP work, OMOP work without a member). Without it, nothing shows.
- `battleCards`: `cards` (`"07": {"label": ..., "url": "https://...", "local": true}`; `local`
  marks cards written for this region), `byCategory` and `byOrg` (which cards fit, best first;
  `byOrg` overrides the category), `categoryNotes`, and the three panel notes
  (`noteLocal`, `noteGeneral`, `noteNone`). Card `"00"` is the blank card, offered when nothing fits.

The starter links to the international cards 01–06 in the shared OHDSI Battle Cards deck.

### A logo in the centre

The centre circle has a radius of 46 (a 3-wide orange ring inside it), so a logo has a circle of radius about 44
to fill. Recipe, worked out on an earlier map after six rounds by hand:

1. A first draft is a private artifact, so it may show the logo without asking. Ask the logo owner's OK before
   the map is shared beyond the map team; without it, set `"logo": null`.
2. Save the logo as `logo.svg` in its own colours (give every shape a `fill`; shapes without one are drawn white).
   No scripts, no `<style>` hacks: the build refuses scripts, and the settings below replace the style rules.
3. Size it with `python3 regional-map/tools/logo_fit.py path/to/region/logo.svg`: it measures how far the drawing
   reaches from the centre of its `viewBox` and prints the `hub.logoBox` that makes it as large as the circle allows.
4. Set `"logoOpacity": 0.6` (dimmed, so the name reads over it), `"labelOutline": true` (a dark outline round
   the name), and if needed a smaller name with `labelSize` (for example `11`) and `labelY` to centre it.
5. Build, look at the map in light and dark mode, and adjust `labelY` by a unit or two if the name sits off-centre.

## Tools for a region

Scripts in [`tools/`](tools/), each with `--help`. All use the standard library, except where noted.

- `feedback_sheet.py` (needs `openpyxl`, see `tools/requirements.txt`): builds the feedback sheet from a region
  folder (with an Instructions tab first), writes its links into `region.json` and `data.json` (`link`), writes
  the requests that lock the map's and the map team's columns in the live sheet (`locks`), and keeps the live sheet in step with
  the map (`sync`, `check`). Steps in [`PUBLISHING.md`](PUBLISHING.md).
- Research pipeline for the Publications view and the scores (country settings in the region's `research.json`:
  `country`, `pubmedAffiliation`, `dashboardAffiliation`, `nationalDomains`, `officialSources`, `databaseNames`,
  `language`; see `regions/_full-example/research.json`):
  - `collect_publications.py REGION`: leads from the map's own DOIs, the OHDSI dashboard, PubMed and a Europe PMC
    full-text search that includes the region's own database names. A source that does not answer is retried,
    then reported as FAILED with exit code 2 (never as 0 papers); `--allow-partial` goes on without it.
    `--record DIR` saves the responses and `--fixtures DIR` replays them offline.
  - `paper_text.py ID --region REGION`: a paper's metadata, affiliations, abstract and (from PubMed Central) full
    text, with the lines to check; it ends with `READ: full text (PMC)` or `READ: abstract only`.
  - [`research/PAPER-CHECK-BRIEF.md`](research/PAPER-CHECK-BRIEF.md): the brief for checker agents and the batch
    formats; full text whenever it exists, and "abstract only" papers marked for a recheck.
  - `load_publications.py REGION`: turns checked batches into `publications.json` through the name patterns in
    `research/patterns.json`, lists what it left out and why, and asks "add <name> as a database node?" for
    databases a paper used that are not on the map.
  - `score_items.py REGION`: confidence scores for every item in every view from `sources-trust.json` (A 95 to
    E 50), and the Sources section between `<!-- SOURCES:START -->` and `<!-- SOURCES:END -->`. Keeps each
    file's own format and an approval's date while its score is unchanged; a second run changes nothing
    (`--check` exits 1 if a run would change a file).
  - `regionio.py`: shared helper for these scripts (JSON in the file's own format, `research.json`).
- `audit.py`: run before every share and after every batch of changes; `--links` checks every link and DOI,
  `--sheet` the live feedback sheet. Ends with the checks that need a browser.
- `parity.py`: what a reference region (default `regions/_full-example`) has that yours lacks: files, settings,
  fields, sections and menu entries.
- `build_report.py`: the build report of a new map. `build_report.py REGION start` records the start;
  `build_report.py REGION log STEP STATUS --note ...` records
  each step of `NEW-REGION-PROMPT.md` as the build goes (in `research/build-log.json`); `build_report.py REGION`
  writes `research/BUILD-REPORT.md`: every step's status (complete, issues to fix, needs you, skipped, not
  started), the wall-clock time next to the time logged per step (which adds up agents that ran in parallel),
  checked against the files with the audit, the scorer and `parity.py`, and a to-do list to finish the map.
- `logo_fit.py`: the `hub.logoBox` that makes a logo as large as the centre circle allows.
- `checkslib.py`: helpers for a region's `checks.py` (`from checkslib import *`; build.py puts `tools/` on the
  import path): count by the field the text means (`in_network` for one network's databases, not every database
  at the network level), `views(data)` instead of a fixed number of views, `open_questions`, `status_counts`.
- `mapshot.py` (needs `playwright`): a picture of just the map, for slides.

## Keeping some details out of the repository

A node may want to show details on its own published map that should not sit in a public repository,
such as the names of its reviewers. Keep the repository version neutral ("an OKR 1 co-lead") and put the
details back at build time with a private overlay file that you keep elsewhere:

```bash
python3 regional-map/build.py regional-map/regions/my-region --overlay ~/private/my-region-overlay.json
```

```json
{ "files": { "data.json": [["text in the repo", "text to publish instead"]] } }
```

Each pair replaces text in that region file before the build; the build stops if a text is not found,
so the overlay can't silently go stale.

The overlay can also add structured data, applied after the text replacements. Use it for lists a node
shares with its own map but not with a public repository, such as the organisations where it has members:

```json
{
  "region": { "members": { "label": "Node member", "yes": "...", "no": "...", "source": "..." } },
  "data": {
    "orgs": { "hospa": { "member": true } },
    "addOrgs": [{ "id": "newco", "label": "NewCo", "name": "NewCo", "cat": "svc", "status": "none",
                  "facts": [], "ideas": [], "member": true, "verify": { "level": "node", "note": "", "sheet": null } }]
  }
}
```

`region` keys are merged into `region.json`; `data.orgs` sets fields on existing organisations (the build
stops on an unknown id); `data.addOrgs` adds organisations in the same shape as in `data.json`.

## Good practice

- Start from what the node already knows (meeting notes, member lists of organisations, EHDEN data
  partners, EU project partner pages), then ask the people involved to check it.
- Keep personal data off the map: name organisations, not people.
- Write any count in your findings text as a phrase in `checks.py`, so a data change can't leave the text behind.
- Keep a change log in `sections.html` (a `<details>` block per day works well) so reviewers see what moved.

## How the engine works

`engine/page_template.html` holds the page's CSS, layout and script. `build.py` fills its
`{{...}}` placeholders from the region folder and embeds `region.json` and `data.json` as JSON.
Region-specific wording belongs in the region folder, never in the engine.
