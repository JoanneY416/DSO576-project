# Response to MVP feedback

This response cites the team's existing GitHub evidence alongside additional
local regression checks. Historical work is not marked unfinished merely because
it was not repeated in this session. Video remains a separate, unfinished item.

## Required items

### R1 — Coverage

**R1.1.** The app uses a stated English/Spanish, True Crime/Kids/Health/Music,
180-day-or-less decision scope. Its bundled SQLite file has 68,445 rows, confirmed
locally. See `build_decision_scope.py`, `check_full_source.py`, and validation
part 3. The original-source table was committed in ba14faf; public result
verification and screenshots followed in f1fef47. The historical app and scope
are byte-identical to the current release, as recorded in
`verification-evidence/history-evidence.json`. The unchanged publisher original
is not bundled; no new original-source run is claimed.

### R2 — Cases

**R2.1.** The duplicate Maya case was removed. Validation part 2 now uses distinct
True Crime-window, Health-outreach, Spanish-Music, and Kids-label decisions.

**R2.2.** Bella, Sofía, and Daniel identify scenario assumptions and cite public
sources for factual premises. Sophie cites pitching guidance; her specific
role/client/campaign setup is explicitly marked as a scenario without claiming
a real interview. See part 2.

### R3 — Descriptions

**R3.1.** The app's **Read a feed description** selector displays the selected
feed's complete source text, or an explicit missing-description message. See
`app.py`, `test_selected_feed_shows_its_full_description`, and part 4's
public screenshot recorded in f1fef47. The app/data have not changed since that
recorded public inspection, and local tests supplement the retained evidence.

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
The historical source/app table and source metadata are retained and linked
to their commits rather than classified as missing work. Raw publisher-run
console output is not in the tracked tree; it can be attached if the team has it.
A current publisher download may be a different snapshot and must not be used
as if it automatically reproduces the November 28 file. No new original-source
run or independent download-date observation is claimed.

**R7.1(b).** Part 3 places source/app values side by side for all six screens.
Local page tests reproduce all six app counts, including both Kids preferences.
The source-side values are the team's committed prior check. In addition,
`check_scope_results.py` now reproduces every stage and ordered eligible ID on
the shipped scope using SQL independently of the app's pandas filters; all six
cases agree. This supplements, and does not replace, original-source evidence.

**R7.2.** Part 3 identifies opening-result feeds including 48 Hours, Always
True Crime, and Coffeehouse Crime and explains primary/secondary category matches.
The new scope audit saves all first-ten IDs, categories, and source descriptions
in `verification-evidence/scope-results.json`, making the inspection reproducible.

**R7.3.** Part 3 defines score-descending, episodes-descending, title-ascending
ordering, source order for exact ties, and the API/app/developer-request signal. It now gives the measured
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
both the displayed metric and table length. Fixtures add boundary coverage. The scope audit also checks every ordered ID.
Three focused regressions protect the corrected SQL checker's source-first
deduplication, exact-tie stability, and blank-GUID key isolation. No existing
test was removed or weakened.

**R8.4.** Part 4 now consistently explains that `check_standalone.py` checks files
and HTTP health/root responses, not successful page calculation. Page-level
AppTest checks provide separate evidence.

The complete updated suite reports **50 passed**. The complete output is
`verification-evidence/final-tests.txt`.

### R9 — Hardening

**R9.1.** Part 4 describes all five categories and separates local AppTest evidence
from public-browser verification. It includes the exact typed-value checks and
corrects obsolete screenshot statements. The existing
public screenshots and observations remain applicable because app/data identity
was verified against their commit. PDFs were regenerated and rendered for
layout inspection. A routine signed-out hosting check at hand-in and final video
consistency remain release tasks; neither is presented as completed here.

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

**O6.** The wellness case now limits its conclusion to the demonstrated repeatable
feed screen, explicitly says no matched alternative-tool comparison was done,
and identifies PR research as an adjacent use of the same screening task rather
than a campaign-suitability product claim. No comparative evidence was invented.

**O7.** Tag-boundary and hand-checked Spanish sample-ID tests exist. Kids sample
tests assert ordered IDs. Published-scope page tests check counts/table length; the added scope SQL
audit checks every ordered ID for all six results. Three checker regressions
protect first-row duplicate retention, stable exact ties, and blank-GUID keys.
The original-source script still compares source/scope ordered IDs when run.

**O8.** Show/feed links and list export remain absent. Adoption or deferral and
its reason require the team's decision.

**O9.** Commit f1fef47 records public checks and final screenshots. The new history
index confirms the checked app/data match the current release; these are existing
evidence, not missing work. A fresh signed-out wake/link/control check at hand-in
is still prudent because hosting availability can change. No new browser session
is claimed.
