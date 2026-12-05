# Netherlands (OHDSI NL)

The first regional map, built for OHDSI NL's 2026 OKR 1 ("positioning OHDSI NL in the Dutch health
ecosystem"): 102 organisations and 42 initiatives as of 5 Dec 2026.

- Live version: https://claude.ai/artifact/7CzKeoKdR7XaQWFdhM1RTa
- `research/`: background notes behind the map (EU projects, hospitals, primary care, Epic, open
  questions), with their sources. Start with `research/OPEN-QUESTIONS-INDEX.md`.
- `logo.svg`: the OHDSI NL windmill, from the node's "What is OHDSI NL?" slide.

## This folder is the source of the live map

Since 5 Dec 2026 the live map is built from here (before that it was built from a private
working repo, whose history ends with the same map). To change the map:

1. Edit `data.json` (organisations, initiatives), `region.json` (labels, card links) or the HTML
   parts (`intro.html`, `sections.html` for findings and the change log, `footer.html` for sources).
2. Add a line to the change log in `sections.html` saying what changed, why, and the source.
3. Build: `python3 regional-map/build.py regional-map/regions/netherlands`. The live map is built with
   OHDSI NL's private overlay (`--overlay`), which puts back the names of the OKR 1 leads and reviewers
   that this repository leaves out.
4. Check `regional-map/dist/netherlands.html` in a browser, then publish that file to the live
   version above and commit.

### Verification

Every organisation and initiative has `verify.level`:

- `confirmed`: checked by someone involved; `note` says who and when (e.g. "the reviewer's name and organisation, 2 Dec 2026").
- `toconfirm`: a key point is still open; `note` says what.
- `node`: from OHDSI NL meetings, OKR notes or the data holders list, not yet checked by those involved.
- `public`: from public sources only.

`verify.sheet` links to the item's row in the "Check what the map says" tab of the feedback sheet.
When a reviewer confirms an item in the sheet, set its level to `confirmed` with a note. A new item
gets a new row in that tab; put the row's link in `verify.sheet` (or `null` until it has one).

### Map screenshot for slides

`python regional-map/tools/mapshot.py regional-map/dist/netherlands.html map.png`
