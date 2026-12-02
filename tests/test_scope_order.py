"""Protect full shipped result membership/order, not just the displayed count."""
from check_scope_results import audit_scope
from check_full_source import screen_case
import sqlite3


def _sql_ids(rows):
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE podcasts (id INTEGER, title TEXT, episodeCount INTEGER, popularityScore INTEGER, podcastGuid TEXT, newestItemPubdate INTEGER, language TEXT, explicit INTEGER, " + ", ".join(f"category{i} TEXT" for i in range(1, 9)) + ")")
        connection.executemany(
            "INSERT INTO podcasts VALUES (" + ",".join(["?"] * 16) + ")",
            [(identifier, title, 20, 1, guid, 100000, "en", 0, "music", *([""] * 7)) for identifier, title, guid in rows],
        )
        return screen_case(connection, len(rows), 100000, "music", "en", 30, 20, "Any", 0)[1]


def test_sql_keeps_first_source_row_not_lowest_id_for_shared_guid():
    assert _sql_ids([(9, "First", "shared"), (1, "Second", "shared")]) == [9]


def test_sql_preserves_source_order_for_exact_sort_ties():
    assert _sql_ids([(9, "Same", "z-guid"), (3, "Same", "a-guid")]) == [9, 3]


def test_sql_blank_guid_cannot_collide_with_numeric_nonblank_guid():
    assert _sql_ids([(1, "Blank", ""), (2, "Named", "1")]) == [1, 2]


def test_six_shipped_results_match_independent_sql_including_order():
    report = audit_scope()
    assert len(report["cases"]) == 6
    assert all(case["status"].startswith("PASS:") for case in report["cases"])
