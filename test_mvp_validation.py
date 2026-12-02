"""Regression checks for the current app, using hand-worked records."""
import pandas as pd
import pytest
from validate_current_mvp import ROOT, current_functions


def fixture():
    return pd.DataFrame({
        "latest_episode": pd.to_datetime(["2026-01-31", "2026-01-01", "2025-12-31", None], utc=True),
        "language_normalized": ["es"] * 4,
        "guid_normalized": ["", "", "", ""],
        "episode_count": [20, 10, 5, 30],
        "discovery_score": [2, 1, 0, 9],
        "explicit": [0, 1, 0, 0],
        "title": ["Latest", "Boundary", "Old", "Missing date"],
        **{f"category{i}": ["music"] * 4 if i == 8 else [""] * 4 for i in range(1, 9)},
    })


def screen(rows, language="es", episodes=0, score=0, explicit="Any"):
    return current_functions()[1](rows, "music", language, 30, episodes, explicit, score)


def test_inclusive_boundary_category8_and_missing_date():
    result, counts, _ = screen(fixture())
    assert result.title.tolist() == ["Latest", "Boundary"]
    assert list(counts.values()) == [4, 2, 2, 2, 2, 2, 2]


@pytest.mark.parametrize("minimum,expected", [(10, ["Latest", "Boundary"]), (20, ["Latest"]), (21, [])])
def test_episode_boundary(minimum, expected):
    assert screen(fixture(), episodes=minimum)[0].title.tolist() == expected


@pytest.mark.parametrize("minimum,expected", [(1, ["Latest", "Boundary"]), (2, ["Latest"]), (3, [])])
def test_score_boundary(minimum, expected):
    assert screen(fixture(), score=minimum)[0].title.tolist() == expected


@pytest.mark.parametrize("preference,expected", [("Explicit only", ["Boundary"]), ("Not explicit only", ["Latest"])])
def test_explicit_filter(preference, expected):
    assert screen(fixture(), explicit=preference)[0].title.tolist() == expected


def test_language_selection():
    rows = fixture()
    rows["latest_episode"] = pd.to_datetime(["2026-01-31"] * 4, utc=True)
    rows["language_normalized"] = ["en", "en-us", "es", "es-mx"]
    assert set(screen(rows, language="English (all variants)")[0].title) == {"Latest", "Boundary"}
    assert set(screen(rows, language="Spanish (all variants)")[0].title) == {"Old", "Missing date"}
    assert screen(rows)[0].title.tolist() == ["Old"]


def test_spanish_all_variants_music_case_uses_the_real_app_data():
    load, screen_data = current_functions()
    feeds = load(str(ROOT / "data/podcasts_sample.csv"))

    eligible, counts, _ = screen_data(
        feeds, "music", "Spanish (all variants)", 90, 20, "Any", 0
    )

    assert counts["Eligible feeds"] == 3
    assert set(eligible["language_normalized"]) == {"es", "es-es", "es-mx"}
    assert set(eligible["id"]) == {162399, 7968722, 7704755}


def test_loader_zero_and_missing_numeric_values(tmp_path):
    row = {"newestItemPubdate": 0, "language": " ES ", "podcastGuid": " ", "episodeCount": "", "popularityScore": "bad", **{f"category{i}": " Music " for i in range(1, 9)}}
    source = tmp_path / "tiny.csv"
    pd.DataFrame([row]).to_csv(source, index=False)
    result = current_functions()[0](str(source))
    assert pd.isna(result.latest_episode.iloc[0])
    assert result.episode_count.iloc[0] == 0
    assert result.discovery_score.iloc[0] == -1
    assert result.language_normalized.iloc[0] == "es"
    assert result.guid_normalized.iloc[0] == ""


def test_empty_result_ui():
    # The legacy test imports the UI during collection. Isolate its global state.
    import subprocess
    import sys
    code = '''from streamlit.testing.v1 import AppTest
app = AppTest.from_file("app.py", default_timeout=60).run()
assert not app.exception
next(w for w in app.text_input if w.label == "Minimum episodes").set_value("5000")
next(w for w in app.button if w.label == "Search feeds").click()
app.run()
assert not app.exception
assert any("at least 5,000 episodes" in item.value for item in app.info)
'''
    subprocess.run([sys.executable, "-c", code], check=True, cwd=ROOT, capture_output=True, text=True)


@pytest.mark.parametrize("preference,expected_ids", [
    ("Not explicit only", [7501743, 5896050, 1317683, 7834294, 7776636, 7752729]),
    ("Explicit only", [7327829]),
    ("Any", [7501743, 5896050, 7327829, 1317683, 7834294, 7776636, 7752729]),
])
def test_kids_episode_and_content_tiles(preference, expected_ids):
    # Ordered IDs from Kellen's audited Kids case on the committed CSV.
    load, screen_data = current_functions()
    feeds = load(str(ROOT / "data/podcasts_sample.csv"))
    eligible, counts, _ = screen_data(feeds, "kids", "English (all variants)", 90, 20, preference, 0)
    assert counts["Meeting episode minimum"] == 7
    assert counts["After content filter"] == len(expected_ids)
    assert counts["Eligible feeds"] == len(expected_ids)
    assert eligible["id"].tolist() == expected_ids


def test_noninteger_or_negative_control_is_not_used():
    _, _, _, parse, _, _ = current_functions(include_display=True)
    assert parse("1e2", "Minimum episodes") == (
        None,
        "Minimum episodes was not used. Enter a whole number that is zero or greater.",
    )
    assert parse("-5", "Minimum episodes") == (
        None,
        "Minimum episodes was not used. Enter a whole number that is zero or greater.",
    )
    assert parse("500", "Minimum discovery score") == (500, None)


def test_empty_result_message_names_explicit_preference():
    _, screen_data, _, _, message, _ = current_functions(include_display=True)
    feeds = fixture()
    feeds["language_normalized"] = ["en"] * len(feeds)
    feeds["latest_episode"] = pd.to_datetime(["2026-01-31"] * len(feeds), utc=True)
    feeds["explicit"] = [0] * len(feeds)
    _, counts, _ = screen_data(feeds, "music", "English (all variants)", 30, 0, "Explicit only", 0)
    assert "Explicit only" in message(
        counts, "music", "English (all variants)", "Explicit only", 0, 0
    )
