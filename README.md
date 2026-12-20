# OHDSI Change Leaders Toolkit

[![Code: Apache 2.0](https://img.shields.io/badge/code-Apache%202.0-blue)](LICENSE)
[![Content: CC0 1.0](https://img.shields.io/badge/content-CC0%201.0-lightgrey)](LICENSE-CONTENT.md)
[![Last commit](https://img.shields.io/github/last-commit/cebaldwin/ohdsi-change-leaders-toolkit)](https://github.com/cebaldwin/ohdsi-change-leaders-toolkit/commits/main)

Tools for OHDSI change leaders who want to grow OMOP and the OHDSI community in their own region.

The toolkit grew out of the **Change Leaders & Leadership tutorial** at the OHDSI Global Symposium 2026,
where the OHDSI Battle Cards were first presented, and is a first step towards an OHDSI working group on
change leadership. It is open to every region and node.

**Who it's for:** OHDSI nodes and change leaders who want to show who works with OMOP in their region,
and to explain OHDSI to the people they need on board: data partners, hospital boards, funders,
regulators and researchers.

![The starter map: organisations on the rim, initiatives inside, the OHDSI node in the middle](docs/starter-map.png)

*The starter map that comes with the toolkit (made-up organisations). Build it yourself with the quick start below.*

There are two parts:

| Part | What it does | Start here |
| --- | --- | --- |
| **Regional map** | Builds an interactive map of who works with OMOP in a region: organisations on the rim, initiatives inside, and how the local OHDSI node could support each one. Anyone can make a map of their own region from a few data files. | [`regional-map/`](regional-map/README.md) |
| **OHDSI Battle Cards** | One-page, print-ready pitches of OHDSI and OMOP for one kind of stakeholder (data partners, hospital boards, regulators, funders, ...), as PDF and editable slides. Anyone can build a custom card for their own stakeholders and region. | [`battle-cards/`](battle-cards/README.md) |

The two parts work together: every organisation on a map links to the OHDSI Battle Card that fits it.

## Process only, your content stays yours

This repository holds the process: the map builder, a starter region, the OHDSI Battle Cards 00–06 and
the scripts to build more. It holds no node's own map data or regional cards. Each node keeps its region
folder and regional cards in its own (private) place and builds them with these tools, as the first node
to use the toolkit does.

## Quick start

```bash
# Build the starter map (Python 3.8+, no packages needed)
python3 regional-map/build.py regional-map/regions/_starter
open regional-map/dist/_starter.html

# Start your own region (a region folder can live anywhere, also outside this repository)
cp -R regional-map/regions/_starter regional-map/regions/my-region
python3 regional-map/build.py regional-map/regions/my-region

# See every feature, with invented data
python3 regional-map/build.py regional-map/regions/_full-example
```

For a new country's map, fill in [`regional-map/NEW-REGION-PROMPT.md`](regional-map/NEW-REGION-PROMPT.md) and give it to
Claude Code: it walks through research, papers, the feedback sheet and the audit in order.

To build OHDSI Battle Cards, see [`battle-cards/README.md`](battle-cards/README.md).

## Working with Claude Code

The OHDSI Battle Cards come with a Claude Code skill (`battle-cards/skill/ohdsi-battle-cards`).
Open this folder in Claude Code and it is available as `ohdsi-battle-cards` (linked from
`.claude/skills/`). Ask it, for example, for "a battle card for Belgian hospital boards".

## AI use

Claude Code is used to help build and maintain this repository: writing code, drafting cards and docs,
and running the checks. Every change is reviewed by the maintainer before it is published, and commits
made with Claude's help carry a `Co-Authored-By: Claude` line, so AI involvement stays visible.
[`CLAUDE.md`](CLAUDE.md) holds the rules Claude follows here.

## Where the content comes from

Every fact on a card or the starter map has a source, listed on the card or in the data. The cards
00–06 were researched in October 2026 (the date is on each card) and carry their version in the file name. Each
node keeps its own map data and checks it with the people involved; this repository holds no node's data.

## Feedback, corrections and contributing

- **Spotted a mistake, or have a suggestion?** [Open an issue](https://github.com/cebaldwin/ohdsi-change-leaders-toolkit/issues/new/choose):
  "Bug or correction" or "Suggest a stakeholder or initiative". Corrections come with a source and are
  applied in a normal commit, with a line in the [changelog](CHANGELOG.md).
- **Something sensitive**, such as a personal detail that should not be public? Please report it
  privately instead: see [SECURITY.md](SECURITY.md).
- New regions and new cards are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Maintainers and community

Maintained by Chris Baldwin (OHDSI Netherlands). Reach out through an issue, or privately as described
in [SECURITY.md](SECURITY.md).

Part of the [OHDSI](https://www.ohdsi.org) community. Find your regional community through
[OHDSI Europe](https://www.ohdsi-europe.org) and the [OHDSI forums](https://forums.ohdsi.org).

## How to cite

> Baldwin C. *OHDSI Change Leaders Toolkit* (version 0.1.0). 2026.
> https://github.com/cebaldwin/ohdsi-change-leaders-toolkit

GitHub's "Cite this repository" button gives the same citation from [`CITATION.cff`](CITATION.cff).

## License

The OHDSI Change Leaders Toolkit code (`regional-map/build.py`, `regional-map/engine/`, `regional-map/tools/`,
`battle-cards/skill/`) is licensed under [Apache License 2.0](LICENSE), like the OHDSI tools.

Its content (map data and texts, card specs, cards, input documents, research notes and documentation)
is licensed under the [Creative Commons Zero v1.0 Universal license](LICENSE-CONTENT.md), like The Book
of OHDSI.

See [NOTICE](NOTICE) for what the licenses do not cover (the OHDSI name and logo, and node logos).
