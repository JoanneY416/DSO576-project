"""O5: a UUID generated from an empty feed address is not a feed identifier."""
import sqlite3

import pandas as pd
import pytest

from check_full_source import screen_case
from validate_current_mvp import current_functions


@pytest.mark.parametrize("executor", ["pandas", "sql"])
def test_placeholder_and_blank_guids_survive_while_real_duplicates_are_removed(executor):
    placeholder = "c9c7bad3-4712-514e-9ebd-d1e208fa1b76"
    guids = [placeholder, placeholder, placeholder.upper(), "", "real-guid", "real-guid", placeholder.upper()]
    ids = list(range(101, 108))
    if executor == "pandas":
        feeds = pd.DataFrame({
            "id": ids, "title": [str(i) for i in ids],
            "latest_episode": pd.to_datetime([100000] * 7, unit="s", utc=True),
            "language_normalized": ["en"] * 7,
            "guid_normalized": guids,
            "episode_count": [20] * 7, "discovery_score": [1] * 7,
            "explicit": [0] * 7,
            **{f"category{i}": ["music" if i == 1 else ""] * 7 for i in range(1, 9)},
        })
        result, _, _ = current_functions()[1](feeds, "music", "English (all variants)", 30, 20, "Any", 0)
        actual = result["id"].tolist()
    else:
        with sqlite3.connect(":memory:") as connection:
            connection.execute("CREATE TABLE podcasts (id INTEGER, title TEXT, episodeCount INTEGER, popularityScore INTEGER, podcastGuid TEXT, newestItemPubdate INTEGER, language TEXT, explicit INTEGER, " + ", ".join(f"category{i} TEXT" for i in range(1, 9)) + ")")
            connection.executemany("INSERT INTO podcasts VALUES (" + ",".join(["?"] * 16) + ")", [
                (i, str(i), 20, 1, f"  {guid}  ", 100000, "en", 0, "music", *([""] * 7))
                for i, guid in zip(ids, guids)
            ])
            actual = screen_case(connection, 7, 100000, "music", "en", 30, 20, "Any", 0)[1]
    # Four placeholder rows and a blank all survive; only the repeated real GUID loses a row.
    assert actual == [101, 102, 103, 104, 105, 107]
