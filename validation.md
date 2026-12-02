# Podcast Opportunity Explorer validation

Podcast Opportunity Explorer helps iHeartMedia content-acquisition managers make an initial research queue of podcast feeds to investigate. The app screens a 6,000-row Podcast Index course sample using category, language, activity window, episode history, explicit-content preference, and a discovery-score threshold. It supports research prioritization, not an acquisition decision: the data do not measure audience, rights, ownership, revenue, brand safety, or commercial fit.

## 1. Design

The implemented app serves an iHeartMedia acquisition manager whose queue is too thin and who needs candidates for deeper research. The sidebar makes the screening choices visible: category and language focus the search, an activity window distinguishes recent publishing from older feeds, a minimum episode count screens out very short histories, and explicit-content and discovery-score controls make the queue reviewable rather than opaque. The app shows the attrition at each stage and the resulting feed table so a manager can see how a choice changes the queue.

The design deliberately does not rank feeds as acquisition targets or predict commercial success. Its discovery score is a Podcast Index signal, not audience size, downloads, revenue, ownership, rights, brand safety, or acquisition value. The app labels its output a research queue and states that every candidate needs audience, rights, ownership, editorial, commercial, and brand-safety review.

### Design choices and current alternatives

For the acquisition manager's first-pass research-queue decision, the practical alternative is a manual workflow: search a podcast directory, open publisher pages, listen to recent episodes, and maintain a spreadsheet of possible leads. That is a proposed workflow for this case, not a verified iHeartMedia internal process. [Podcast Index](https://podcastindex.org/) provides a public catalog and API for feed lookup. [Rephonic](https://rephonic.com/) offers topic search, listener and podcast information, contact details, and target-list tools. For the same task of finding leads in a content area, those tools help a manager locate and inspect individual shows; Rephonic serves the manager better when the next step needs audience or contact information, which this app does not contain. Their catalogs and rules differ, so this report does not claim that either tool returns the same count as the Explorer. The Explorer adds one thing at the earlier screening step: an inspectable, repeatable definition of the category, language, activity, episode-history, explicit-content, and discovery-signal screen, including how many feeds each rule removes.

The user for whom that added structure is worth switching to is an iHeartMedia acquisition manager building an initial queue for a selected content gap. Compared with an ad hoc manual directory search, the manager can repeat the same screen, see the applied settings and funnel counts, and hand the resulting list to editorial, audience, ownership, and rights reviewers. This is a claim about the first-pass workflow only: the manager must use the current tools and follow-up research for audience, contacts, rights, and commercial assessment.

The defaults are workload-screening choices, not claims that they measure acquisition quality. **Ninety days** is the opening activity window because it produces a broader starting queue than a one-month screen while retaining a visible, user-changeable recency rule; a manager who needs only the freshest leads can select 30 or 60 days, and a manager whose queue is too thin can inspect 180 days. **Twenty episodes** is a starting minimum because it removes very short feed histories from the first review pass while remaining adjustable for a manager who wants to investigate a newer series. It does not prove stability, quality, or commercial value. The table sorts by discovery score, then episode count, then title only to give a deterministic first reading order among feeds that already passed the selected rules. The score is not an acquisition rank; ties and all screening limits remain visible, and the manager must not treat row one as the best partnership target.

The team considered a Riverside localization workspace but did not build it. Riverside's decision requires its own customer language, conversion, retention, support, translation-cost, and product-usage evidence. Podcast-feed metadata can describe creator supply but cannot show whether Riverside customers need a localized interface or whether localization would improve its business outcomes. Building that view from this data alone would overstate what the data can support, so the final product focuses on the implemented iHeartMedia research-screening decision instead.

This boundary reflects the real follow-up information a manager needs. [Google Podcasts Manager](https://newsinitiative.withgoogle.com/resources/trainings/google-podcasts-manager/) describes show- and episode-level analytics such as plays and engagement. [Apple Podcasts for Creators](https://podcasters.apple.com/support/839-transfer-ownership-of-a-podcast) describes ownership verification in a podcast-transfer process. [Spotify for Creators](https://creators.spotify.com/resources/copyright-creator-education) explains that rights claims can restrict or remove episodes. Those sources support keeping audience and rights review outside this feed-metadata screen.


## 2. Cases

### Bella: crime-podcast research queue

Bella is an iHeartMedia acquisition manager. When her current research queue is too thin, she decides whether to widen a True Crime, English-language screen from 30 days to 90 days and which newly included feeds deserve deeper research. Her goal is to find more active, promising shows. She currently relies on manual catalog/search work and needs verified audience analytics plus rights, ownership, or contract review before an acquisition decision. Bella's role, queue-size trigger, workflow, and follow-up steps are scenario assumptions, not verified iHeartMedia practices.

With the same settings—True Crime; English (all variants); at least 20 episodes; any explicit-content preference; and a minimum discovery score of 0—the live app returned 3 eligible feeds at 30 days and 4 at 90 days.

![Bella's 30-day screening result](bella-30.png)

![Bella's 90-day screening result](bella-90.png)

The 90-day screen adds one feed to Bella's research queue, not evidence to acquire it. The app's active definition is relative to the August 31, 2026 source snapshot, not necessarily active today. Its 6,000-feed sample may omit promising feeds, and each row is a crawled feed rather than necessarily a unique show. Because the result does not show actual audience, Bella waits for verified audience analytics before deciding which candidate is strongest. She is better off using the app only to create an initial queue, then following with manual catalog/search work and audience, rights, and ownership review.

### Sophie: wellness-brand podcast outreach

Sophie Chen is an influencer-partnerships manager at a PR agency representing a wellness brand that plans an early-2027 launch. She must decide which health and wellness podcasts to research for a possible guest appearance by the brand's founder. A poor shortlist wastes outreach time and campaign resources on inactive shows or shows that are unsuitable for the brand's intended audience.

Sophie normally researches a podcast's content, audience, format, and previous guests before pitching it, as [Curzon PR's pitching guidance](https://curzonpr.com/theprinsider/how-to-pitch-to-podcasts-a-playbook-for-pr-firms/) recommends. She could search directories such as Listen Notes and use [Rephonic's podcast-search tool](https://rephonic.com/blog/podcast-search-tool/) to investigate estimated audience, listener demographics, and prior guests. Those alternatives remain necessary: the app's feed metadata cannot establish audience fit, listener engagement, or whether a show accepts outside guests.

In the live app, Sophie selected Health; English (all variants); active within 90 days; at least 20 episodes; any explicit-content preference; and a minimum discovery score of 0.

![Sophie's health-podcast screening result](sophie-health-screening.png)

The app screened the 6,000-feed sample and reported 316 active English-language feeds, 41 matching the Health category, and 29 eligible feeds after the remaining rules. That gives Sophie a manageable initial research shortlist, but it is a count of feeds meeting metadata rules—not a count of podcasts suitable for the campaign. The app's activity window ends at the sample's August 31, 2026 snapshot, rather than today; shows outside the sample or below the episode threshold are excluded. Each row is a crawled feed, not necessarily a unique show, and repeated nonblank GUIDs are deduplicated while blank GUIDs remain.

The 29 feeds are therefore a proxy for partnership opportunities, not proof of them. In particular, the discovery score is not audience size, downloads, engagement, revenue, or partnership suitability. Sophie still needs to check audience demographics and interests, guest format and availability, campaign cost, and scheduling by using external research tools, podcast websites, and direct host contact. The 6,000-row sample contains no guest metadata, episode-level descriptions, or transcripts; although 5,470 feeds have show descriptions, keyword matching would not reliably determine whether they accept guest interviews.

**Verdict — prove.** Sophie is better off using the app to create a structured, reproducible first-pass shortlist than relying only on manual directory searches. She must not use it alone to decide which podcasts to contact or partner with. Given the available data, retaining the transparent screening rules and stated limits is preferable to inventing an unreliable guest-interview indicator; Rephonic and direct research remain the next steps for any shortlisted feed.

### Sofía: Spanish-language nostalgic music and cover versions

Use Podcast Opportunity Explorer to build an initial research list, then read descriptions to check for nostalgic music and cover versions. Set the episode minimum to 0 rather than excluding candidates through an unexamined default. Sonidos y Sonados deserves further investigation, but the results do not justify a partnership decision or establish that the app is more helpful than searching Spotify directly.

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

The initial settings were Category = music; Language = Spanish (es); Active within = 90 days; Minimum episodes = 20; Explicit-content preference = Any; Minimum discovery score = 0. The screenshot shows a sample of 6,000 feeds and a snapshot date of August 31, 2026. There are 23 active selected-language feeds, 2 matching the category, and 1 remaining after the episode minimum. The candidate, Sonidos y Sonados, has 944 episodes and a discovery score of 1. The discovery score is a Podcast Index discovery signal, not a measure of audience size or partnership value.

![Initial screening: a minimum of 20 episodes leaves one candidate](screenshots/spanish-music-baseline.png)

The 20-episode minimum was an app default I used, not Sofía’s requirement. Changing only that minimum to 0, while holding the other visible settings constant, produces 2 candidates. The additional candidate, Saint Nicholas, has 10 episodes. I chose to remove the episode minimum and review descriptions for thematic fit. I have not established whether Saint Nicholas fits the intended theme.

![Comparison: a minimum of 0 episodes produces two candidates](screenshots/spanish-music-no-minimum.png)

#### 4. Reading the results for her decision

**Does the number measure what she cares about?** The Spanish-language and music filters support initial screening, but they do not establish that a show features nostalgic music or cover versions. I consider reading descriptions necessary.

The candidate's [Spotify show page](https://open.spotify.com/show/033ilC6MaZGFF7t7MKojeo) provides a place to investigate the program. Spotify's description text could not be retrieved during this review, so I verified the following episode descriptions on the show's own website (English summaries):

- **June 4, 2026 — Publisher: Sonidos y Sonados.** The [episode description on the show's website](https://sonidosysonados.com/) lists nostalgic tracks featuring Magma and Cai and original/cover pairings involving Lole y Manuel/Medina Azahara and Leonard Cohen/Enrique Morente y Lagartija Nick.
- **October 22, 2026 — Publisher: Sonidos y Sonados.** The [episode description on the show's website](https://sonidosysonados.com/) identifies regular sections, including original/cover pairings involving Chris Kenner/Wilson Pickett and Barrabas/Herbie Mann, and nostalgic selections featuring James Brown and Cosmosoul.

These descriptions support my judgment that the show repeatedly covers Sofía's intended themes and deserves further investigation. The October episode is follow-up content evidence obtained after the app's August snapshot, not information available in that snapshot. I have not listened to the episodes, so this does not establish overall quality, audience interest, or partnership value.

**Who is in the rows, and who is not?** The current repository’s app.py reads podcasts_sample.csv. One row represents a crawled feed, not necessarily a unique show. The program applies valid-date, language, category, episode-count, explicit-content, and score filters. It then retains the first occurrence of repeated nonblank Podcast GUIDs; blank GUIDs remain. The music filter checks all eight category fields, so Saint Nicholas displaying education as its primary category does not by itself demonstrate a filtering error.

The es language selection uses an exact match rather than automatically including every regional Spanish tag; its actual effect has not been checked. Activity is measured relative to the sample’s latest valid timestamp, not necessarily today. Feeds outside the sample, those failing the selected conditions, and those missing valid dates are absent. I have not verified that the live deployment exactly matches the current repository version.

**What outside the data matters?** Sofía needs to know whether the candidate's listeners share her intended audience's interest in nostalgic music and cover versions. Episode descriptions establish thematic fit, but they do not establish listeners' interests. Spotify's audience-research guidance above describes ways to ask listeners what content they enjoy. Such feedback would be evidence to seek in further investigation, not evidence collected in this case. The app table provides no direct evidence of audience-interest fit, and I have not obtained listener feedback for either audience. The risk that mismatched programming could disappoint listeners remains a scenario assumption.

**What could she wrongly conclude?** One returned candidate does not mean that the entire market contains only one relevant show. Lowering the episode minimum produces a second candidate, demonstrating that the count depends on inclusion rules. The data are also a sample. This illustrates kind 2 in handout 11.5: which rows belong. Sofía should not treat this shortlist as a reason to stop looking elsewhere.

#### 5. The verdict and change request

The app can provide an initial research list. Descriptions are still needed to assess thematic fit, and the screening results should not determine a partnership decision. Sonidos y Sonados is worth further investigation. I do not yet have sufficient comparative evidence to conclude that the app helps Sofía more than searching Spotify directly.

My requested improvement is **CR-08: add source-provided show descriptions and show-page or listening links to Podcast Opportunity Explorer’s results**. Both the saved screenshot and the current code’s result table lack this information. Adding it would help me check candidates’ themes and would also serve users researching other topics. Expandable descriptions could preserve the existing filters and ranking. Missing information should be labeled explicitly rather than replaced with generated descriptions. Any actual time savings still need to be tested.

This proposed request is recorded as **CR-08** in the shared change-request log. The screenshot comparison and episode descriptions support the app’s initial-screening role and this improvement, rather than establishing acquisition value or complete market coverage.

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
| Loaded sample feeds | 6,000 | 6,000 |
| Active selected-language feeds | 316 | 316 |
| Matching category | 9 | 9 |
| Meeting episode minimum | 7 | 6 |
| Meeting score minimum | 7 | 6 |
| Eligible feeds | 7 | 6 |

The **Not explicit only** search removes *The Chop Shop Show*, whose source explicit flag is 1. The other six feeds have flag 0. This is a reduction of one out of seven initially eligible feeds, or 14.3%; it is not a measured improvement in child suitability. No age-suitability outcome was collected.

The six remaining feeds, in the app's order, are:

| Feed | Episodes | Discovery score | What the source description supports |
| --- | ---: | ---: | --- |
| The UNspecial Podcast | 91 | 8 | Support and conversations aimed at parents raising children with special needs. |
| Dear Son, | 218 | 7 | Fatherhood and relationships between generations of fathers. |
| Schoolyard Sports with Lane Frank | 272 | 5 | Sports discussion; no verified suitability for ages 6-9. |
| Dreamland Chronicles | 72 | 1 | Bedtime stories described as being for children. |
| Nancy's Nook Podcast | 36 | 1 | Personal life stories aimed at supporting women. |
| Beyond Dollars & Sense | 165 | 0 | Money and life topics, including a Kids & Money series. |

The descriptions above are paraphrases of the bundled CSV, not new listening reviews or verified current publisher statements [K5]. They are not displayed in the current app table. In particular, the highest-ranked result addresses parents, while a lower-scored result describes children's bedtime stories. That is concrete evidence against interpreting the ranking as age suitability.

#### 3. Reading the result for Daniel's decision

**Does the number measure what he cares about?** Six is the count of feeds passing the selected metadata rules. Daniel needs a count of shows appropriate for a particular child audience. The two measures are different. This is **kind 3 in handout 11.5: a stand-in instead of the real thing**. Neither the `kids` category nor explicit flag 0 measures developmental fit, educational value, sensitive themes, or a specific age range. Apple's documentation also distinguishes show-level and episode-level explicit labels and notes that incorrectly unlabeled episodes may later be marked explicit [K3]. I therefore treat the flag as source metadata, not an independent content review.

**Who is in the rows, and who is not?** The app loads a 6,000-row course sample. A row is a crawled feed, not necessarily a unique show. For this search, it keeps valid episode dates in the 90-day interval ending **August 31, 2026, 23:21:02 UTC**, language tags beginning with `en`, and a `kids` match in category fields 1-8. It then applies the episode, explicit, and score rules and retains the first qualifying row per nonblank Podcast GUID. Blank GUIDs remain. The six results have six distinct nonblank GUIDs, so deduplication does not change this comparison.

Feeds outside the sample, with no valid latest-episode date, below 20 episodes, or otherwise outside the selected rules cannot appear. The 20-episode threshold favors longer histories and could omit a strong new children's show; it is Daniel's provisional workload screen, not evidence of quality. The sampling method's representativeness has not been established, so 6/6,000 is not the share of the podcast market suitable for children. Across the input file, 312 rows have missing/zero latest-episode timestamps and cannot pass activity screening [K5].

**What outside the data matters?** Daniel still needs current publisher information, a stated age range, review of actual episodes and advertising, audience evidence, and confirmation of ownership and available rights. The sample's activity window is June 2 through August 31 at the exact UTC times recorded in the audit; it does not verify recent publishing as of this November review. Nothing here confirms present availability or a right to license a show. A hosting domain is not proof of ownership.

**Does the app improve on the alternatives?** It produces an inspectable, repeatable list of six instead of seven feeds under fixed rules, which is useful for organizing research within this sample. It does not replace an age-reviewed directory, publisher checks, or editorial listening. Common Sense Media supplies age guidance that this app lacks [K4]. No timed workflow comparison was performed, so I do not claim that the app is faster or produces a better child-facing slate than those alternatives.

#### 4. Independent check and a misleading label

The attached `check_kellen_case.py` reads the CSV using Python's standard-library `csv` module and loops. It does not import `app.py` or reuse its pandas filtering. It reproduces both live funnel sequences and the complete ordered list of feed titles. It also separates the episode and explicit stages:

| Independently calculated stage | Any | Not explicit only |
| --- | ---: | ---: |
| After episode minimum alone | 7 | 7 |
| After explicit-content preference | 7 | 6 |
| After score rule and GUID deduplication | 7 | 6 |

The app currently applies the explicit filter before calculating the card labeled **Meeting episode minimum**. That is why the card falls from 7 to 6 even though the episode threshold is unchanged. The six-feed final result is correct for the implemented rules; the intermediate label attributes the exclusion to the wrong step. The independent result, settings, source hashes, IDs, and descriptions are saved in `kellen-case-audit.json`.

Run from the repository root: `uv run python check_kellen_case.py`. This verifies these sample calculations against the November 8 observations. It does not validate other settings, current publisher facts, age suitability, or every aspect of the deployed code.

#### 5. Verdict and change requests

**Break the interpretation that this is a child-suitable shortlist; retain the app as a preliminary research screen.** Daniel should begin by checking *Dreamland Chronicles*, because its source description explicitly mentions children's bedtime stories, rather than automatically starting with the highest discovery score. That is a research priority, not an endorsement: the age range, current episodes, audience, and rights still need verification. The parent-oriented descriptions give him a reason to separate those feeds from a child-directed slate; they do not establish that the shows are inappropriate in every context.

I would not approve any feed for the slate from this output alone. I would combine the app's reproducible filters with age-reviewed recommendations, publisher information, and editorial review. The case supports two general improvements, recorded in `change-requests.md`:

- **CR-09: Separate the episode and explicit funnel stages.** Keep an episode-only count, then show a distinct count after the explicit preference. For this case the counts must be 7 then 6 for Not explicit only, and 7 then 7 for Any. Keep the same final feeds and order.
- **CR-10: Explain explicit metadata beside the control and flag.** State that 0 means not marked explicit in the source, not independently reviewed or certified for children. Show the meanings of 0, 1, and missing/unknown values without assigning an age rating or changing eligibility. The warning should apply to every category.

These changes help other users who need to understand exclusions or content labels. Existing CR-07 and CR-08 would also help Daniel inspect category matches and descriptions. This case does not claim that any of these requests have been implemented.

#### Sources and evidence

Public sources were opened on November 8, 2026. The persona and research priorities are my case assumptions and judgments; source-supported facts and observed results are identified above.

- **[K1] iHeartMedia.** [The Black Effect Podcast Network expands into Kids & Family with Adventures of Curiosity Cove](https://www.iheartmedia.com/pressrelease/iheartmedia-and-charlamagne-tha-gods-black-effect-podcast-network-expands-kids-family-genre). Establishes a real children's-content partnership context.
- **[K2] Apple Podcasts for Creators.** [Apple Podcasts: Kids & Family](https://podcasters.apple.com/support/5325-kids-family). Distinguishes child-focused and parent-focused categories and discusses intended age ranges.
- **[K3] Apple Podcasts for Creators.** [Explicit content on Apple Podcasts](https://podcasters.apple.com/support/5440-explicit-content). Explains source-supplied show/episode flags and corrections to unlabeled explicit content.
- **[K4] Common Sense Media.** [Great Podcasts to Listen to as a Family](https://www.commonsensemedia.org/lists/great-podcasts-to-listen-to-as-a-family). A directly inspected alternative with age recommendations and editorial descriptions.
- **[K5] Team repository evidence.** [app.py](https://github.com/JoanneY416/DSO576-project/blob/32315afa09b0917a426c2e2987044a0450bec442/app.py) and [podcasts_sample.csv](https://github.com/JoanneY416/DSO576-project/blob/32315afa09b0917a426c2e2987044a0450bec442/data/podcasts_sample.csv), base commit `32315af`; the accompanying independent audit and live screenshots. Live counts and displayed order matched these two cases, which does not establish parity for every feature.

#### Live-app screenshots

The figures are direct crops of the live browser viewport, retaining every selected control, the result summary, and the feed-title list. Full-width originals are included in `screenshots/` for the remaining columns and funnel cards. No values were recreated or edited.

![Figure 1. Any explicit-content preference: seven eligible feeds. All other settings are held fixed.](screenshots/kellen-kids-any.jpg)

![Figure 2. Not explicit only: six eligible feeds. The Chop Shop Show is removed; the other six remain.](screenshots/kellen-kids-not-explicit.jpg)


### Remaining team cases — required before submission

Add every other team member's completed final case here. The cases together must cover the implemented app's main users and include at least one difficult case. Each case needs a real person, a decision, sources about how that person decides, a live-app screenshot with selections visible, interpretation of the result and data limits, and a verdict.

## 3. Results

### Main results and definitions

The main result is an ordered list of eligible podcast feeds for a selected category and language screen, plus the list's count and funnel counts. One row is one Podcast Index feed, not necessarily one unique show. A feed is eligible when its latest nonzero episode timestamp is inside the selected activity window ending at the source snapshot; its normalized language is the selected base language or one of that language's regional variants; its category occurs in `category1` through `category8`; its episode count and discovery score meet the selected minimums; and it meets the selected explicit-content preference. Repeated nonblank `podcastGuid` values are deduplicated by retaining the first source row; blank GUIDs remain as separate feeds. The displayed list is ordered by discovery score descending, then episode count descending, then title ascending. Discovery score is a Podcast Index app/developer-request signal, not audience size, quality, or acquisition value.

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

The remaining rows are intentionally marked pending until the public app is checked with those exact settings. Any difference in count, members, or order must be explained and fixed before submission.

### Inspection of the opening result

The first ten feeds in the independent 90-day True Crime result were inspected by ID and source description. They include **48 Hours**, **Always True Crime**, **Coffeehouse Crime**, **Crime Stories with Nancy Grace**, and **Crime World**, which have source descriptions about crime/justice reporting or true-crime storytelling. They also include entries whose primary categories are TV, documentary, news, society, fiction, or leisure. This confirms that the screen matches a category in any of the eight source category fields, rather than claiming that every result's primary category is True Crime. It also reinforces why the list is a research queue requiring human review, not an acquisition ranking.

## 4. Tests

Run the full suite with the command in the README:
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

The automated suite contains 13 tests. The original regression test, `test_screening_keeps_blank_guid_and_removes_repeat_guid`, constructs a three-row example by hand: two rows share a nonblank GUID and one has a blank GUID. It verifies that the app keeps the first nonblank-GUID row, removes the repeated-GUID row, and retains the blank-GUID row. This protects a consequential property of the feed queue: a repeated identified feed should not be counted twice, while a feed without an identifier should not be discarded merely because it cannot be deduplicated safely.

`test_mvp_validation.py` adds coverage for the activity-window boundary, missing episode dates, a category match in `category8`, language selection including English variants, episode and discovery-score boundaries, explicit-content filtering, missing and malformed numeric values during loading, and the empty-result screen. `validate_current_mvp.py` independently recalculates the funnel counts and ordered results for 10 settings directly from the CSV, including the Bella, Sophie, and Sofía screens. `check_standalone.py` verifies that the app runs from the bundled repository files.

The team ran the verification on November 8, 2026 with:

```text
cd DSO576-project
uv run pytest -q
```

The tests protect four decisions. `test_app.py` protects the queue-counting rule that an identified feed is not counted twice while a blank-GUID feed is retained. `test_mvp_validation.py` protects the screening definitions and user-facing controls: inclusive date and numeric boundaries, category-field matching, exact and all-variant language selection, explicit-content filtering, invalid typed thresholds, the separate episode/content funnel stages, and no-result explanations. The real-data Spanish test protects the decision not to omit Spanish regional tags. `tests/test_published_results.py` starts the Streamlit app and protects the exact scoped-source results a reader uses in the cases: True Crime at 30 days (2,256) and 90 days (2,679), children with Not explicit only (5,826), Spanish music across all variants (1,567), and Health/wellness (20,788). It checks both the displayed eligible-feed card and the displayed table length, so it catches an error in the page's call to the calculation as well as an error inside the calculation.

The published-result and language-variant tests read the same complete decision-scope SQLite data that the app reads; the small hand-worked tests cover boundaries that are hard to guarantee from a changing external source. `validate_current_mvp.py` is a separate CSV-and-standard-library recalculation of the legacy sample rules rather than an import of app logic. `check_standalone.py` checks that required bundled files exist and that Streamlit's health and root HTTP endpoints respond; it does **not** prove that every screen or calculation initialized successfully, which is why the Streamlit app tests are separate.

No MVP test was removed. The new description-column assertion protects R3, the language-family tests protect R4, and the typed-threshold, funnel-stage, and empty-result-message tests protect R5. Each of those changes has a regression test that would fail if its protected behavior disappeared.

### Evidence that the tests catch a wrong result

In a temporary copy of `app.py`, the two arguments for the default episode threshold and discovery-score threshold were swapped in the page's `screen_feeds` call. The default True Crime screen then displayed zero eligible feeds instead of four. The published-result assertion failed as intended:

```text
mutated default eligible feeds: 0
AssertionError: published true-crime result changed: expected 4, got 0
```

This mutation affects the True Crime 90-day main result; the same UI-result test pattern covers each other published case result above. The mutation was made only in a temporary copy and was not retained.

On December 1, 2026, the full suite reported:

```text
27 passed
```

Before final submission, rerun this suite after each change and record the new output. When the app changes from the course sample to the full original source, replace every sample-specific expected result and rerun the independent full-source check; do not carry forward these sample counts as final evidence.

### Hardening report — current decision-scope build

This report records repeatable checks of the current repository build, which reads the complete stated decision scope. The five checks must be rerun after final deployment, and the final screenshots, video, README, and validation numbers must then be compared again.

1. **Heavy everyday use.** `tests/test_hardening.py` changes category, language, and activity-window controls in four different sequences, including returning to the opening True Crime screen. After every change, the test checks that the app has no exception and that the displayed eligible-feed metric equals the number of displayed rows. It found no ignored control, stale table, or count/table mismatch in those sequences.

2. **Unusual selections.** The hardening test enters a discovery-score threshold of 100, which returns no sample feeds, and confirms that the app names the discovery-score filter in its plain no-result message. It also enters `1e2` as an episode threshold and confirms that the app states the value was not used and shows no stale results. The same input-validation code rejects negative or non-integer typed values; valid large whole-number thresholds are used as entered and receive a filter-specific no-result message when applicable.

3. **Tiny groups.** The test runs True Crime, Spanish variants, 30 days, and a minimum of 1,000 episodes. The screen has four eligible feeds, so the app now displays a small-result warning. It explains that a few records can change the list and labels the result as leads for review rather than a ranking. This warning is the response to the inherent instability of a tiny result; it does not make the feeds representative of the Spanish-language true-crime market.

4. **Data problems.** The duplicate-GUID test confirms that a repeated nonblank GUID is not counted twice while a blank GUID is retained. Loader tests cover zero/missing timestamps, blank episode counts, malformed discovery scores, and whitespace/case normalization. Language tests cover regional tags, including the boundary between `es` and an unrelated tag beginning with the same letters. These tests found the previously reported risk that regional Spanish tags could be omitted; the all-variants rule and its real-data test now protect that behavior. They do not prove that the publisher's source is error-free, so source-metadata limits remain stated beside the results.

5. **Consistency.** The published-result tests compare the displayed card and displayed table for the True Crime, children, Spanish-music, and wellness case selections. The mutation check in the preceding section showed that a wrong page-to-calculation call changes the displayed True Crime result and fails the test. The README now describes the complete decision scope, but final live-app screenshots, the final video, and every case narrative must still be refreshed to show the scoped-source results; that cross-artifact final-release check remains open.
