"""Podcast Opportunity Explorer: a screening tool, not a deal recommendation."""

import json
from pathlib import Path
import sqlite3

import pandas as pd
import streamlit as st
from babel import Locale
from babel.core import UnknownLocaleError


DATA_PATH = Path(__file__).parent / "data" / "podcastindex_decision_scope.db"
SCOPE_METADATA_PATH = DATA_PATH.with_suffix(".json")
CATEGORY_COLUMNS = [f"category{i}" for i in range(1, 9)]
SUPPORTED_CATEGORIES = ("health", "kids", "music", "true crime")


@st.cache_data
def load_feeds(path: str) -> pd.DataFrame:
    """Load the complete, stated decision scope and make screening fields explicit."""
    source = Path(path)
    if source.suffix == ".db":
        with sqlite3.connect(f"file:{source.resolve()}?mode=ro", uri=True) as connection:
            feeds = pd.read_sql_query("SELECT * FROM podcasts", connection)
    else:
        feeds = pd.read_csv(source, low_memory=False)
    feeds["latest_episode"] = pd.to_datetime(
        feeds["newestItemPubdate"].replace(0, pd.NA), unit="s", utc=True
    )
    feeds["language_normalized"] = feeds["language"].fillna("").str.strip().str.lower()
    feeds["guid_normalized"] = feeds["podcastGuid"].fillna("").str.strip()
    feeds["episode_count"] = pd.to_numeric(feeds["episodeCount"], errors="coerce").fillna(0)
    feeds["discovery_score"] = pd.to_numeric(
        feeds["popularityScore"], errors="coerce"
    ).fillna(-1)
    for column in CATEGORY_COLUMNS:
        feeds[column] = feeds[column].fillna("").str.strip().str.lower()
    return feeds


def source_snapshot(feeds: pd.DataFrame, metadata_path: Path = SCOPE_METADATA_PATH) -> pd.Timestamp:
    """Use the original-source reference saved when the complete scope was built.

    A filtered scope need not itself contain an episode at the source's final
    minute. Its activity windows must nevertheless use the unchanged source
    snapshot, or boundary results would silently differ from the original DB.
    Fixtures without scope metadata fall back to their latest valid episode.
    """
    if metadata_path.is_file():
        details = json.loads(metadata_path.read_text())
        return pd.Timestamp(details["source_snapshot_utc"])
    return feeds["latest_episode"].max()


def category_options(feeds: pd.DataFrame) -> list[str]:
    # The source rows can have secondary categories outside the stated scope.
    # Do not offer a control that the scoped source was not built to answer.
    return [category for category in SUPPORTED_CATEGORIES if category in set(
        pd.concat([feeds[column] for column in CATEGORY_COLUMNS]).unique()
    )]


def language_label(code: str) -> str:
    """Turn a source language tag such as en-us into a readable English label."""
    try:
        return Locale.parse(code, sep="-").get_display_name("en").title()
    except (UnknownLocaleError, ValueError):
        return code


def eligible_display_table(eligible: pd.DataFrame) -> pd.DataFrame:
    """Show source ownership metadata and categories without changing the queue."""
    display = eligible.copy()
    for field in ("itunesAuthor", "itunesOwnerName"):
        values = display.get(field, pd.Series("", index=display.index, dtype="object"))
        display[field] = (
            values.fillna("").astype(str).str.strip().replace("", "Not provided by source")
        )
    category_labels = {
        "category1": "Primary category",
        **{
            f"category{i}": f"Secondary category {i - 1}"
            for i in range(2, 9)
        },
    }
    return display[
        [
            "title",
            "itunesAuthor",
            "itunesOwnerName",
            *CATEGORY_COLUMNS,
            "latest_episode",
            "episode_count",
            "host",
            "discovery_score",
            "explicit",
        ]
    ].rename(
        columns={
            "title": "Title",
            "itunesAuthor": "Author / publisher (source)",
            "itunesOwnerName": "Owner (source)",
            **category_labels,
            "latest_episode": "Latest episode (UTC)",
            "episode_count": "Episodes",
            "host": "Host domain",
            "discovery_score": "Discovery score",
            "explicit": "Explicit flag",
        }
    )


def parse_nonnegative_integer(value: str, label: str) -> tuple[int | None, str | None]:
    """Accept only a whole, nonnegative value that the app can use exactly."""
    cleaned = value.strip()
    if not cleaned or not cleaned.isdecimal():
        return None, f"{label} was not used. Enter a whole number that is zero or greater."
    return int(cleaned), None


def empty_result_message(
    counts: dict[str, int],
    category: str,
    language_choice: str,
    explicit_preference: str,
    min_episodes: int,
    min_discovery_score: int,
) -> str:
    """Name the first screening rule that leaves no feeds for the user to change."""
    if counts["Active selected-language feeds"] == 0:
        return f"No active {language_choice} feeds match the selected activity window."
    if counts["Matching category"] == 0:
        return f"No active {language_choice} feeds match the {category!r} category."
    if counts["Meeting episode minimum"] == 0:
        return (
            f"No matching feeds have at least {min_episodes:,} episodes. "
            "Lower the episode minimum to broaden the result."
        )
    if counts["After content filter"] == 0:
        return (
            f"No matching feeds meet the {explicit_preference!r} explicit-content preference. "
            "Change that preference to broaden the result."
        )
    if counts["Meeting score minimum"] == 0:
        return (
            f"No matching feeds have a discovery score of at least {min_discovery_score:,}. "
            "Lower the score minimum to broaden the result."
        )
    return "No feeds remain after duplicate-feed handling. Change a screening control to broaden the result."


def feed_description(feed: pd.Series) -> str:
    """Return the selected feed's complete description for the research review."""
    description = feed.get("description", "")
    if pd.isna(description) or not str(description).strip():
        return "No description is available for this feed."
    return str(description).strip()


def screen_feeds(
    feeds: pd.DataFrame,
    category: str,
    language: str,
    days_active: int,
    min_episodes: int,
    explicit_preference: str,
    min_discovery_score: int,
    snapshot: pd.Timestamp | None = None,
) -> tuple[pd.DataFrame, dict[str, int], pd.Timestamp]:
    """Apply the project's stated screening rules and retain audit counts."""
    if snapshot is None:
        snapshot = feeds["latest_episode"].max()
    active_start = snapshot - pd.Timedelta(int(days_active), unit="D")
    valid_date = feeds["latest_episode"].notna()
    if language.endswith(" (all variants)"):
        base_tags = feeds["language_normalized"].str.replace("_", "-", regex=False).str.split("-").str[0]
        family_codes = {
            code for code in base_tags.unique()
            if code and f"{language_label(code)} (all variants)" == language
        }
        language_match = base_tags.isin(family_codes)
    else:
        language_match = feeds["language_normalized"].eq(language)
    active_language = feeds.loc[
        valid_date
        & (feeds["latest_episode"] >= active_start)
        & (feeds["latest_episode"] <= snapshot)
        & language_match
    ].copy()
    category_match = active_language[CATEGORY_COLUMNS].eq(category).any(axis=1)
    matching_category = active_language.loc[category_match].copy()
    enough_episodes = matching_category.loc[
        matching_category["episode_count"] >= min_episodes
    ].copy()
    after_content = enough_episodes
    if explicit_preference == "Explicit only":
        after_content = enough_episodes.loc[enough_episodes["explicit"].eq(1)].copy()
    elif explicit_preference == "Not explicit only":
        after_content = enough_episodes.loc[enough_episodes["explicit"].eq(0)].copy()
    score_qualified = after_content.loc[
        after_content["discovery_score"] >= min_discovery_score
    ].copy()

    # The UUID derived from an empty feed address is shared by unrelated feeds.
    # Like a blank GUID, it cannot identify duplicate feeds. Match that sentinel
    # case-insensitively; retain the existing case-sensitive rule for other GUIDs.
    empty_address_guid = "c9c7bad3-4712-514e-9ebd-d1e208fa1b76"
    guid = score_qualified["guid_normalized"]
    usable_guid = guid.ne("") & guid.str.lower().ne(empty_address_guid)
    duplicate_guid = usable_guid & guid.duplicated(keep="first")
    eligible = score_qualified.loc[~duplicate_guid].copy()
    eligible = eligible.sort_values(
        ["discovery_score", "episode_count", "title"],
        ascending=[False, False, True],
        kind="stable",
    )
    counts = {
        "Loaded scope feeds": len(feeds),
        "Active selected-language feeds": len(active_language),
        "Matching category": len(matching_category),
        "Meeting episode minimum": len(enough_episodes),
        "After content filter": len(after_content),
        "Meeting score minimum": len(score_qualified),
        "Eligible feeds": len(eligible),
    }
    return eligible, counts, snapshot


st.set_page_config(page_title="Podcast Opportunity Explorer", layout="wide")
st.markdown(
    """
    <style>
      .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"],
      [data-testid="stSidebar"] {
        background-color: #ffffff;
        color: #151515;
      }
      p, h1, h2, h3, label, [data-testid="stMarkdownContainer"] {
        color: #151515 !important;
      }
      [data-testid="stSidebar"] { background-color: #f7f7f7; }
    </style>
    """,
    unsafe_allow_html=True,
)
st.title("Podcast Opportunity Explorer")
st.caption("A transparent research-screening tool for iHeartMedia acquisition managers.")

feeds = load_feeds(str(DATA_PATH))
snapshot = source_snapshot(feeds)
categories = category_options(feeds)
default_index = categories.index("true crime") if "true crime" in categories else 0
language_codes = sorted(language for language in feeds["language_normalized"].unique() if language)
language_options = {"English (all variants)": "English (all variants)"}
for base in sorted({code.replace("_", "-").split("-")[0] for code in language_codes}):
    label = f"{language_label(base)} (all variants)"
    language_options[label] = label
for code in language_codes:
    label = f"{language_label(code)} ({code})"
    language_options[label] = code
default_language = 0

with st.sidebar:
    st.header("Screening controls")
    with st.form("screening_form"):
        category = st.selectbox("Category", categories, index=default_index)
        language_choice = st.selectbox(
            "Language", list(language_options), index=default_language
        )
        language = language_options[language_choice]
        days_active = st.selectbox("Active within", (30, 60, 90, 180), index=2, format_func=lambda n: f"{n} days")
        min_episodes_text = st.text_input("Minimum episodes", value="20")
        explicit_preference = st.selectbox("Explicit-content preference", ("Any", "Explicit only", "Not explicit only"))
        min_discovery_score_text = st.text_input("Minimum discovery score", value="0")
        st.form_submit_button("Search feeds", type="primary", use_container_width=True)

min_episodes, episode_error = parse_nonnegative_integer(min_episodes_text, "Minimum episodes")
min_discovery_score, score_error = parse_nonnegative_integer(
    min_discovery_score_text, "Minimum discovery score"
)
if episode_error or score_error:
    st.error(" ".join(error for error in (episode_error, score_error) if error))
    st.stop()

eligible, counts, snapshot = screen_feeds(
    feeds,
    category,
    language,
    days_active,
    min_episodes,
    explicit_preference,
    min_discovery_score,
    snapshot,
)
st.caption(
    f"Source snapshot: reference timestamp recorded from the original source, "
    f"{snapshot.date():%B %-d, %Y}."
)
st.caption(
    f"Applied controls: at least {min_episodes:,} episodes; discovery score at least "
    f"{min_discovery_score:,}; explicit-content preference: {explicit_preference}."
)

stages = list(counts.items())
for row in (stages[:3], stages[3:]):
    for column, (label, value) in zip(st.columns(len(row)), row):
        column.metric(label, f"{value:,}")

st.subheader("Feeds to research next")
st.write(
    f"{len(eligible):,} **{language_choice}** **{category}** feed(s) meet the selected screening rules. "
    "This is a research queue, not a recommendation to acquire or partner."
)

if eligible.empty:
    st.info(
        empty_result_message(
            counts,
            category,
            language_choice,
            explicit_preference,
            min_episodes,
            min_discovery_score,
        )
    )
else:
    if len(eligible) < 5:
        st.warning(
            f"Small result set: only {len(eligible)} feed(s) meet these settings. "
            "A few records can change this list, so use it as leads for review rather than a ranking."
        )
    table = eligible_display_table(eligible)
    st.dataframe(table, use_container_width=True, hide_index=True)
    st.caption(
        "Author / publisher and owner are source-reported Podcast Index metadata "
        "(itunesAuthor and itunesOwnerName), not verified legal ownership or rights. "
        "Not provided by source means the field is missing. "
        "Ownership metadata does not exclude feeds from this queue."
    )
    selected_feed_index = st.selectbox(
        "Read a feed description",
        options=eligible.index.tolist(),
        format_func=lambda index: str(eligible.at[index, "title"]),
    )
    selected_feed = eligible.loc[selected_feed_index]
    st.subheader(f"About {selected_feed['title']}")
    st.write(feed_description(selected_feed))

with st.expander("Definitions and limits", expanded=True):
    st.markdown(
        f"""
        - **One row** is one crawled podcast feed, not necessarily one unique show.
        - **Scope:** this app searches every eligible feed in the downloaded Podcast Index source for its stated scope only: English or Spanish language variants and the True Crime, Kids, Health, and Music categories. It does not claim to search other languages or categories.
        - **Active** means its latest nonzero episode timestamp is within the selected window before the original source snapshot ({snapshot.date():%Y-%m-%d}), not necessarily active today.
        - **Language** and **category** are self-declared feed metadata; category is a match in category fields 1–8.
        - **Language choices:** “all variants” includes the base language and its regional/script tags (for example, Spanish includes es, es-mx and es-es). A choice with a specific tag matches only that tag. Language tags do not establish audience location.
        - Repeated usable Podcast GUIDs are deduplicated by retaining the first feed. Missing GUIDs and the known placeholder made from an empty feed address remain as separate feeds; that placeholder is shared by unrelated shows. Other GUID collisions may still occur, so this is not a count of verified unique shows.
        - The discovery score is a Podcast Index discovery signal. It is **not** audience size, downloads, revenue, ownership, rights, brand safety, or acquisition value.
        - Shortlisted feeds still require audience, rights, ownership, editorial, commercial, and brand-safety review before any partnership decision.
        - The scope contains rows extracted from the original Podcast Index database, not a random sample. It includes every row that the app's supported settings can return; a promising feed outside this language/category scope cannot appear.
        """
    )
