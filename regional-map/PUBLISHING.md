# Feedback sheet, sharing and publishing a map

How a region map gets its feedback sheet, how both are shared, and how a change reaches the published map.
Written from an earlier map, where each of these steps went wrong once.

## 1. The feedback sheet

Every card and side panel on the map links to its own row of a Google Sheet ("Report an error"), each open
question to its answer cell, and the human verification box to each tab. The sheet is built from the region
folder, so it always matches the map.

```bash
python3 -m venv /tmp/sheetenv && /tmp/sheetenv/bin/pip install -r regional-map/tools/requirements.txt
/tmp/sheetenv/bin/python regional-map/tools/feedback_sheet.py build path/to/region /tmp/region-feedback.xlsx \
  --contact "the <node> map team"
```

The first tab, "Instructions", tells reviewers how to find their row, what the column colours mean, how to
write a correction (in the orange columns, never over the map's own text) and what happens next. `--contact`
names who to ask: an organisation or a public role, never a personal email.

1. Upload the .xlsx to Google Drive and open it with Google Sheets (File > Save as Google Sheets). Give it a
   clear name, for example "<Region> OMOP map (draft) - corrections and suggestions".
2. Turn the support-area columns of the two Verify tabs (F to I) into checkboxes: select them, Insert > Checkbox.
   The .xlsx can only carry a TRUE/FALSE dropdown.
3. Check the colours: in one row of each tab, pick an answer ("Needs correction", "Grade is right", ...). The row
   must colour. If it doesn't, the conversion broke a rule: open Format > Conditional formatting and fix it there.
   Then clear your test answers.
4. Write the tab ids to a file: open each tab and copy the number after `#gid=` from the address bar.
   ```json
   {"Instructions": 0, "Colour key": 1, "Verify initiatives": 123, "Verify organisations": 456, "Verify databases": 789, "Verify publications": 1011,
    "Verify studies": 1213, "Score sources": 1415, "Answer open questions": 1617, "Add something missing": 1819}
   ```
5. Link the map to the sheet; this writes every `feedback.*` key into `region.json` and every `verify.sheet` row
   link into `data.json`, keeping each file's own format:
   ```bash
   python3 regional-map/tools/feedback_sheet.py link path/to/region "<sheet URL>" /tmp/gids.json
   ```
   HTML parts link the tabs with `{{feedback.initiativesSheet}}`, `{{feedback.missingSheet}}` and so on, so they
   follow. "Know a database that is missing?" and "What this draft does not show yet" go to the "Add something
   missing" tab (`feedback.missingSheet`), never to the organisations tab.
6. Lock what reviewers must not change: the Instructions and Colour key tabs, the header rows, and the navy
   (what the map says) and grey (map team) columns. An .xlsx carries no locks into Google Sheets, so this runs
   on the live sheet:
   ```bash
   python3 regional-map/tools/feedback_sheet.py locks path/to/region /tmp/gids.json --out /tmp/locks.json
   ```
   Send the requests in `/tmp/locks.json` as one `spreadsheets.batchUpdate` (Claude with the Google Sheets
   connector does this). Only the sheet's owner can then edit those cells; reviewers keep the orange columns and
   can add rows. Without the locks, a reviewer types over the map's text, and the sheet no longer shows what the
   map says (it happened on an earlier map).
7. Rebuild the map and click a few "Report an error" links: each must open its own row.

Keep the sheet's address and tab ids in the node's own files, not in this repository.

### Keeping the sheet in step with the map

The map links rows by position. Add one paper at the top and every later "Report an error" link opens the row
above its paper. So after every change to the map's items (new, removed or reordered organisations,
initiatives, databases, papers, studies, sources or questions):

```bash
# File > Download > Microsoft Excel (.xlsx) of the live sheet, then:
/tmp/sheetenv/bin/python regional-map/tools/feedback_sheet.py sync path/to/region ~/Downloads/live.xlsx --out /tmp/plan.json
```

`sync` compares every tab with the map and lists the row changes, bottom-up: insert rows (with the format and
dropdowns of the row above), rewrite the prefilled cells of a row, delete a row. It works in place, so the sheet
keeps its file and its link. It refuses when someone has answered in a tab that needs changes; with
`--allow-answered` it still never rewrites or deletes a row that has an answer (an insert keeps answers on their
own rows). Apply the plan in Google Sheets by hand or with Claude and the Google Sheets connector (insert the rows
with `inheritFromBefore`, then write the values), download again and run
`feedback_sheet.py check path/to/region live.xlsx` until it says "In step." Do this before you update the map, in
the same change.

Rebuilding and re-uploading the whole sheet is only right while nobody has answered: a new upload is a new file
with a new link.

## 2. Sharing

- The sheet stays private until you share it. Share it with each reviewer by name, with edit access (Share >
  add their address > Editor). "Anyone with the link" is not needed and exposes the answers.
- The map is shared separately. For a Claude artifact: open the artifact on claude.ai and use the **Share**
  button at the top right of the artifact page. The artifact pane inside the Claude app has no share setting.
- Sharing is done by hand, by the map's owner: nothing in the toolkit shares a sheet or a map.
- A first draft is a private artifact, so it may show the node's logo without asking. Ask the logo owner's OK
  before the map is shared beyond the map team (see the README's "A logo in the centre"); without it, build with
  `"logo": null`.
- A short message for the share dialog (under 300 characters):

  > Here is the first draft of the OMOP map of {REGION}, from public sources only. Could you check what you
  > know? Every card has a "Report an error" link to its row in the feedback sheet, which you can edit. Thank you!

## 3. Publishing a change

1. Make the change in the region folder, with a line in `region.json` `changelog` for it (what changed and where
   it came from), in the same change.
2. Run the scorer if sources or grades changed, then build to a temporary file and run the checks:
   ```bash
   python3 regional-map/build.py path/to/region -o /tmp/region.html
   python3 regional-map/tools/audit.py path/to/region --page /tmp/region.html
   ```
3. Open `/tmp/region.html` in a browser (also served by `python3 -m http.server`, to see that national letters
   show right), in light and dark mode. Fix what you find, then rebuild.
4. Bring the feedback sheet in step (section 1).
5. Update the artifact with the new page. Say "updated", never "published": the artifact keeps its address and
   who it is shared with.
6. Once an artifact is shared with people outside your organisation, an update can be refused the first time.
   Send it again; it goes through the second time.
