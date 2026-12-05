# Contributing

Everyone taking part agrees to the [Code of Conduct](CODE_OF_CONDUCT.md).

Thank you for helping. You don't need to be a developer: most contributions are corrections to a
map or a new card, made by editing JSON and text files.

## Ways to help

- **Correct a map.** Open an issue (or a pull request) naming the organisation or initiative, what is
  wrong, and a source. People involved in an initiative are the best reviewers.
- **Add your region.** Copy `regional-map/regions/_starter` to `regional-map/regions/<region>` and
  follow [regional-map/README.md](regional-map/README.md). Open a pull request when it builds.
- **Add or adapt an OHDSI Battle Card.** Follow [battle-cards/README.md](battle-cards/README.md).
  Number new cards after the last one in the series.
- **Improve the tools.** Bug fixes and features for `regional-map/build.py`, the map engine and the
  card scripts are welcome; keep the map engine region-neutral.

## Rules for content

- **Every fact needs a source** (a public web page, a paper, or "node meeting, date"), and nothing
  is presented as confirmed until someone involved has checked it (`verify.level`).
- **No personal data.** Don't add member lists, email addresses or phone numbers of individuals.
  Name organisations, not people, unless a person is publicly named in that role (for example a
  project lead on the project's own website).
- **Never invent figures.** Card numbers must come from a source you can link.
- **Spelling.** Card copy uses US spelling. Always write "OHDSI Battle Cards" in full.
- **Be fair to organisations.** "No known OMOP activity" means "we have not heard of any", not "none".

## Pull requests

1. Make your change on a branch.
2. For a map: run `python3 regional-map/build.py regional-map/regions/<region>` and open the page;
   the build stops with a list of problems if the data does not fit together.
3. For a card: render it (see the battle cards README) and check the PDF by eye.
4. Describe what changed and why, with sources.

By contributing you agree that your code is licensed under the Apache License 2.0 and your content
under the Creative Commons Zero v1.0 Universal license, like the rest of the repository.
