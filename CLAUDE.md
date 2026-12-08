# CLAUDE.md — OHDSI Change Leaders Toolkit

Read at the start of every Claude Code session in this repo.

## What this is

Tools for OHDSI change leaders: `regional-map/` (build a regional OMOP landscape map from a region folder)
and `battle-cards/` (OHDSI Battle Cards and the `ohdsi-battle-cards` skill). On GitHub
(cebaldwin/ohdsi-change-leaders-toolkit), public since 5 Dec 2026. Since 8 Dec 2026 it holds the process only:
no node's map data or regional cards. Those live with each node, outside this repository; see the node's
own repository for how its map is built and published.

## Rules

- Always write "OHDSI Battle Cards" in full. Card copy uses US spelling.
- No personal data (member lists, personal emails, phone numbers) in maps, cards or docs; the repo is public.
- Don't name individual people from node work (reviewers, OKR leads, meeting attendees) in this repo; a node
  can put names back on its own map with a private overlay (`build.py --overlay`). The overlay stays with the node.
- The toolkit is for every region (it grew from the OHDSI Change Leaders tutorial towards a working group).
  Never add a node's own region folder, research notes or regional cards here; they stay with the node.
- Keep the map engine (`regional-map/engine/`, `build.py`) region-neutral; region wording goes in the region folder.
- Every fact on a map or card needs a source; never invent figures.
- Cards: edit the spec, re-render with the skill's scripts; don't hand-edit PDF or PPTX. A change for all
  cards is made on Card 01 first, shown, then rolled out. See `battle-cards/MAINTAINING.md`.
- Commit as `180644212+cebaldwin@users.noreply.github.com` (set in this repo's git config); push after each commit.
