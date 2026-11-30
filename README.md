# Podcast Opportunity Explorer

## What it is

Podcast Opportunity Explorer is a transparent screening tool for iHeartMedia content-acquisition managers. It helps them make an initial research queue of active podcast feeds that match a category, language, episode-history, explicit-content, and discovery-score screen. This matters because researchers have limited time and need a reproducible way to identify feeds for deeper review.

The app is a screening tool, not an acquisition recommendation. It does not measure audience size, revenue, ownership, rights, brand safety, or deal value. Every shortlisted feed still needs verified audience analytics plus editorial, commercial, ownership, and rights review.

## Live app

<https://dso576-project-podcast-index.streamlit.app/>

The team tested the link in an incognito browser window. Before submitting, test it again without signing in and wake it if Streamlit has put it to sleep.

## Demo video

<https://www.youtube.com/watch?v=ZsCTqS07-Hw>

## Data

The live app uses `data/podcasts_sample.csv`, a 6,000-row course sample from Podcast Index rather than the full Podcast Index catalog. It therefore reports results only for feeds represented in that sample; a promising feed absent from the sample cannot appear in its queue. Each row is a crawled podcast feed, not necessarily a unique show.

The sample's activity reference date is **August 31, 2026** (latest nonzero episode timestamp: **23:21:02 UTC**). The app defines activity from that timestamp, so "active within 90 days" means the 90 days before the sample reference, not the 90 days before today. A feed is active when its latest episode falls within the selected window before that snapshot date. Language and category are self-declared feed metadata, and repeated nonblank Podcast GUIDs are deduplicated. Blank GUIDs remain because they cannot be deduplicated safely.

## Run on a laptop

In PowerShell, bash, or zsh, run these commands from the repository's parent folder:

```text
cd DSO576-project
uv sync
uv run streamlit run app.py
```

To independently check the two documented default-screen counts:

```text
cd DSO576-project
uv run python check_numbers.py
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
- `test_app.py` — automated regression test for duplicate GUID handling.
- `check_numbers.py` — independent CSV-based count check used in the validation.
- `validation.md` — the working source for `validation.pdf`.
