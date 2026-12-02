"""Repeatable checks for the app behaviors documented in the hardening report."""

from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


def _app() -> AppTest:
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception
    return app


def _selectbox(app: AppTest, label: str):
    return next(widget for widget in app.selectbox if widget.label == label)


def _metric_value(app: AppTest, label: str) -> int:
    value = next(widget.value for widget in app.metric if widget.label == label)
    return int(value.replace(",", ""))


def _search(
    app: AppTest, *, category: str, language: str, days: int, minimum_episodes: str = "20"
) -> AppTest:
    _selectbox(app, "Category").set_value(category)
    _selectbox(app, "Language").set_value(language)
    _selectbox(app, "Active within").set_value(days)
    next(widget for widget in app.text_input if widget.label == "Minimum episodes").set_value(
        minimum_episodes
    )
    return app.button[0].click().run(timeout=30)


def test_repeated_control_changes_keep_displayed_count_and_table_consistent():
    app = _app()
    for category, language, days in [
        ("true crime", "English (all variants)", 30),
        ("health", "English (all variants)", 90),
        ("music", "Spanish (all variants)", 90),
        ("true crime", "English (all variants)", 90),
    ]:
        _search(app, category=category, language=language, days=days)
        assert not app.exception
        assert _metric_value(app, "Eligible feeds") == len(app.dataframe[0].value)


def test_no_match_score_message_names_the_score_filter():
    app = _app()
    next(widget for widget in app.text_input if widget.label == "Minimum discovery score").set_value("100")
    app.button[0].click().run(timeout=30)

    assert not app.exception
    assert any("discovery score" in item.value for item in app.info)


def test_invalid_typed_value_stops_instead_of_showing_a_stale_result():
    app = _app()
    next(widget for widget in app.text_input if widget.label == "Minimum episodes").set_value("1e2")
    app.button[0].click().run(timeout=30)

    assert not app.exception
    assert any("was not used" in item.value for item in app.error)
    assert not app.dataframe


def test_tiny_result_set_has_a_plain_warning():
    app = _app()
    _search(
        app,
        category="true crime",
        language="Spanish (all variants)",
        days=30,
        minimum_episodes="1000",
    )

    assert not app.exception
    assert _metric_value(app, "Eligible feeds") == 4
    assert any("Small result set" in item.value for item in app.warning)
