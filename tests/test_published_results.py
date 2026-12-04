"""Protect the numbers a reader sees in the app for the documented cases."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


# Expected totals changed only after the independent SQL scope check and
# check_guid_fix.py verified the restored known-placeholder rows.
CASES = [
    (
        "true-crime-30-days",
        {"category": "true crime", "language": "English (all variants)", "days": 30},
        2257,
    ),
    (
        "true-crime-90-days",
        {"category": "true crime", "language": "English (all variants)", "days": 90},
        2680,
    ),
    (
        "children-any",
        {"category": "kids", "language": "English (all variants)", "days": 90},
        6318,
    ),
    (
        "children-not-explicit",
        {
            "category": "kids",
            "language": "English (all variants)",
            "days": 90,
            "explicit": "Not explicit only",
        },
        5858,
    ),
    (
        "spanish-music-all-variants",
        {"category": "music", "language": "Spanish (all variants)", "days": 90},
        1567,
    ),
    (
        "wellness-health",
        {"category": "health", "language": "English (all variants)", "days": 90},
        20821,
    ),
]


def _selectbox(app: AppTest, label: str):
    return next(widget for widget in app.selectbox if widget.label == label)


def _metric_value(app: AppTest, label: str) -> int:
    value = next(widget.value for widget in app.metric if widget.label == label)
    return int(value.replace(",", ""))


@pytest.mark.parametrize("_name, settings, expected_eligible", CASES)
def test_published_case_result_is_shown_by_the_app(_name, settings, expected_eligible):
    """Catch a bad UI call or calculation before it changes a documented decision."""
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception

    _selectbox(app, "Category").set_value(settings["category"])
    _selectbox(app, "Language").set_value(settings["language"])
    _selectbox(app, "Active within").set_value(settings["days"])
    if "explicit" in settings:
        _selectbox(app, "Explicit-content preference").set_value(settings["explicit"])
    app.button[0].click().run(timeout=30)

    assert not app.exception
    assert _metric_value(app, "Eligible feeds") == expected_eligible
    assert len(app.dataframe[0].value) == expected_eligible
