# Podcast Opportunity Explorer

## What it is

Podcast Opportunity Explorer is a transparent screening tool for iHeartMedia content-acquisition managers. It helps them make an initial research queue of active podcast feeds that match a category, language, episode-history, explicit-content, and discovery-score screen. The stated scope is English and Spanish language variants in the True Crime, Kids, Health, and Music categories. This matters because researchers have limited time and need a reproducible way to identify feeds for deeper review.

The app is a screening tool, not an acquisition recommendation. It does not measure audience size, revenue, ownership, rights, brand safety, or deal value. Every shortlisted feed still needs verified audience analytics plus editorial, commercial, ownership, and rights review.

## Live app

<https://dso576-project-podcast-index.streamlit.app/>

The team tested the link in an incognito browser window. Before submitting, test it again without signing in and wake it if Streamlit has put it to sleep.

## Demo video

<https://www.youtube.com/watch?v=ZsCTqS07-Hw>

The submitted `demo.mp4` file is included in the repository root and will be
included in the final hand-in ZIP. The YouTube link is provided only as a viewing
backup.

## Data

The app uses `data/podcastindex_decision_scope.db`, a 68,445-row SQLite scope built from the original Podcast Index database downloaded on November 28, 2026. It includes every source row that the app's supported settings can return: English or Spanish variants, one of the four supported categories, a valid latest-episode timestamp inside the broadest available 180-day window, discovery score at least zero, and any episode count or explicit flag. It is therefore complete for the app's stated scope, but it does not search other languages or categories. Each row is a crawled podcast feed, not necessarily a unique show.

The scope's activity reference date is **November 28, 2026** (latest nonzero episode timestamp: **23:05:00 UTC**). The app defines activity from that timestamp, so "active within 90 days" means the 90 days before the scope reference, not the 90 days before today. A feed is active when its latest episode falls within the selected window before that snapshot date. Language and category are self-declared feed metadata, and repeated nonblank Podcast GUIDs are deduplicated. Blank GUIDs remain because they cannot be deduplicated safely.

## Run on a laptop

In PowerShell, bash, or zsh, run these commands from the repository's parent folder:

```text
cd DSO576-project
uv sync
uv run streamlit run app.py
```

To independently check every documented main result against the original full source:

```text
cd DSO576-project
uv run python check_full_source.py
```

## Run the tests

Run the full regression suite, including tests that exercise the displayed app
results for the documented True Crime, children, Spanish-music, and wellness
cases:

```text
cd DSO576-project
uv run pytest -q
```

## Source author and owner (O2)

The results table shows **Author / publisher (source)** (`itunesAuthor`) and
**Owner (source)** (`itunesOwnerName`) beside each title. Blank, null, or absent
fields display **Not provided by source**. These are source-reported metadata,
not verified legal ownership or rights. A feed is not excluded because of its
owner: the manager can inspect the metadata before doing ownership and rights
research. Filtering, counts, and ranking do not depend on these display fields.

Run the focused ownership-display regression checks (uses the bundled CSV):

```text
uv run python -m unittest discover -s tests -p test_ownership_display.py -v
```

Run the complete pytest suite:

```text
uv run pytest -q
```

## Project files

- `app.py` — Streamlit app and screening rules.
- `test_app.py`, `test_mvp_validation.py`, and `tests/` — automated regression
  tests for screening rules, input handling, language variants, and the
  published case results.
- `check_full_source.py` — independent SQLite-based check against the original Podcast Index database.
- `build_decision_scope.py` — reproducibly rebuilds the complete decision-scope database from the original source.
- `validation.md` — the working source for `validation.pdf`.

## Review checks added after commit 66568d3

The review copy adds a sixth published-result test (Kids with Any explicit
preference), exact typed-input checks from R5.1, and a reproducible mutation check:

```text
uv run python check_mutation_evidence.py
```

It runs six published-result tests on unchanged and intentionally incorrect
app copies, saving complete output in `verification-evidence/`. Success requires
six baseline passes and six numeric-assertion failures in the incorrect copy.
The real application and data are unchanged. These are local checks and do not
replace public-deployment verification.

To reproduce the independent full-source check, obtain the retained unchanged
November 28, 2026 publisher database used for this release, then run:

```text
uv run python check_full_source.py --database ../dataset_podcast-index/data/podcastindex_feeds.db
```

The current export is available from
[Podcast Index](https://public.podcastindex.org/podcastindex_feeds.db.tgz), but it
may contain a different snapshot. See validation part 3 for acquisition steps,
the exact snapshot requirement, and the committed original-source verification records.

To independently compare all six shipped result lists and their full order using
SQL against the app calculation:

```text
uv run python check_scope_results.py
```

This check uses the bundled scope, and supplements the publisher-original check;
it does not prove extraction coverage by itself. Historical public/source
verification is indexed in `verification-evidence/history-evidence.json`.

## Restored GUID-grouped queue definition

At the user's request, the release restores the legacy first-row-per-nonblank-
GUID rule, including shared placeholder values. True Crime/English/90 days/20
episodes/Any/score 0 therefore returns 2,679 rather than 2,680. The app states
beside the result that shared GUIDs may merge unrelated feeds. This is an
intentional grouping definition with a known limitation, not a claim that the
placeholder collision has been resolved. Blank GUID rows remain separate.
