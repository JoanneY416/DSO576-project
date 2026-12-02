# Response to MVP feedback

> Review draft based on commit 66568d3 plus local test/documentation additions.
> Pending items are not claimed complete. Team decisions and final release
> checks remain necessary. No video work was performed in this revision.

## Required items

### R1 — Coverage

**R1.1.** The app uses a stated English/Spanish, True Crime/Kids/Health/Music,
180-day-or-less decision scope. Its bundled SQLite file has 68,445 rows, confirmed
locally. See `build_decision_scope.py`, `check_full_source.py`, and validation
part 3. The original-source comparison is inherited team evidence; the unchanged
publisher original is absent here, so rerun stdout remains pending.

### R2 — Cases

**R2.1.** The duplicate Maya case was removed. Validation part 2 now uses distinct
True Crime-window, Health-outreach, Spanish-Music, and Kids-label decisions.

**R2.2.** Bella, Sofía, and Daniel identify scenario assumptions and cite public
sources for factual premises. Sophie cites pitching guidance, but her specific
role/client/campaign setup must also be explicitly marked as a scenario. The
review revision labels that setup without claiming a real interview. See part 2.

### R3 — Descriptions

**R3.1.** The app's **Read a feed description** selector displays the selected
feed's complete source text, or an explicit missing-description message. See
`app.py`, `test_selected_feed_shows_its_full_description`, and part 4's inherited
public screenshot. Local tests passed; fresh public-browser verification remains
open.

### R4 — Languages

**R4.1.** All-variant language choices include regional tags; exact-tag choices
remain available. `tests/test_language_variants.py` protects tag boundaries and
real-data searches. The sample-ID test hand-checks the three Spanish sample
feeds; the decision-scope page test reproduces 1,567 Music leads. See part 2 and
part 4. Metadata does not establish audience geography or thematic fit.

### R5 — Controls, tiles, and messages

**R5.1(a).** New `tests/test_feedback_inputs.py` enters score 10 and 100 through
the page and verifies the applied value and score-specific no-result message.

**R5.1(b).** The same tests verify score 500 and episode minimum 99999 are used
exactly. Inputs -5 and 1e2 are explicitly rejected without a stale result table.
See `parse_nonnegative_integer` and part 4. All six page-level input checks pass.

**R5.2.** Separate episode and content stages are implemented. The Kids fixture
checks all preferences without changing the episode-only count; the published
page tests cover both Any and Not explicit only. See
`test_kids_episode_and_content_tiles`, `tests/test_published_results.py`, and the
Kids table/screenshots in part 2.

**R5.3.** `empty_result_message` names the explicit preference when that stage
empties the result. A controlled fixture test exercises this condition. The old
sample's empty True Crime query need not remain empty after source expansion;
the message is checked where the content filter actually leaves zero feeds.

### R6 — Alternatives and rationale

**R6.1(a).** Part 1 compares Podcast Index, Rephonic, and proposed manual research
for the acquisition-manager's queue. It distinguishes reproducible filters and
attrition from outside tools' audience/contact evidence. This is a workflow
comparison, not a measured speed or output-equivalence benchmark.

**R6.1(b).** Part 1 names acquisition managers preparing an initial queue for a
selected content gap as users who gain repeatable screening; outside tools
remain needed for contacts, audience, rights, and commercial assessment.

**R6.2(a).** Part 1 gives the existing team's reasons for 90 days and 20 episodes
as adjustable workload defaults, and score/episode/title sorting as deterministic
reading order rather than acquisition quality.

**R6.2(b).** Part 1 explains that Riverside localization requires product,
conversion, retention, and cost evidence absent from feed metadata. This is the
retained reason for not building that workspace, rather than its implementation
status.

### R7 — Verification

**R7.1(a).** `check_full_source.py` independently queries the unchanged publisher
SQLite file without importing the app. Part 3 now adds the archive source,
dataset download instructions, command, and exact snapshot requirement.
**Open:** attach original-source rerun stdout and verify the download-date record.
A current publisher download may be a different snapshot and cannot automatically
reproduce the retained November 28 results.

**R7.1(b).** Part 3 places source/app values side by side for all six screens.
Local page tests reproduce all six app counts, including both Kids preferences.
The source-side values remain prior team evidence until the original-source
rerun is attached.

**R7.2.** Part 3's retained inspection names opening-result feeds including 48
Hours, Always True Crime, and Coffeehouse Crime and explains primary/secondary
category matches.

**R7.3.** Part 3 defines score-descending, episodes-descending, title-ascending
ordering and the API/app/developer-request signal. It now gives the measured
bundled-scope score range 0–9. `verification-evidence/scope-profile.json` records
the local measurement and file hash; it is not a verified original-full-file
range.

### R8 — Tests

**R8.1(a).** README gives `uv run pytest -q`.

**R8.1(b).** Part 4 describes the decisions protected by GUID, screening-rule,
language, input, and published-page tests.

**R8.2.** The missing Kids Any published case and `check_mutation_evidence.py`
were added. The six baseline tests pass; intentionally swapping the page's two
threshold arguments makes all six fail numeric assertions. Part 4 shows every
wrong value and assertion. Full output is in
`verification-evidence/published-baseline.txt` and
`verification-evidence/published-threshold-swap.txt`. This establishes sensitivity
to that error, not every possible error.

**R8.3.** Published-page tests read the same SQLite scope as the app and assert
both the displayed metric and table length. Fixtures add boundary coverage. No
existing test was removed or weakened.

**R8.4.** Part 4 now consistently explains that `check_standalone.py` checks files
and HTTP health/root responses, not successful page calculation. Page-level
AppTest checks provide separate evidence.

### R9 — Hardening

**R9.1.** Part 4 describes all five categories and separates local AppTest evidence
from public-browser verification. It includes the exact typed-value checks and
corrects obsolete screenshot statements. **Open:** final public-browser operation
and layout, visual PDF inspection, and final video consistency. These are release
tasks, not inherent limits, and are not claimed complete.

### R10 — Video

**R10.1. Open.** No new video was produced or reviewed in this revision. The final
video must name and point to the chosen window/feeds or the feed researched first
on the final public app, and satisfy the final handout's delivery/address-bar
requirements.

## Optional items

Observed status follows. For incomplete suggestions, the team's decision and
reason are still required; this revision does not invent those reasons.

**O1.** All eight category fields are now displayed. A distinct selected-match
highlight is absent. Team confirmation of whether this presentation meets the
need remains pending.

**O2.** Source author/publisher and owner fields are visible, missing values are
labeled, and the app warns that these are not verified legal ownership. Display
tests pass. Cases still need the team's decision on already-owned shows.

**O3.** Oldest-episode and update-frequency fields are not displayed. Adoption or
deferral and its reason require the team's decision.

**O4.** The report explains ordering, but the page's discovery-signal description
and tie/capped-episode interpretation remain limited. Further presentation changes
require the team's decision.

**O5.** Source metadata fixes the reference independently of the reduced scope.
First-row nonblank GUID handling remains unchanged; full-source collision and
future-timestamp checks and the resulting rule decision remain open. This review
does not claim that GUID collisions preserve unrelated shows.

**O6.** The wellness case still needs a matched alternative-tool demonstration or
a team revision to its comparative claim. Its PR-agency user also needs explicit
alignment with the app's stated audience. No comparative evidence was invented.

**O7.** Tag-boundary and hand-checked Spanish sample-ID tests exist. Kids sample
tests assert ordered IDs. Published-scope page tests check counts/table length;
the original-source script compares full ordered IDs when run. Additional
order/definition checks remain a team choice.

**O8.** Show/feed links and list export remain absent. Adoption or deferral and
its reason require the team's decision.

**O9.** Prior team records report public checks. No new signed-out public-browser
session was run here; final wake/link/control verification remains open.
