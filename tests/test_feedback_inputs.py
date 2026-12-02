"""Exercise the exact typed values named in feedback R5.1 through the page."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("value", ["10", "100", "500"])
def test_score_value_is_used_and_empty_message_names_score(value):
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception
    next(w for w in app.text_input if w.label == "Minimum discovery score").set_value(value)
    app.button[0].click().run(timeout=30)
    assert not app.exception
    assert any(f"discovery score at least {value}" in w.value for w in app.caption)
    assert any(f"discovery score of at least {value}" in w.value for w in app.info)
    assert not app.dataframe


@pytest.mark.parametrize("value", ["99999", "-5", "1e2"])
def test_episode_value_is_used_exactly_or_explicitly_rejected(value):
    app = AppTest.from_file(str(ROOT / "app.py")).run(timeout=30)
    assert not app.exception
    next(w for w in app.text_input if w.label == "Minimum episodes").set_value(value)
    app.button[0].click().run(timeout=30)
    assert not app.exception
    assert not app.dataframe
    if value == "99999":
        assert any("at least 99,999 episodes" in w.value for w in app.caption)
        assert any("at least 99,999 episodes" in w.value for w in app.info)
    else:
        assert any("Minimum episodes was not used" in w.value for w in app.error)
