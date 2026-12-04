# Podcast Opportunity Explorer validation

> Evidence update: this report retains the team's committed original-source results and public-app screenshots. Additional local checks verify all six bundled results and their full order. A new publisher-original execution is not claimed. The final demo video is submitted separately as `demo.mp4`; its on-screen walkthrough uses the final public app.

Podcast Opportunity Explorer helps iHeartMedia content-acquisition managers make an initial research queue of podcast feeds to investigate. The app searches a complete, stated 68,445-row decision scope extracted from the 4,773,746-row Podcast Index source snapshot of November 28, 2026. It supports English and Spanish language variants in the True Crime, Kids, Health, and Music categories, using category, activity window, episode history, explicit-content preference, and a discovery-score threshold. It supports research prioritization, not an acquisition decision: the data do not measure audience, rights, ownership, revenue, brand safety, or commercial fit.

## 1. Design

The implemented app serves an iHeartMedia acquisition manager whose queue is too thin and who needs candidates for deeper research. The sidebar makes the screening choices visible: category and language focus the search, an activity window distinguishes recent publishing from older feeds, a minimum episode count screens out very short histories, and explicit-content and discovery-score controls make the queue reviewable rather than opaque. The app shows the attrition at each stage and the resulting feed table so a manager can see how a choice changes the queue.

The design deliberately does not rank feeds as acquisition targets or predict commercial success. Its discovery score is a Podcast Index signal, not audience size, downloads, revenue, ownership, rights, brand safety, or acquisition value. The app labels its output a research queue and states that every candidate needs audience, rights, ownership, editorial, commercial, and brand-safety review.

### Design choices and current alternatives

For the acquisition manager's first-pass research-queue decision, the practical alternative is a manual workflow: search a podcast directory, open publisher pages, listen to recent episodes, and maintain a spreadsheet of possible leads. That is a proposed workflow for this case, not a verified iHeartMedia internal process. [Podcast Index](https://podcastindex.org/) provides a public catalog and API for feed lookup. [Rephonic](https://rephonic.com/) offers topic search, listener and podcast information, contact details, and target-list tools. For the same task of finding leads in a content area, those tools help a manager locate and inspect individual shows; Rephonic serves the manager better when the next step needs audience or contact information, which this app does not contain. Their catalogs and rules differ, so this report does not claim that either tool returns the same count as the Explorer. The Explorer adds one thing at the earlier screening step: an inspectable, repeatable definition of the category, language, activity, episode-history, explicit-content, and discovery-signal screen, including how many feeds each rule removes.

The user for whom that added structure is worth switching to is an iHeartMedia acquisition manager building an initial queue for a selected content gap. Compared with an ad hoc manual directory search, the manager can repeat the same screen, see the applied settings and funnel counts, and hand the resulting list to editorial, audience, ownership, and rights reviewers. This is a design rationale about the first-pass workflow, not measured evidence of faster work or user adoption: the manager must use the current tools and follow-up research for audience, contacts, rights, and commercial assessment.

The defaults are workload-screening choices, not claims that they measure acquisition quality. **Ninety days** is the opening activity window because it produces a broader starting queue than a one-month screen while retaining a visible, user-changeable recency rule; a manager who needs only the freshest leads can select 30 or 60 days, and a manager whose queue is too thin can inspect 180 days. **Twenty episodes** is a starting minimum because it removes very short feed histories from the first review pass while remaining adjustable for a manager who wants to investigate a newer series. It does not prove stability, quality, or commercial value. The table sorts by discovery score, then episode count, then title only to give a deterministic first reading order among feeds that already passed the selected rules. The score is not an acquisition rank; ties and all screening limits remain visible, and the manager must not treat row one as the best partnership target.

The team considered a Riverside localization workspace but did not build it. Riverside's decision requires its own customer language, conversion, retention, support, translation-cost, and product-usage evidence. Podcast-feed metadata can describe creator supply but cannot show whether Riverside customers need a localized interface or whether localization would improve its business outcomes. Building that view from this data alone would overstate what the data can support, so the final product focuses on the implemented iHeartMedia research-screening decision instead.

This boundary reflects the real follow-up information a manager needs. [Google Podcasts Manager](https://newsinitiative.withgoogle.com/resources/trainings/google-podcasts-manager/) describes show- and episode-level analytics such as plays and engagement. [Apple Podcasts for Creators](https://podcasters.apple.com/support/839-transfer-ownership-of-a-podcast) describes ownership verification in a podcast-transfer process. [Spotify for Creators](https://creators.spotify.com/resources/copyright-creator-education) explains that rights claims can restrict or remove episodes. Those sources support keeping audience and rights review outside this feed-metadata screen.


## 2. Cases

### Bella: crime-podcast research queue

Bella is an iHeartMedia acquisition manager. When her current research queue is too thin, she decides whether to widen a True Crime, English-language screen from 30 days to 90 days and which newly included feeds deserve deeper research. Her goal is to find more active, promising shows. She currently relies on manual catalog/search work and needs verified audience analytics plus rights, ownership, or contract review before an acquisition decision. Bella's role, queue-size trigger, workflow, and follow-up steps are scenario assumptions, not verified iHeartMedia practices.

With the same settings—True Crime; English (all variants); at least 20 episodes; any explicit-content preference; and a minimum discovery score of 0—the final live app returned 2,256 eligible feeds at 30 days and 2,679 at 90 days.

![Bella's final 30-day screening result](screenshots/final-true-crime-30-days.png)

![Bella's final 90-day screening result](screenshots/final-true-crime-90-days.png)

The 90-day screen adds 423 feeds to Bella's research queue. That is a broader set of leads, not evidence to acquire any feed. The activity definition is relative to the November 28, 2026 original-source snapshot, not necessarily active today. The stated scope excludes other languages and categories, and each row is a crawled feed rather than necessarily a unique show. Because the result does not show actual audience, Bella first reviews descriptions and source author/owner metadata, then seeks verified audience analytics, rights, ownership, and contract information before deciding which candidate merits contact.

### Sophie: wellness-brand podcast outreach

Sophie Chen is an influencer-partnerships manager at a PR agency representing a wellness brand that plans an early-2027 launch. She must decide which health and wellness podcasts to research for a possible guest appearance by the brand's founder. A poor shortlist wastes outreach time and campaign resources on inactive shows or shows that are unsuitable for the brand's intended audience.

Sophie's identity, PR-agency role, wellness client, launch timing, and screening choices are scenario assumptions, not verified arrangements or an interview with a real person. This is an adjacent application of the same category/language/activity feed-screening task used by the acquisition manager; it does not broaden the product claim to campaign suitability or PR outreach recommendations.

Sophie normally researches a podcast's content, audience, format, and previous guests before pitching it, as [Curzon PR's pitching guidance](https://curzonpr.com/theprinsider/how-to-pitch-to-podcasts-a-playbook-for-pr-firms/) recommends. She could search directories such as Listen Notes and use [Rephonic's podcast-search tool](https://rephonic.com/blog/podcast-search-tool/) to investigate estimated audience, listener demographics, and prior guests. Those alternatives remain necessary: the app's feed metadata cannot establish audience fit, listener engagement, or whether a show accepts outside guests.

In the live app, Sophie selected Health; English (all variants); active within 90 days; at least 20 episodes; any explicit-content preference; and a minimum discovery score of 0.

![Sophie's final health-podcast screening result](screenshots/final-health-90-days.png)

The final app reported 52,609 active English-language feeds inside its stated decision scope, 29,117 matching Health, and 20,788 eligible feeds after the remaining rules. That is an intentionally broad research queue, not a count of podcasts suitable for the campaign. The activity window ends at the original source's November 28, 2026 snapshot, rather than today; feeds outside the stated language/category scope or below the episode threshold are excluded. Each row is a crawled feed, not necessarily a unique show, and repeated nonblank GUIDs are deduplicated while blank GUIDs remain.

The 20,788 feeds are therefore leads for research, not proof of partnership opportunities. In particular, the discovery score is not audience size, downloads, engagement, revenue, or partnership suitability. Sophie should narrow the queue by reviewing source descriptions and author/owner metadata, then check audience demographics and interests, guest format and availability, campaign cost, and scheduling using external research tools, podcast websites, and direct host contact. The data do not contain verified guest metadata, transcripts, audience demographics, or rights availability.

**Verdict — limited support for the first screening step.** The app demonstrably produces a repeatable feed list under Sophie's stated selections. This case has not compared an equivalent search in Listen Notes or Rephonic, so it does not establish that the app is faster or better than those tools. Sophie uses the list only as research input; the next step is to examine descriptions and use external audience, format, cost, and guest-availability research before choosing outreach targets.

### Sofía: Spanish-language nostalgic music and cover versions

This case uses the final Spanish-Music screen with a 20-episode minimum and returns 1,567 research leads. Sofía uses source descriptions to identify possible nostalgic-music and cover-version themes, then investigates them externally. The screen alone does not establish thematic fit, justify a partnership, or demonstrate an advantage over searching Spotify directly. A lower episode minimum is an available alternative, not the setting used for the result and screenshot below.

#### 1. The person and the decision

Sofía is a fictional Spanish-language music content development manager at iHeartMedia. When she identifies a need to add more programming featuring nostalgic music and cover versions to the existing Spanish-language catalog, she looks for potential podcast partners. Her decision is which shows deserve further investigation and contact. If she ultimately selects and promotes shows that do not match that theme, listeners expecting those features could be disappointed and leave. This is a risk assumed for the case, not an observed audience loss.

Her name, specific role, and assignment are scenario assumptions rather than verified internal company arrangements.

#### 2. Her real situation and alternatives

iHeartMedia already has experience with music history content. Its My Cultura launch announcement describes El Flow as exploring reggaeton history, so this case does not assume that the company has no such programming. Another announcement describes Latino USA joining My Cultura for podcast distribution. This is an example of bringing an existing show into the network through a partnership, rather than evidence of an acquisition.

- **Publisher: iHeartMedia.** [iHeartMedia To Launch New Podcast Network ‘My Cultura’ Elevating Latinx Voices and Stories](https://www.iheartmedia.com/press/iheartmedia-launch-new-podcast-network-my-cultura-elevating-latinx-voices-and-stories). Supporting excerpt: “The show takes a historical look at the rise of Reggaeton”.
- **Publisher: iHeartMedia.** [Futuro Media’s “Latino USA” Podcast Joins iHeartMedia’s My Cultura Podcast Network](https://www.iheartmedia.com/press/futuro-medias-latino-usa-podcast-joins-iheartmedias-my-cultura-podcast-network). Supporting excerpt: “will now distribute the podcast version of the show”.

Without our app, the workflow I assume for Sofía is to search Spotify for Spanish-language podcasts featuring nostalgic music and cover versions, read descriptions, and listen to episodes. This is a scenario assumption, not a verified company practice. I have not completed an efficiency comparison between these methods.

Audience interest is a priority in this case: Sofía needs to know whether listeners are interested in nostalgic tracks and cover versions, rather than assuming that a music category establishes demand. Spotify's guidance recommends audience research through surveys, polls, and conversations with creators. **Publisher: Spotify for Creators.** [How to discover and reach your podcast’s target audience](https://creators.spotify.com/resources/podcast-target-audience). Supporting excerpt: “You can ask them questions about themselves, about particular episodes, and what kind of content they like”. This supports audience research as a possible follow-up method; it does not verify iHeartMedia's internal process or this candidate's audience interests.

#### 3. The app in use

**Public app:** [Podcast Opportunity Explorer](https://dso576-project-podcast-index.streamlit.app/).

The final settings were Category = music; Language = Spanish (all variants); Active within = 90 days; Minimum episodes = 20; Explicit-content preference = Any; Minimum discovery score = 0. The live app shows a 68,445-row complete decision scope and the November 28, 2026 source snapshot. It reports 4,276 active selected-language feeds in scope, 1,895 matching Music, 1,569 meeting the episode rule, and 1,567 eligible feeds after duplicate handling. The discovery score is a Podcast Index discovery signal, not a measure of audience size or partnership value.

![Final Spanish-Music screening: all language variants and a 20-episode minimum leave 1,567 research leads](screenshots/final-spanish-music-90-days.png)

The 20-episode minimum is an adjustable workload rule, not Sofía's thematic requirement. Sofía should use the description reader to narrow the 1,567 leads for nostalgic-music and cover-version evidence, then inspect show pages and episodes. Lowering the threshold is possible when she wants newer shows, but it does not establish thematic fit or audience demand.

#### 4. Reading the results for her decision

**Does the number measure what she cares about?** The Spanish-language and music filters support initial screening, but they do not establish that a show features nostalgic music or cover versions. I consider reading descriptions necessary.

The live description reader supplies source text for each selected feed but does not itself classify nostalgia or cover versions. Sofía should select descriptions with apparent thematic relevance, then use external searches to find publisher or show pages and listen to recent episodes. The app does not supply those external links. This is the appropriate next step because category and language metadata do not establish either theme, quality, audience interest, or partnership value.

**Who is in the rows, and who is not?** One row represents a crawled feed, not necessarily a unique show. The program applies valid-date, all-Spanish-variant, Music-category, episode-count, explicit-content, and score filters. It then retains the first occurrence of repeated nonblank Podcast GUIDs; blank GUIDs remain. The Music filter checks all eight category fields, so a result may have Music in a secondary rather than primary category. Activity is measured relative to the original source snapshot, not necessarily today. Feeds outside the stated English/Spanish and four-category decision scope, those failing the selected conditions, and those missing valid dates are absent.

**What outside the data matters?** Sofía needs to know whether the candidate's listeners share her intended audience's interest in nostalgic music and cover versions. The source-provided feed descriptions offer preliminary clues about thematic fit; they do not establish it or reveal listeners' interests. Sofía still needs to review episodes to assess the theme and format. Spotify's audience-research guidance above describes ways to ask listeners what content they enjoy. Such feedback would be evidence to seek in further investigation, not evidence collected in this case. The app table provides no direct evidence of audience-interest fit, and I have not obtained listener feedback for either audience. The risk that mismatched programming could disappoint listeners remains a scenario assumption.

**What could she wrongly conclude?** The 1,567 returned feeds do not prove that all are nostalgic-music or cover-version shows, or that they are the best partnership targets. The list is complete only for the stated scope and metadata rules. Sofía should not treat it as a market-size estimate or as a reason to stop looking elsewhere.

#### 5. The verdict and change request

The app provides a repeatable initial research list, and its implemented description reader gives Sofía a direct first thematic check. The screening result should not determine a partnership decision. She should choose a small set of description-supported leads for show-page, episode, audience, rights, and ownership investigation. I do not yet have sufficient comparative evidence to conclude that the Explorer is faster or better than searching Spotify directly for that later research.

### Daniel: Does "not explicit" mean suitable for children?

Kellen Downey | DSO 576, Module 11 | November 8, 2026

#### 1. The person and the decision

Daniel Reyes is a hypothetical content-acquisition researcher at iHeartMedia. He is preparing a research list for a possible English-language listening slate for children ages 6-9. He must decide which feeds deserve child-focused editorial review, and whether selecting **Not explicit only** makes that list suitable for this purpose. His name, assignment, age range, and screening thresholds are case assumptions, not verified iHeartMedia policies or an interview with an employee.

This is a plausible business need: iHeartMedia's announcement of *Adventures of Curiosity Cove* describes a children's podcast distributed by iHeartPodcasts and intended for children and parents listening together [K1]. However, being in a children's category is not enough. Apple distinguishes programming aimed at children from Parenting content aimed at adults, and recommends stating the intended age range in a show's description [K2]. Those distinctions matter more to Daniel than the number of results alone.

Without this app, Daniel could build a spreadsheet from directory searches, curated recommendations, publisher descriptions, and listening to episodes. Common Sense Media's family-podcast list provides age recommendations and editorial summaries [K4]. That is a useful alternative for age-related research, though it does not establish that a show's rights are available. This is a proposed workflow supported by the available tools, not a claim about iHeartMedia's internal process.

#### 2. What the live app returned

I compared two searches on the [public Podcast Opportunity Explorer](https://dso576-project-podcast-index.streamlit.app/). Both used **kids**, **English (all variants)**, **90 days**, **20 minimum episodes**, and **minimum discovery score 0**. I changed only the explicit-content preference. Figures 1 and 2 show the live site with these selections visible; they are not screenshots of a local copy.

| Displayed funnel measure | Any | Not explicit only |
| --- | ---: | ---: |
| Loaded scope feeds | 68,445 | 68,445 |
| Active selected-language feeds | 52,609 | 52,609 |
| Matching category | 8,849 | 8,849 |
| Meeting episode minimum | 6,377 | 6,377 |
| After content filter | 6,377 | 5,916 |
| Meeting score minimum | 6,377 | 5,916 |
| Eligible feeds | 6,283 | 5,826 |

The **Not explicit only** screen reduces the final research queue by 457 feeds (6,283 to 5,826). It is not a measured improvement in child suitability: a source explicit flag is not an independently reviewed age rating, and no age-suitability outcome was collected.

The final result list is much larger than the prior sample screen, so Daniel does not infer child suitability from the first displayed rows or discovery-score order. He uses the app's implemented description reader, author/publisher, and owner source fields to choose a small set for external age-focused research. Those metadata fields remain leads, not a content review or rights verification.

#### 3. Reading the result for Daniel's decision

**Does the number measure what he cares about?** 5,826 is the count of feeds passing the selected metadata rules. Daniel needs a count of shows appropriate for a particular child audience. The two measures are different. This is **kind 3 in handout 11.5: a stand-in instead of the real thing**. Neither the `kids` category nor explicit flag 0 measures developmental fit, educational value, sensitive themes, or a specific age range. Apple's documentation also distinguishes show-level and episode-level explicit labels and notes that incorrectly unlabeled episodes may later be marked explicit [K3]. I therefore treat the flag as source metadata, not an independent content review.

**Who is in the rows, and who is not?** The app loads a 68,445-row complete decision scope. A row is a crawled feed, not necessarily a unique show. For this search, it keeps valid episode dates in the 90-day interval ending at the original source snapshot of **November 28, 2026, 23:05 UTC**, English language variants, and a `kids` match in category fields 1-8. It then applies the episode, explicit, and score rules and retains the first qualifying row per nonblank Podcast GUID. Blank GUIDs remain.

Feeds outside the stated English/Spanish and four-category scope, with no valid latest-episode date, below 20 episodes, or otherwise outside the selected rules cannot appear. The 20-episode threshold favors longer histories and could omit a strong new children's show; it is Daniel's provisional workload screen, not evidence of quality. The 5,826/68,445 count is not the share of the podcast market suitable for children.

**What outside the data matters?** Daniel still needs current publisher information, a stated age range, review of actual episodes and advertising, audience evidence, and confirmation of ownership and available rights. The activity window ends at the November 28 source snapshot; it does not verify present availability or a right to license a show. A hosting domain and source owner field are not legal proof of ownership.

**Does the app improve on the alternatives?** It produces an inspectable, repeatable 5,826-feed research queue under fixed rules and lets Daniel apply the same screen again. It does not replace an age-reviewed directory, publisher checks, or editorial listening. Common Sense Media supplies age guidance that this app lacks [K4]. No timed workflow comparison was performed, so I do not claim that the app is faster or produces a better child-facing slate than those alternatives.

#### 4. Independent check

`check_full_source.py` reads the unchanged original SQLite database using SQL and does not import `app.py` or reuse its pandas filtering. It reproduces the decision-stage counts and ordered eligible IDs for both final Kids screens. It separates the episode and explicit stages:

| Independently calculated stage | Any | Not explicit only |
| --- | ---: | ---: |
| After episode minimum alone | 6,377 | 6,377 |
| After explicit-content preference | 6,377 | 5,916 |
| After score rule and GUID deduplication | 6,283 | 5,826 |

The app now shows the episode and post-content-filter stages separately. The final values are correct for the stated rules, and the live screen visibly shows the 6,377 to 5,916 reduction before duplicate handling.

Run from the repository root: `uv run python check_full_source.py`. This verifies the final full-source calculations. It does not validate current publisher facts, age suitability, or every aspect of the deployed code.

#### 5. Verdict and change requests

**Break the interpretation that this is a child-suitable shortlist; retain the app as a preliminary research screen.** Daniel should begin by using source descriptions to identify a small subset that explicitly addresses children, then review age guidance, current episodes, audience, and rights. That is a research priority, not an endorsement: no source category, explicit flag, or discovery score establishes suitability for ages 6–9.

I would not approve any feed for the slate from this output alone. I would combine the app's reproducible filters with age-reviewed recommendations, publisher information, and editorial review. The case supports two general improvements, recorded in `change-requests.md`:

- **CR-09 was implemented:** the app now shows separate episode and explicit-content funnel stages. For the final Kids screen, those counts are 6,377 then 5,916 for Not explicit only, and 6,377 then 6,377 for Any.
- **CR-10 remains partially addressed:** the report explains why an explicit flag is not an age rating, but the app does not yet explain 0, 1, and missing/unknown flags beside the filter/table. Daniel still requires the external checks above.

These changes help other users who need to understand exclusions or content labels. The current table displays all eight category fields, and the description reader implements the description portion of CR-08. Show-page/listening links remain absent. The explicit-flag explanation requested in CR-10 is not fully implemented at the filter/table; the general limitations must not be described as completing that request.

#### Sources and evidence

Public sources were opened on November 8, 2026. The persona and research priorities are my case assumptions and judgments; source-supported facts and observed results are identified above.

- **[K1] iHeartMedia.** [The Black Effect Podcast Network expands into Kids & Family with Adventures of Curiosity Cove](https://www.iheartmedia.com/pressrelease/iheartmedia-and-charlamagne-tha-gods-black-effect-podcast-network-expands-kids-family-genre). Establishes a real children's-content partnership context.
- **[K2] Apple Podcasts for Creators.** [Apple Podcasts: Kids & Family](https://podcasters.apple.com/support/5325-kids-family). Distinguishes child-focused and parent-focused categories and discusses intended age ranges.
- **[K3] Apple Podcasts for Creators.** [Explicit content on Apple Podcasts](https://podcasters.apple.com/support/5440-explicit-content). Explains source-supplied show/episode flags and corrections to unlabeled explicit content.
- **[K4] Common Sense Media.** [Great Podcasts to Listen to as a Family](https://www.commonsensemedia.org/lists/great-podcasts-to-listen-to-as-a-family). A directly inspected alternative with age recommendations and editorial descriptions.
- **[K5] Team repository evidence.** [app.py](https://github.com/JoanneY416/DSO576-project/blob/main/app.py), `check_full_source.py`, and the live screenshots below. The independent check matched the final full-source counts and ordered IDs for both Kids screens; this does not establish age suitability.

#### Live-app screenshots

The figures are direct crops of the live browser viewport, retaining every selected control, the result summary, and the feed-title list. Full-width originals are included in `screenshots/` for the remaining columns and funnel cards. No values were recreated or edited.

![Figure 1. Any explicit-content preference: 6,283 eligible feeds. All other settings are held fixed.](screenshots/final-kids-any-90-days.png)

![Figure 2. Not explicit only: 5,826 eligible feeds, with the 5,916 post-content-filter count visible.](screenshots/final-kids-not-explicit-90-days.png)


## 3. Results

### Main results and definitions

The main result is an ordered list of eligible podcast feeds for a selected category and language screen, plus the list's count and funnel counts. One row is one Podcast Index feed, not necessarily one unique show. A feed is eligible when its latest nonzero episode timestamp is inside the selected activity window ending at the source snapshot; its normalized language is the selected base language or one of that language's regional variants; its category occurs in `category1` through `category8`; its episode count and discovery score meet the selected minimums; and it meets the selected explicit-content preference. Repeated nonblank `podcastGuid` values are deduplicated by retaining the first source row; blank GUIDs remain as separate feeds. This legacy rule also groups the known empty-address placeholder. Unrelated feeds can share that GUID, so some otherwise eligible feeds may be omitted; the queue count is not a verified number of unique shows. This limitation is also stated beside the app's results. The displayed list is ordered by discovery score descending, then episode count descending, then title ascending; exact ties retain source-row order. Discovery score is a Podcast Index app/developer-request signal, not audience size, quality, or acquisition value. In the bundled 68,445-row decision scope, the observed score range is 0–9 (measured directly from SQLite during this revision). This is an observed scope range, not a claimed theoretical range or a verified range for the original full database.

The independent source is Podcast Index's original SQLite file, `podcastindex_feeds.db`, downloaded from the publisher and kept unchanged outside this repository. The checked copy is **5,156,528,128 bytes**, was modified **2026-11-28 23:11:39 UTC**, contains **4,773,746 feeds**, and has a latest valid episode timestamp of **2026-11-28 23:05:00 UTC**. This is the period/snapshot for every full-source result below.

### Independent full-source check

`check_full_source.py` opens the original SQLite file read-only and imports neither `app.py` nor its pandas calculations. It calculates its own funnel and ordered IDs in SQLite. Run it from the repository root:

```text
cd DSO576-project
uv run python check_full_source.py
```

| Main result / settings | Independent original-source result | Final live-app result | Status |
| --- | ---: | ---: | --- |
| True Crime; English variants; 30 days; 20 episodes; Any; score 0 | 2,256 eligible feeds | 2,256 eligible feeds | Live deployment passed; do not use the old sample count of 3 |
| True Crime; English variants; 90 days; 20 episodes; Any; score 0 | 2,679 eligible feeds | 2,679 eligible feeds | Live deployment passed; do not use the old sample count of 4 |
| Kids; English variants; 90 days; 20 episodes; Any; score 0 | 6,283 eligible feeds | 6,283 eligible feeds | Live deployment passed; full-source baseline |
| Kids; English variants; 90 days; 20 episodes; Not explicit only; score 0 | 5,826 eligible feeds | 5,826 eligible feeds | Live deployment passed; the episode-only stage is 6,377 and the content filter lowers it to 5,916 before deduplication |
| Music; Spanish variants; 90 days; 20 episodes; Any; score 0 | 1,567 eligible feeds | 1,567 eligible feeds | Live deployment passed; includes regional Spanish tags in one search |
| Health; English variants; 90 days; 20 episodes; Any; score 0 | 20,788 eligible feeds | 20,788 eligible feeds | Live deployment passed; full-source wellness screen |

The 30-day True Crime result was verified in the public deployment on December 1, 2026. The screenshot shows the chosen controls, the original-source snapshot date, all funnel stages, the 2,256 eligible-feed result, and the first rows of the research queue.

![Live True Crime 30-day verification: English variants, 20-episode minimum, Any explicit-content preference, score 0, and 2,256 eligible feeds.](screenshots/final-true-crime-30-days.png)

The same public deployment was checked with the activity window changed to 90 days. It reported 2,679 eligible feeds, matching the independent full-source result.

![Live True Crime 90-day verification: English variants, 20-episode minimum, Any explicit-content preference, score 0, and 2,679 eligible feeds.](screenshots/final-true-crime-90-days.png)

The Kids baseline was also checked in the public deployment. With English variants, 90 days, a 20-episode minimum, Any explicit-content preference, and score 0, it reported 6,283 eligible feeds.

![Live Kids baseline verification: English variants, 90 days, 20-episode minimum, Any explicit-content preference, score 0, and 6,283 eligible feeds.](screenshots/final-kids-any-90-days.png)

The difficult content-filter case was then checked by changing only the explicit-content preference to Not explicit only. The screen shows the episode-qualified group of 6,377, the post-content-filter group of 5,916, and 5,826 eligible feeds after duplicate handling.

![Live Kids Not-explicit-only verification: English variants, 90 days, 20-episode minimum, score 0, a 5,916 post-content-filter count, and 5,826 eligible feeds.](screenshots/final-kids-not-explicit-90-days.png)

The Spanish all-variants Music screen was checked in the public deployment. It reported 1,567 eligible feeds, showing that the screen includes the base Spanish tag and its regional variants rather than only one exact tag.

![Live Spanish all-variants Music verification: 90 days, 20-episode minimum, Any explicit-content preference, score 0, and 1,567 eligible feeds.](screenshots/final-spanish-music-90-days.png)

The Health screen was also verified in the public deployment. With English variants, 90 days, a 20-episode minimum, Any explicit-content preference, and score 0, it reported 20,788 eligible feeds.

![Live Health verification: English variants, 90 days, 20-episode minimum, Any explicit-content preference, score 0, and 20,788 eligible feeds.](screenshots/final-health-90-days.png)

All six documented main-result rows were checked on the public app. Any future difference in count, members, or order must be explained and fixed before submission.

### Reproducing the original-source check (R7.1a)

The original source is Podcast Index's published database archive:
[Podcast Index database archive](https://public.podcastindex.org/podcastindex_feeds.db.tgz).
The course [dataset repository](https://github.com/USC-DSO-576-PS/dataset_podcast-index)
provides `download_data.py`. Its README gives these commands, run one per line:

```text
cd ~/dso576
git clone https://github.com/USC-DSO-576-PS/dataset_podcast-index.git
cd dataset_podcast-index
uv run python download_data.py
cd data
tar -xf podcastindex_feeds.db.tgz
```

If the dataset repository already exists, use that copy rather than cloning over
it. Keep the extracted publisher file unchanged outside this application repo.
Run the check from the application folder, using an explicit path if needed:

```text
uv run python check_full_source.py --database ../dataset_podcast-index/data/podcastindex_feeds.db
```

**Snapshot requirement and remaining evidence:** the archive URL is a changing
publisher export, not a guaranteed archive of November 28, 2026. To reproduce the
reported results, obtain the team's retained unchanged November 28 source file
(5,156,528,128 bytes; source reference 2026-11-28 23:05 UTC). The script checks
that its snapshot matches the bundled metadata. A different downloaded snapshot
requires rebuilding and revalidating the scope and refreshing all affected
results; it must not be presented as matching this release automatically.

The team already committed the original-source comparison and later public
verification; absence of the publisher file on the current machine does not mean
that work was not done. The table above is the retained source/app result record.
The raw original-source terminal log is not in the tracked tree. Preserve or
attach it if available; it must not be fabricated from the table. The date and
file identity are the team's recorded provenance, not a newly observed download;
file modification time alone is not a download receipt.

### Evidence retained in GitHub history

- [ba14faf — decision-scope source and independent checker](https://github.com/JoanneY416/DSO576-project/commit/ba14faf): added the scope database, metadata, original-source script, and source-result table.
- [f1fef47 — public full-scope verification](https://github.com/JoanneY416/DSO576-project/commit/f1fef47): recorded all six public totals and the description-reader observation with screenshots.
- [eff103d — final case refresh](https://github.com/JoanneY416/DSO576-project/commit/eff103d): aligned the personas and cases with the final-scope evidence.

`verification-evidence/history-evidence.json` records exact commit timestamps,
screenshot hashes, and the historical code/data comparison. The scope data are
unchanged. After the legacy GUID policy was restored, all six current funnel
counts and ordered-ID hashes were checked against the earlier results and match,
as recorded in `verification-evidence/guid-policy-restoration.json`. The current
app also adds a visible GUID-grouping limitation; its source code is not claimed
byte-identical to the historical app. The screenshots retain the same selections
and numbers and remain historical public evidence, not a new public-browser run.
The routine final signed-out link check is still appropriate at submission.

### Additional independent SQL check of the shipped scope

```text
uv run python check_scope_results.py
```

This reads the bundled SQLite data with SQL and independently compares every
funnel stage and the complete ordered ID list with the app's pandas calculation
for all six main selections. The output and JSON are retained under
`verification-evidence/scope-results.*`. It also saves the first ten opening
feeds and their actual source descriptions for inspection. All six comparisons
pass. This is an additional calculation/order check; it does not establish
original-to-scope extraction completeness on its own.

The check uncovered a checker defect: SQL had chosen a duplicate winner by
lowest ID instead of first source row, and exact score/episode/title ties had
no stable source-order tiebreaker. Blank-GUID synthetic keys could also collide
with numeric real GUIDs. `check_full_source.py` now uses SQLite source row order
for duplicate winners and exact ties, and keeps blank/nonblank key namespaces
separate. This matches the existing app rules; no app calculation or published
count was changed. Three hand-worked tests fail against the old checker and
pass with the correction. Their original failure output is preserved in
`verification-evidence/sql-checker-before-fix.txt`.

For a completely tied sort key, both calculations preserve source order. The
original-source and extracted-scope SQL comparisons still check their own ordered
results when run; that original-to-scope execution was not repeated here.

### Inspection of the opening result

The first ten feeds in the independent 90-day True Crime result were inspected by ID and source description. They include **48 Hours**, **Always True Crime**, **Coffeehouse Crime**, **Crime Stories with Nancy Grace**, and **Crime World**, which have source descriptions about crime/justice reporting or true-crime storytelling. They also include entries whose primary categories are TV, documentary, news, society, fiction, or leisure. This confirms that the screen matches a category in any of the eight source category fields, rather than claiming that every result's primary category is True Crime. It also reinforces why the list is a research queue requiring human review, not an acquisition ranking.

## 4. Tests and hardening

Run the full suite with `uv run pytest -q`.
### R3.1: reading a selected feed's description

The result table now includes a **Read a feed description** selector. After choosing any eligible
feed, the app shows its complete source-provided description directly below the table. This keeps
the table readable while allowing a researcher to inspect what each result says it is about without
leaving the app. If the source has no description, the app states that explicitly rather than
generating one.

`test_selected_feed_shows_its_full_description` provides a complete description for a selected
feed and asserts that the app helper returns the whole text. Run it with the rest of the suite:

```text
uv run pytest -q
```

This test protects the source-description display; it does not establish that a description proves
audience, rights, ownership, brand safety, or partnership value.

The public deployment was also inspected manually. Selecting **A Tale of Two Hygienists Podcast** shows its source-provided description beneath the selector; the screen does not generate or infer this text.

![Live description-reader verification for A Tale of Two Hygienists Podcast.](screenshots/final-description-reader.png)

The original MVP suite contained 13 tests; the current suite is reported below. The original regression test, `test_screening_keeps_blank_guid_and_removes_repeat_guid`, constructs a three-row example by hand: two rows share a nonblank GUID and one has a blank GUID. It verifies that the app keeps the first nonblank-GUID row, removes the repeated-GUID row, and retains the blank-GUID row. This protects a consequential property of the feed queue: a repeated identified feed should not be counted twice, while a feed without an identifier should not be discarded merely because it cannot be deduplicated safely.

`test_mvp_validation.py` adds coverage for the activity-window boundary, missing episode dates, a category match in `category8`, language selection including English variants, episode and discovery-score boundaries, explicit-content filtering, missing and malformed numeric values during loading, and the empty-result screen. `validate_current_mvp.py` independently recalculates the funnel counts and ordered results for 10 settings directly from the CSV, including the Bella, Sophie, and Sofía screens. `check_standalone.py` checks required bundled files and HTTP health/root responses; it does not prove that the page calculation initialized successfully.

The team ran the verification on November 8, 2026 with:

```text
cd DSO576-project
uv run pytest -q
```

The tests protect four decisions. `test_app.py` protects the queue-counting rule that an identified feed is not counted twice while a blank-GUID feed is retained. `test_mvp_validation.py` protects the screening definitions and user-facing controls: inclusive date and numeric boundaries, category-field matching, exact and all-variant language selection, explicit-content filtering, invalid typed thresholds, the separate episode/content funnel stages, and no-result explanations. The real-data Spanish test protects the decision not to omit Spanish regional tags. `tests/test_published_results.py` starts the Streamlit app and protects the exact scoped-source results a reader uses in the cases: True Crime at 30 days (2,256) and 90 days (2,679), children with Not explicit only (5,826), Spanish music across all variants (1,567), and Health/wellness (20,788). It checks both the displayed eligible-feed card and the displayed table length, so it catches an error in the page's call to the calculation as well as an error inside the calculation.

The published-result and language-variant tests read the same complete decision-scope SQLite data that the app reads; the small hand-worked tests cover boundaries that are hard to guarantee from a changing external source. `validate_current_mvp.py` is a separate CSV-and-standard-library recalculation of the legacy sample rules rather than an import of app logic. `check_standalone.py` checks that required bundled files exist and that Streamlit's health and root HTTP endpoints respond; it does **not** prove that every screen or calculation initialized successfully, which is why the Streamlit app tests are separate.

No MVP test was removed. Three new regressions fail against the old SQL checker and pass after correction; a fourth test compares all six shipped lists and their full order. The new description-column assertion protects R3, the language-family tests protect R4, and the typed-threshold, funnel-stage, and empty-result-message tests protect R5. Each of those changes has a regression test that would fail if its protected behavior disappeared.

### Evidence that tests catch wrong calculations (R8.2)

`tests/test_published_results.py` now includes both Kids preferences, so every
number in R7.1(b) is protected. `check_mutation_evidence.py` runs these same tests
on two disposable app copies: the unchanged code and a copy in which the page
passes the episode and discovery-score thresholds in the wrong positions. The
real application and its data are never modified. Run:

```text
uv run python check_mutation_evidence.py
```

The baseline passed all six cases. In the mutated copy each case failed a numeric
assertion, rather than an import or startup assertion. The following are exact
assertion lines from `verification-evidence/published-threshold-swap.txt`, in the
same order as the cases below:

| Published result | Expected | Mutated result |
| --- | ---: | ---: |
| True Crime, English variants, 30 days | 2,256 | 0 |
| True Crime, English variants, 90 days | 2,679 | 0 |
| Kids, English variants, Any | 6,283 | 0 |
| Kids, English variants, Not explicit only | 5,826 | 0 |
| Music, Spanish variants | 1,567 | 0 |
| Health, English variants | 20,788 | 0 |

```text
E   AssertionError: assert 0 == 2256
E   AssertionError: assert 0 == 2679
E   AssertionError: assert 0 == 6283
E   AssertionError: assert 0 == 5826
E   AssertionError: assert 0 == 1567
E   AssertionError: assert 0 == 20788
```

The complete baseline and failure outputs are retained in `verification-evidence/`.
This experiment demonstrates sensitivity to this specific calculation-call error;
it is not proof that tests detect every possible incorrect definition or ordering.
The original MVP tests remain. One missing published Kids baseline and six
page-level checks for the exact typed inputs in R5.1 were added. The two later
placeholder-exemption cases were replaced when that policy was reverted; the
replacement legacy-policy tests and the reason for this change are documented
in the GUID policy restoration section below. The six-case mutation evidence
shown here is retained from its recorded run.

### Final local regression run

Command: `uv run pytest -q` (executed with the project environment).

```text
....................................................                     [100%]
52 passed in 38.53s
```

Complete stdout: `verification-evidence/final-tests.txt`. The suite now includes
the six-case full-order SQL comparison and the three checker-defect regressions.

The bundled data are unchanged. The current app restores the legacy GUID
grouping and adds an explicit limitation beside the result. These regression
results were obtained locally with the project environment, not on the public
hosting service. The new typed-input tests verify scores 10, 100, and 500 are
used as entered with score-specific empty-result messages; 99999 episodes is
used exactly; -5 and 1e2 are explicitly rejected without a stale table.

### Hardening report — current decision-scope build

This report records repeatable checks of the current repository build, which reads the complete stated decision scope. The automated checks below exercise the local running Streamlit app through AppTest. They do not establish public-host availability or browser layout. The final demo video is a separate walkthrough of the public app; the signed-out public-host check remains a final release step before hand-in.

1. **Heavy everyday use.** `tests/test_hardening.py` changes category, language, and activity-window controls in four different sequences, including returning to the opening True Crime screen. After every change, the test checks that the app has no exception and that the displayed eligible-feed metric equals the number of displayed rows. It found no ignored control, stale table, or count/table mismatch in those sequences.

2. **Unusual selections.** The hardening test enters a discovery-score threshold of 100, which returns no eligible feeds, and confirms that the app names the discovery-score filter in its plain no-result message. It also enters `1e2` as an episode threshold and confirms that the app states the value was not used and shows no stale results. The same input-validation code rejects negative or non-integer typed values; valid large whole-number thresholds are used as entered and receive a filter-specific no-result message when applicable.

3. **Tiny groups.** The test runs True Crime, Spanish variants, 30 days, and a minimum of 1,000 episodes. The screen has four eligible feeds, so the app now displays a small-result warning. It explains that a few records can change the list and labels the result as leads for review rather than a ranking. This warning is the response to the inherent instability of a tiny result; it does not make the feeds representative of the Spanish-language true-crime market.

4. **Data problems.** The duplicate-GUID test confirms that a repeated nonblank GUID is not counted twice while a blank GUID is retained. Loader tests cover zero/missing timestamps, blank episode counts, malformed discovery scores, and whitespace/case normalization. Language tests cover regional tags, including the boundary between `es` and an unrelated tag beginning with the same letters. These tests found the previously reported risk that regional Spanish tags could be omitted; the all-variants rule and its real-data test now protect that behavior. They do not prove that the publisher's source is error-free, so source-metadata limits remain stated beside the results.

5. **Consistency.** The published-result tests compare the displayed card and displayed table for the True Crime, children, Spanish-music, and wellness case selections. The mutation check in the preceding section showed that a wrong page-to-calculation call changes the displayed True Crime result and fails the test. The repository already contains final-scope screenshots and updated case narratives. Those are evidence inherited from commit 66568d3, not newly captured in this review. The historical public records are indexed in part 3, and code/data identity has been checked. The regenerated PDFs were rendered for layout inspection; text extraction confirms the required item numbers and recorded test evidence are present. The final `demo.mp4` walkthrough is included in the hand-in package. A signed-out live-link check immediately before hand-in remains the final release check.


## Explicit restoration of the legacy GUID policy

The user requested restoring the pre-exception GUID-grouped queue after the
placeholder correction was explained. The exception added by commit 289fbd0
was reverted in the app, independent SQL checker, and legacy sample oracle.
The eligible counts are again 2,256 / 2,679 (True Crime 30/90 days), 6,283 /
5,826 (Kids Any/Not explicit only), 1,567 (Spanish Music), and 20,788 (Health).
These are calculated results of the restored policy, not hardcoded display
values. The underlying source data and the uploaded video are unchanged.

The limitation is intentional and visible next to the result: shared or
placeholder GUIDs may merge unrelated feeds and omit otherwise eligible rows.
The count is not a verified unique-show count; the placeholder collision is not
claimed fixed. Other source limitations and the historical source checks remain.

Two placeholder-exemption checks in `tests/test_placeholder_guid.py` were removed
with the reverted feature. Their replacement, `tests/test_legacy_guid_policy.py`,
characterizes the requested legacy grouping in pandas and SQL, including blank
values and case-sensitive nonblank groups. This does not prove identity of the
merged records. The rest of the regression suite is retained.

The complete current suite has 52 passing tests. Its unedited output is shown
in section 4 and saved in `verification-evidence/final-tests.txt`.
