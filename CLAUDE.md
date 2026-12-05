# CLAUDE.md — OHDSI Change Leaders Toolkit

Read at the start of every Claude Code session in this repo.

## What this is

Tools for OHDSI change leaders: `regional-map/` (build a regional OMOP landscape map from a region folder)
and `battle-cards/` (OHDSI Battle Cards and the `ohdsi-battle-cards` skill). Private on GitHub
(cebaldwin/ohdsi-change-leaders-toolkit) until Chris decides to make it public. Since 5 Dec 2026 this is the
only source of the OHDSI NL map (built with the private overlay) and of the cards.

## Rules

- Always write "OHDSI Battle Cards" in full. Card copy uses US spelling.
- No personal data (member lists, personal emails, phone numbers) in maps, cards or docs; the repo will be public.
- Don't name individual people from node work (reviewers, OKR leads, meeting attendees) in this repo; a node
  can put names back on its own map with a private overlay (`build.py --overlay`). The OHDSI NL overlay is
  kept in the private OHDSI repo (`okr1-landscape/nl-names-overlay.json`).
- The toolkit is for every region (it grew from the OHDSI Change Leaders tutorial towards a working group);
  keep OHDSI NL as one worked example, not the frame.
- Keep the map engine (`regional-map/engine/`, `build.py`) region-neutral; region wording goes in the region folder.
- Every fact on a map or card needs a source; never invent figures.
- Cards: edit the spec, re-render with the skill's scripts; don't hand-edit PDF or PPTX. A change for all
  cards is made on Card 01 first, shown, then rolled out. See `battle-cards/MAINTAINING.md`.
- NL map: edit `regional-map/regions/netherlands/`, add a change-log line in its `sections.html`, build with
  `--overlay ~/OHDSI/okr1-landscape/nl-names-overlay.json` (the main OHDSI checkout), publish `regional-map/dist/netherlands.html` to https://claude.ai/artifact/7CzKeoKdR7XaQWFdhM1RTa, commit, push.
- Commit as `180644212+cebaldwin@users.noreply.github.com` (set in this repo's git config); push after each commit.
