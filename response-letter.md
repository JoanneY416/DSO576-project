# Response to MVP feedback

This response cites the team's existing GitHub evidence alongside additional
local regression checks. Historical work is not marked unfinished merely because
it was not repeated in this session. The final demo video is included separately
in the hand-in package.

## Required items

### R1 — Coverage

**R1.1.** The app uses a stated English/Spanish, True Crime/Kids/Health/Music,
180-day-or-less decision scope. Its bundled SQLite file has 68,445 rows, confirmed
locally. See `build_decision_scope.py`, `check_full_source.py`, and validation
part 3. The original-source table was committed in ba14faf; public result
verification and screenshots followed in f1fef47. The scope and the restored calculation results match the historical release;
the app now adds a visible GUID-grouping limitation. Historical provenance is in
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
public screenshot recorded in f1fef47. The description reader and source data are unchanged. The restored numerical
policy matches the prior results, and a visible GUID-grouping caveat was added.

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
Three focused regressions protect the SQL checker's source-first deduplication,
exact-tie stability, and blank-GUID key isolation. Two legacy-policy cases now
characterize the explicitly restored placeholder grouping in pandas and SQL;
they do not claim the placeholder identifies a unique show. The removal and
replacement of the reverted-exception tests are documented below.

**R8.4.** Part 4 now consistently explains that `check_standalone.py` checks files
and HTTP health/root responses, not successful page calculation. Page-level
AppTest checks provide separate evidence.

The complete updated suite reports **52 passed**. The complete output is
`verification-evidence/final-tests.txt`.

### R9 — Hardening

**R9.1.** Part 4 describes all five categories and separates local AppTest evidence
from public-browser verification. It includes the exact typed-value checks and
corrects obsolete screenshot statements. The existing
public screenshots retain the restored numerical results. The current UI also
adds a visible warning about shared GUIDs; a new public-browser check is not claimed. PDFs were regenerated and rendered for
layout inspection. A routine signed-out hosting check at hand-in and final video
consistency remain release tasks; neither is presented as completed here.

### R10 — Video

**R10.1.** The final demo video has been recorded using the final public app and
is included as `demo.mp4` in the repository root and hand-in package. It identifies the user's
decision and alternatives, performs the decision steps on screen, points to the
resulting feeds/counts, states the user's next research action and the result's
limits, and shows the README live URL in the browser address bar.

## Optional items

For each optional suggestion, the team either implemented the useful part or
records its decision not to expand the final scope further.

**O1.** All eight category fields are now displayed. We did not add a distinct
selected-match highlight: a feed can match the selected category in more than
one field, and the table already exposes all source category fields for review.
For this first-pass research queue, showing the complete source metadata is more
useful and less likely to imply that one category field establishes thematic fit.

**O2.** Source author/publisher and owner fields are visible, missing values are
labeled, and the app warns that these are not verified legal ownership. Display
tests pass. We do not exclude feeds that appear already owned or affiliated:
these source fields cannot establish current ownership, rights, or deal status.
The app presents them for the manager's ownership review rather than making an
unsupported exclusion.

**O3.** We did not add oldest-episode or update-frequency fields. The final app's
decision is a reproducible first-pass screen for active feeds, for which the
latest-episode activity window and episode-history minimum are the relevant,
explained controls. A calculated update-frequency measure would need a further
definition and reliability treatment that the source metadata cannot support
consistently; it is not needed for the stated screening decision.

**O4.** We retained the deterministic reading order and strengthened its
explanation in validation part 3: discovery score is a Podcast Index signal, not
audience, quality, or acquisition value; ties retain source-row order; and the
episode value is a screening threshold rather than a capped quality score. We
did not turn the order into a recommendation rank, because that would overstate
what the available metadata can support.

**O5.** After the placeholder exception was tested, the user explicitly requested
restoring the legacy first-row-per-nonblank-GUID policy. The release therefore
again groups the known empty-address placeholder as an ordinary nonblank value.
This restores the documented/video True Crime total to 2,679. We do not claim
that grouping resolves collisions or proves a unique-show identity: a caption
beside the count and the definitions explain that unrelated feeds sharing a GUID
can be merged and otherwise eligible feeds omitted. Blank GUID rows remain.
The source snapshot still comes from recorded original-source metadata. A new
full-source future-date audit is not claimed.

**O6.** The wellness case now limits its conclusion to the demonstrated repeatable
feed screen, explicitly says no matched alternative-tool comparison was done,
and identifies PR research as an adjacent use of the same screening task rather
than a campaign-suitability product claim. No comparative evidence was invented.

**O7.** Tag-boundary and hand-checked Spanish sample-ID tests exist. Kids sample
tests assert ordered IDs. Published-scope page tests check counts/table length; the added scope SQL
audit checks every ordered ID for all six results. Three checker regressions
protect first-row duplicate retention, stable exact ties, and blank-GUID keys.
The original-source script still compares source/scope ordered IDs when run.

**O8.** We did not add show/feed links or list export. The app's purpose is to
produce an inspectable research queue, not to transfer or publish a final lead
list. Managers should verify audience, rights, ownership, and contact details in
their approved research workflow before sharing a list; an export could suggest
that the preliminary metadata screen is a completed acquisition recommendation.

**O9.** Commit f1fef47 records public checks and final screenshots, and the
history index records the earlier release; current calculated counts and
ordered IDs were checked against that legacy result, while the data are unchanged. The
team's final release procedure is to open the live URL in a signed-out/incognito
browser immediately before hand-in, wake the deployment if needed, and check the
documented controls and results. This confirms access without sign-in; it does
not replace the automated regression suite or independent data checks.

### GUID policy restoration and tests

The user requested restoration of the legacy policy after the video was finalized.
The placeholder-exemption change was reverted in both pandas and SQL, rather
than overriding the displayed count. `tests/test_placeholder_guid.py` (two
parameterized checks for the now-reverted exception) was removed with that
change. `tests/test_legacy_guid_policy.py` now explicitly characterizes the chosen
first-row grouping in both paths, including its known placeholder limitation.
All other tests are retained. Characterizing the policy is not evidence that
the merged rows are truly the same show. The result limitation is visible in-app.
