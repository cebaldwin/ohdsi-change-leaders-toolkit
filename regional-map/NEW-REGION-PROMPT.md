# Prompt: a new regional OMOP map

Fill in the placeholders, then paste everything below the line into a new Claude Code session in a clone of
this repository. It walks through the whole build in order, so the map starts complete and needs no follow-up
requests such as "add the change log", "add the feedback sheet" or "compare with the reference map".

| Placeholder | What to fill in | Example |
| --- | --- | --- |
| `{COUNTRY}` | The country or region | Exampleland |
| `{LANGUAGE}` | Its main language(s), for searches | Examplish |
| `{REGION_FOLDER}` | Where the region folder goes: outside this repository, with the node's own files | `~/node-maps/region-exampleland` |
| `{REQUESTER}` | Who asked for the map, by role (no private names in the repository) | the chair of the national OHDSI chapter |
| `{NODE}` | The name in the centre of the map | OHDSI Exampleland |
| `{DEADLINE}` | When the first draft is needed, and for what | Monday 4 Jan 2027, first meeting |
| `{SCOPE}` | What is in and out for version 1 | organisations, initiatives, databases, papers; no studies yet |
| `{NAMES_POLICY}` | Whether names of people may appear on the published map | organisations only |
| `{REFERENCE}` | The region to compare with at the end | `regional-map/regions/_full-example` |

---

Build a first draft of the OMOP landscape map of **{COUNTRY}** for {REQUESTER}, with the OHDSI Change Leaders
Toolkit in this repository, by {DEADLINE}. Scope: {SCOPE}. Names: {NAMES_POLICY}.

Ground rules: read `CLAUDE.md` first. The region folder lives in `{REGION_FOLDER}`, outside this repository; put
nothing of it in the repository. Public sources only; every fact has a graded source; never invent figures. Keep a
change log from the first draft on (`region.json` `changelog`, a line per change, in the same change). Every doubt
you meet goes into `region.json` `extraQuestions` **when you meet it**, not at the end: conflicting sources,
unconfirmed holders, unchecked search hits, judgement calls (sector grouping, umbrella bodies, use of a logo,
the suggestions section).

Build log: after each numbered step below, record it, with what you did, how long it took, and anything left
for later, so the build report at the end can tell the map's owner exactly where the map stands. Before step A1,
record the start: `python3 regional-map/tools/build_report.py {REGION_FOLDER} start`. Then after each step:

    python3 regional-map/tools/build_report.py {REGION_FOLDER} log STEP STATUS --note "..." --minutes N [--todo "..."]

STEP is the step's number with its letter (A1 to E18). STATUS is `complete`, `issues` (done, with something left
to fix), `needs-you` (waits on a decision or an action of the map's owner), `skipped` (with the reason in
`--note`) or `not-started`. Log a skipped step too: a step that is not logged shows as "Not started".

### A. Set up (about 10 minutes)

1. `cp -R regional-map/regions/_full-example {REGION_FOLDER}`. It shows every feature. Replace its invented data,
   keep its structure: the verify box, the OHDSI Battle Cards section, findings tabs with "What the findings
   suggest", the sector table (`sectors`), open questions, "What this draft does not show yet", the Sources
   section, the change log, "How this map is generated".
2. Write `region.json`: titles, byline ("first draft, public sources only, not yet checked by anyone involved",
   with the date), `hub.label` = {NODE}, `sectors` for the region's categories, `nav`, and `research.json`
   (country, PubMed affiliation, national web domains, official source names, national database names).
3. Logo: the first draft is a private artifact, so it may show the node's logo without asking. Follow
   "A logo in the centre" in `regional-map/README.md` (`tools/logo_fit.py`, `logoOpacity`, `labelOutline`). Ask the
   logo owner's OK only before the map is shared beyond the map team.

### B. Research (about 30 to 60 minutes, agents in parallel)

4. Copy `regional-map/research/SOURCE-KINDS.md` to `{REGION_FOLDER}/research/SOURCE-EQUIVALENTS.md` and fill the
   national column (brief (c) of `regional-map/research/RESEARCH-PLAYBOOK.md`). Search in {LANGUAGE} too.
5. Run the playbook's briefs in parallel: EU networks and projects, national organisations, OMOP databases with
   their details (size and years, CDM version, networks, studies, access; "Not found in public sources" when
   not found), contact pages (public pages, never a person), and open-to-join status per initiative.
6. Apply the status rule from the playbook to every organisation, the same way everywhere. On a first draft,
   leave a status at `none` when the sources don't settle it: early feedback in the sheet sorts it out.
7. Umbrella bodies: `memberOf` with a source per membership; give `memberList.n` only when a source gives the
   total ("X of Y members"), otherwise leave `n` out.

### C. Publications (about 20 minutes)

8. `python3 regional-map/tools/collect_publications.py {REGION_FOLDER}`: it fails loudly when a source is down;
   rerun until every source answered, and never read a failed source as "no papers".
9. Check each lead with `regional-map/research/PAPER-CHECK-BRIEF.md` (full text whenever it exists; "abstract
   only" papers are marked for a recheck), then `tools/load_publications.py` (answer its "add as a database
   node?" prompts), then apply the status rule again: an author on an included paper makes an organisation active.
10. `python3 regional-map/tools/score_items.py {REGION_FOLDER}`: grades, confidence scores and the Sources section.

### D. Texts, checks and audit (about 20 minutes)

11. Key findings and "What the findings suggest" (for the regional group and for researchers), from the map data
    only. Put every number in `checks.py` as a phrase (use `regional-map/tools/checkslib.py`).
12. Build: `python3 regional-map/build.py {REGION_FOLDER} -o /tmp/{COUNTRY}.html`.
13. Feedback sheet: `regional-map/PUBLISHING.md` section 1 (build with `--contact`, upload, check the colours, link, lock, rebuild).
14. `python3 regional-map/tools/audit.py {REGION_FOLDER} --page /tmp/{COUNTRY}.html --links` and fix every FAIL;
    look at every WARN (status warnings don't block a first draft: the feedback sheet settles them). Then the browser checklist it prints: no console errors, every view and Quick view, light
    and dark mode, national letters from a plain local server.
15. `python3 regional-map/tools/parity.py {REGION_FOLDER} {REFERENCE}`: add what is missing, or say in "What this
    draft does not show yet" why it is left out.

### E. Hand over

16. Publish as a private Claude artifact; for every later change, update it (PUBLISHING.md section 3).
17. Tell the map's owner what needs a human: sharing the feedback sheet and the map with reviewers, which they
    do by hand (PUBLISHING.md section 2), and the open questions for the regional contact (SOURCE-KINDS.md lists
    the standard ones). Ask the logo owner's OK only when the map is to be shared beyond the map team.
    Log the artifact link with step E16: `build_report.py {REGION_FOLDER} log E16 complete --artifact URL`.
18. Build report: `python3 regional-map/tools/build_report.py {REGION_FOLDER}` writes
    `{REGION_FOLDER}/research/BUILD-REPORT.md`: every step with its status (complete, issues to fix, needs you,
    skipped, not started), what was done and found, the time taken, and a to-do list (issues to fix, steps not
    done, what needs the map's owner, what to do before sharing wider, what was skipped and why). It checks the
    log against the files: a step logged as complete that the audit, the scorer or the comparison shows is not
    gets "Issues to fix". Fix what you can, rerun it, then give the map's owner the report with the artifact link,
    the wall-clock time and the time each part took, and what the toolkit lacked (add that to the toolkit's issues).
