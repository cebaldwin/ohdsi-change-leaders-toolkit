# Card spec (JSON) — format and length budgets

`scripts/render_card.py` turns this JSON into the card. Six complete, approved examples are in
`assets/examples/` — copy the closest one and edit rather than starting from nothing.

Inline markup allowed in text fields: `**bold**` and footnotes `[^4]` / `[^4,7]` (numbers refer to
the `sources` list, 1-based). Everything else is plain text (it is HTML-escaped).

| Field | Type | Budget / rule |
| --- | --- | --- |
| `number` | "07" | Two digits. Blank template is 00. |
| `title` | string | Stakeholder name, ≤ 40 chars (17 pt, must fit one line). |
| `file_slug` | string (optional) | e.g. `Payers_HTA`; default derived from title. |
| `version`, `date` | "v1", "Oct 2026" | Footer tag. Keep short — long tags push off the page. |
| `constraints` | string | The clarifying-question answers, `;`-separated, **≤ 2 lines (~210 chars)**. Rendered as "(Constraints: …)". |
| `who`, `role`, `why` | string | ≤ 2 lines each (~150 chars). ROLE = 2–3 target roles with what each owns, in brackets. WHY = one sentence. |
| `pitch` | string | 30-second spoken value pitch, 60–75 words, must fit 5 lines. |
| `problem_subhead` | string | "Challenges commonly reported by …" |
| `rows` | 5 objects | see below |
| `use_cases` | 4 × `{title, text, tools[]}` | title ≤ 40 chars; text ≤ 2 lines (~130 chars); 3–5 tools. |
| `value` | 3 × `{v, fn, k, src}` | v ≤ 7 chars; k ≤ 45 chars; src ≤ 60 chars. |
| `numbers` | 6 × `{v, fn, k}` | v ≤ 7 chars; k ≤ 48 chars (2 lines in a narrow tile). |
| `steps` | 4 strings | ≤ 45 chars each — all four must fit on one line. |
| `sources` | list of `{label, url}` | label ≤ 22 chars (short!); `url` null for uploaded documents. All labels together must fit one footer line (≈ 9–12 sources max). |
| `sources_as_of` | "Oct 2026" | |
| `contact` | `{name, email}` (optional) | Defaults to Chris Baldwin / Baldwin_ce@iCloud.com. |
| `model` | string (optional) | Model named in the disclaimer; set to your own exact model name and version. |

Row object:

```json
{"problem": "**Short bold lead.** One or two sentences.",          // ≤ 3 lines in a 30% column (~180 chars incl. lead)
 "themes": ["Theme A", "Theme B", "Theme C"],                       // 3 short themes; red pill
 "solution": "**Short bold lead.** One or two sentences.",          // ≤ 3 lines in a 37% column (~220 chars)
 "tools": ["WhiteRabbit", "Usagi", "Strategus"],                     // 3–6 names; keys of assets/tool_urls.json get linked automatically
 "proof_label": "Speed & reuse",                                     // 1–2 words, amber label
 "proof": "Fact with a footnote[^4]; second fact[^5]."}              // ≤ 4 lines (~230 chars); every figure carries a footnote
```

Tool names: use the exact keys in `assets/tool_urls.json` so they become links (e.g. `SCCS`,
`DeepPLP`, `HADES (CRAN)`, `HMA-EMA catalogue`). `"HADES: CohortMethod"` links both parts. If a
tool is not in the map, add it there with its GitHub repo (or home page if not on GitHub).
