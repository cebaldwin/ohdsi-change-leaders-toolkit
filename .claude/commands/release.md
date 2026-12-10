---
description: Make a release - move "Unreleased" in CHANGELOG.md into a new version, tag it and create the GitHub release
argument-hint: "[version, e.g. 0.2.0] (optional: proposed from the commits if left out)"
---

Make a release of this repository. Stop and report at the first check that fails.

## 1. Check

- On `main`, working tree clean, and up to date with `origin/main` (`git fetch`, then compare).
- `gh auth status` succeeds. If not, stop: the maintainer signs in themselves.
- The "Unreleased" section of `CHANGELOG.md` has at least one entry. If it is empty, stop: there is nothing to release.

## 2. Choose the version

- Last version: the newest `v*` tag (`git describe --tags --abbrev=0 --match 'v*'`); none means this is the first release.
- If an argument was given ($ARGUMENTS), use it as the version (without a leading "v").
- Otherwise propose one from the commits since the last tag, following Semantic Versioning:
  any `feat:` → minor; only `fix:`, `docs:`, `data:` or `chore:` → patch; a breaking change (`!` after the
  type, or "BREAKING CHANGE" in the body) → major, but minor while the version is still 0.x.
  With no previous tag, propose 0.1.0.
- Show the maintainer the version and the release notes (the Unreleased section, without its heading),
  and **wait for their OK** before changing anything.

## 3. Update the files

- `CHANGELOG.md`: rename `## [Unreleased]` to `## [X.Y.Z] - YYYY-MM-DD` (today), and put a new empty
  `## [Unreleased]` section above it. At the bottom, point `[Unreleased]` to
  `https://github.com/cebaldwin/ohdsi-change-leaders-toolkit/compare/vX.Y.Z...HEAD` and add
  `[X.Y.Z]: .../compare/vPREVIOUS...vX.Y.Z` (or `.../releases/tag/vX.Y.Z` for the first release).
- `CITATION.cff`: set `version` and `date-released`.
- `README.md`: set the version in the "How to cite" line.

## 4. Commit, tag, publish

- Commit only those files: `chore: release vX.Y.Z` (with the usual Co-Authored-By line).
- Annotated tag: `git tag -a vX.Y.Z -m "vX.Y.Z"`.
- Push the commit, then the tag: `git push`, then `git push origin vX.Y.Z`.
- Write the new version's section (without its heading) to a temporary file outside the repo and run
  `gh release create vX.Y.Z --verify-tag --title "vX.Y.Z" --notes-file <that file>`.

## 5. Report

Give the release URL, and the version and date. If any step after the push failed, say exactly which,
so it can be finished by hand; never delete or move a pushed tag without the maintainer's OK.
