# OHDSI Change Leaders Toolkit

Tools for OHDSI change leaders who want to grow OMOP and the OHDSI community in their own region.

The toolkit grew out of the **Change Leaders & Leadership tutorial** at the OHDSI Global Symposium 2026,
where the OHDSI Battle Cards were first presented, and is a first step towards an OHDSI working group on
change leadership. It is open to every region and node.

There are two parts:

| Part | What it does | Start here |
| --- | --- | --- |
| **Regional map** | Builds an interactive map of who works with OMOP in a region: organisations on the rim, initiatives inside, and how the local OHDSI node could support each one. Anyone can make a map of their own region from a few data files. | [`regional-map/`](regional-map/README.md) |
| **OHDSI Battle Cards** | One-page, print-ready pitches of OHDSI and OMOP for one kind of stakeholder (data partners, hospital boards, regulators, funders, ...), as PDF and editable slides. Anyone can build a custom card for their own stakeholders and region. | [`battle-cards/`](battle-cards/README.md) |

The two parts work together: every organisation on a map links to the OHDSI Battle Card that fits it.

## Worked example: the Netherlands

The first regional map and the first regional cards were built with OHDSI NL, the Dutch node, in 2026:

- the map: [`regional-map/regions/netherlands/`](regional-map/regions/netherlands/)
- the cards: 01–06 (international) and 07–15 (Dutch) in [`battle-cards/cards/`](battle-cards/cards/)

## Quick start

```bash
# Build the Dutch example map (Python 3.8+, no packages needed)
python3 regional-map/build.py regional-map/regions/netherlands
open regional-map/dist/netherlands.html

# Start your own region
cp -R regional-map/regions/_starter regional-map/regions/my-region
python3 regional-map/build.py regional-map/regions/my-region
```

To build OHDSI Battle Cards, see [`battle-cards/README.md`](battle-cards/README.md).

## Working with Claude Code

The OHDSI Battle Cards come with a Claude Code skill (`battle-cards/skill/ohdsi-battle-cards`).
Open this folder in Claude Code and it is available as `ohdsi-battle-cards` (linked from
`.claude/skills/`). Ask it, for example, for "a battle card for Belgian hospital boards".

## Contributing

Corrections, new regions and new cards are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

The OHDSI Change Leaders Toolkit code (`regional-map/build.py`, `regional-map/engine/`, `regional-map/tools/`,
`battle-cards/skill/`) is licensed under [Apache License 2.0](LICENSE), like the OHDSI tools.

Its content (map data and texts, card specs, cards, input documents, research notes and documentation)
is licensed under the [Creative Commons Zero v1.0 Universal license](LICENSE-CONTENT.md), like The Book
of OHDSI.

See [NOTICE](NOTICE) for what the licenses do not cover (the OHDSI name and logo, and node logos).
