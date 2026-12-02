# Response to MVP feedback

## What changed

Thank you for the MVP feedback. We treated the report as a release checklist and
re-tested the deployed app against the original Podcast Index source. The app is
now a research-screening tool for a stated, complete decision scope—not a
6,000-row sample demonstration.

| Feedback item | Response and evidence |
| --- | --- |
| R1 — full data or a complete stated subset | The app now reads `data/podcastindex_decision_scope.db`: 68,445 rows retained from the 4,773,746-row original source. It is complete for the app's stated English/Spanish, True Crime/Kids/Health/Music, 180-day-or-less decision scope. `build_decision_scope.py` reproduces the slice; `check_full_source.py` independently compares it with the unchanged original database. |
| R2 — nonduplicate cases and source/assumption labels | The duplicate Maya case was removed. The app distinguishes source-provided author/publisher and owner fields from verified ownership, and labels missing source fields rather than inferring values. Persona and workflow statements in `validation.md` are labeled as scenarios/assumptions. |
| R3 — show descriptions | Eligible results include **Read a feed description**. Selecting a result shows its complete source-provided description; missing text is stated plainly. The live evidence is in `screenshots/final-description-reader.png`. |
| R4 — language variants | The language control provides base-language family choices such as Spanish (all variants), which includes `es`, `es-es`, `es-mx`, and other Spanish tags in the source. The public Spanish-Music check returned 1,567 eligible feeds and is documented in `screenshots/final-spanish-music-90-days.png`. |
| R5 — controls, funnel, and no-result behavior | The app keeps episode, explicit-content, and score stages separate; typed thresholds reject non-whole or negative values rather than silently changing them; and empty results identify the restrictive rule. The deployed Kids Not-explicit-only case visibly shows 6,377 episode-qualified, 5,916 after content filtering, and 5,826 eligible feeds. |
| R6 — decision rationale and alternatives | `validation.md` documents why the initial screen uses the chosen activity window, episode threshold, score ordering, and a research-queue rather than acquisition-recommendation interpretation. It compares manual directory/publisher research and Rephonic as alternatives and explains why Riverside was not treated as evidence without a relevant user/conversion decision. |
| R7 — independent source check | `check_full_source.py` uses only SQLite against the unchanged 5,156,528,128-byte Podcast Index source; it does not import `app.py`. It verified matching decision-stage counts and ordered eligible IDs for six screens. The source timestamp is 2026-11-28 23:05 UTC. |
| R8 — automated checks | The current suite reports 39 passing tests. It covers UI-published results, language variants, input validation, duplicate handling, author/owner display, hardening sequences, and the description reader. |
| R9 — hardening | The test suite changes controls repeatedly, checks count/table consistency, exercises an empty score-threshold result and invalid typed thresholds, checks tiny result groups, and protects source-data edge cases. Limits remain visible in the app: results are leads for human review, not audience, rights, ownership, or acquisition rankings. |
| R10 — final demonstration | The accompanying final video will show the public deployment, change controls live, explain the complete decision scope and source snapshot, inspect a result's description/source metadata, and state the decision limits. |

## Live-release verification

The public deployment was checked with the six documented screens. Each total
matched the independent full-source result:

| Screen | Eligible feeds |
| --- | ---: |
| True Crime, English variants, 30 days | 2,256 |
| True Crime, English variants, 90 days | 2,679 |
| Kids, English variants, 90 days, Any | 6,283 |
| Kids, English variants, 90 days, Not explicit only | 5,826 |
| Music, Spanish variants, 90 days | 1,567 |
| Health, English variants, 90 days | 20,788 |

Screenshots and the complete funnel evidence are included in `validation.pdf`.
