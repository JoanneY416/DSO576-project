"""Independently calculate published screening results from Podcast Index's SQLite file.

This script intentionally does not import ``app.py`` or reuse its pandas code. It
opens the publisher's original SQLite database and applies the documented rules
in SQL, so its output can be compared with the live app after full-data deployment.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import UTC, datetime, timedelta
from pathlib import Path
import sqlite3


ROOT = Path(__file__).resolve().parent
DEFAULT_DATABASE = ROOT.parent / "dataset_podcast-index" / "data" / "podcastindex_feeds.db"
DEFAULT_SCOPE = ROOT / "data" / "podcastindex_decision_scope.db"
CATEGORY_COLUMNS = [f"category{i}" for i in range(1, 9)]


CASES = (
    ("true-crime-30-days", "true crime", "en", 30, 20, "Any", 0),
    ("true-crime-90-days", "true crime", "en", 90, 20, "Any", 0),
    ("children-any", "kids", "en", 90, 20, "Any", 0),
    ("children-not-explicit", "kids", "en", 90, 20, "Not explicit only", 0),
    ("spanish-music-all-variants", "music", "es", 90, 20, "Any", 0),
    ("wellness-health", "health", "en", 90, 20, "Any", 0),
)


def _category_condition() -> str:
    return " OR ".join(f"lower(trim({column})) = :category" for column in CATEGORY_COLUMNS)


def _content_condition(preference: str) -> tuple[str, dict[str, int]]:
    if preference == "Explicit only":
        return " AND explicit = 1", {}
    if preference == "Not explicit only":
        return " AND explicit = 0", {}
    return "", {}


def _base_condition() -> str:
    return """
        newestItemPubdate > 0
        AND newestItemPubdate >= :active_start
        AND newestItemPubdate <= :snapshot
        AND (
            lower(trim(replace(language, '_', '-'))) = :language
            OR lower(trim(replace(language, '_', '-'))) LIKE :language_variant
        )
    """


def screen_case(
    connection: sqlite3.Connection,
    loaded_count: int,
    snapshot: int,
    category: str,
    language: str,
    days_active: int,
    min_episodes: int,
    explicit_preference: str,
    min_discovery_score: int,
) -> tuple[dict[str, int], list[int]]:
    """Calculate funnel counts and ordered eligible ids using only SQLite SQL."""
    parameters: dict[str, object] = {
        "snapshot": snapshot,
        "active_start": snapshot - int(timedelta(days=days_active).total_seconds()),
        "language": language,
        "language_variant": f"{language}-%",
        "category": category,
        "min_episodes": min_episodes,
        "min_discovery_score": min_discovery_score,
    }
    base = _base_condition()
    category_condition = f"({ _category_condition() })"
    episode_condition = f"episodeCount >= :min_episodes"
    content_condition, content_parameters = _content_condition(explicit_preference)
    parameters.update(content_parameters)
    score_condition = "popularityScore >= :min_discovery_score"

    # Calculate every funnel stage in one scan of the source table. Separate
    # stage queries would repeatedly scan a 4.8 GB original database.
    active, matching_category, enough_episodes, after_content, score_qualified = connection.execute(
        f"""
        SELECT
            SUM(CASE WHEN {base} THEN 1 ELSE 0 END),
            SUM(CASE WHEN {base} AND {category_condition} THEN 1 ELSE 0 END),
            SUM(CASE WHEN {base} AND {category_condition} AND {episode_condition} THEN 1 ELSE 0 END),
            SUM(CASE WHEN {base} AND {category_condition} AND {episode_condition}{content_condition} THEN 1 ELSE 0 END),
            SUM(CASE WHEN {base} AND {category_condition} AND {episode_condition}{content_condition} AND {score_condition} THEN 1 ELSE 0 END)
        FROM podcasts
        """,
        parameters,
    ).fetchone()

    rows = connection.execute(
        f"""
        WITH candidates AS (
            SELECT rowid AS source_position, id, title, episodeCount, popularityScore,
                   coalesce(trim(podcastGuid), '') AS guid
            FROM podcasts
            WHERE {base}
              AND {category_condition}
              AND {episode_condition}
              {content_condition}
              AND {score_condition}
        ), ranked AS (
            SELECT source_position, id, title, episodeCount, popularityScore,
                   ROW_NUMBER() OVER (
                       PARTITION BY (lower(guid) IN ('', 'c9c7bad3-4712-514e-9ebd-d1e208fa1b76')),
                           CASE WHEN lower(guid) IN ('', 'c9c7bad3-4712-514e-9ebd-d1e208fa1b76')
                                THEN CAST(source_position AS TEXT) ELSE guid END
                       ORDER BY source_position
                   ) AS guid_position
            FROM candidates
        )
        SELECT id
        FROM ranked
        WHERE guid_position = 1
        ORDER BY popularityScore DESC, episodeCount DESC, title ASC, source_position ASC
        """,
        parameters,
    ).fetchall()
    eligible_ids = [row[0] for row in rows]
    counts = {
        "Loaded original feeds": loaded_count,
        "Active selected-language feeds": active,
        "Matching category": matching_category,
        "Meeting episode minimum": enough_episodes,
        "After content filter": after_content,
        "Meeting score minimum": score_qualified,
        "Eligible feeds": len(eligible_ids),
    }
    return counts, eligible_ids


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--database",
        type=Path,
        default=Path(os.environ.get("PODCAST_DB_PATH", DEFAULT_DATABASE)),
        help="Path to the unchanged publisher SQLite file.",
    )
    parser.add_argument(
        "--scope",
        type=Path,
        default=DEFAULT_SCOPE,
        help="Complete decision-scope SQLite database to compare with the original source.",
    )
    arguments = parser.parse_args()
    database = arguments.database.expanduser().resolve()
    scope_database = arguments.scope.expanduser().resolve()
    if not database.is_file():
        raise SystemExit(f"Original database not found: {database}")
    if not scope_database.is_file():
        raise SystemExit(f"Decision-scope database not found: {scope_database}")

    connection = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
    scope_connection = sqlite3.connect(f"file:{scope_database}?mode=ro", uri=True)
    try:
        loaded_count, snapshot = connection.execute(
            "SELECT COUNT(*), MAX(CASE WHEN newestItemPubdate > 0 THEN newestItemPubdate END) FROM podcasts"
        ).fetchone()
        snapshot_time = datetime.fromtimestamp(snapshot, UTC)
        downloaded_time = datetime.fromtimestamp(database.stat().st_mtime, UTC)
        print(f"Original database: {database.name}")
        print(f"Database bytes: {database.stat().st_size}")
        print(f"Database modified UTC: {downloaded_time.isoformat()}")
        print(f"Source snapshot: {snapshot_time.isoformat()}")
        scope_count = scope_connection.execute("SELECT COUNT(*) FROM podcasts").fetchone()[0]
        metadata_path = scope_database.with_suffix(".json")
        if not metadata_path.is_file():
            raise SystemExit(f"Decision-scope metadata not found: {metadata_path}")
        scope_snapshot = int(datetime.fromisoformat(
            json.loads(metadata_path.read_text())["source_snapshot_utc"]
        ).timestamp())
        if scope_snapshot != snapshot:
            raise SystemExit(
                "Decision scope has a different source snapshot: "
                f"{scope_snapshot} instead of {snapshot}"
            )
        print(f"Decision-scope rows: {scope_count}")
        print(f"Decision-scope reference snapshot: {datetime.fromtimestamp(scope_snapshot, UTC).isoformat()}")
        for name, category, language, days, episodes, explicit, score in CASES:
            counts, ids = screen_case(
                connection, loaded_count, snapshot, category, language, days, episodes, explicit, score
            )
            scope_counts, scope_ids = screen_case(
                scope_connection,
                scope_count,
                scope_snapshot,
                category,
                language,
                days,
                episodes,
                explicit,
                score,
            )
            # The scope intentionally does not retain active English/Spanish feeds
            # outside its four supported categories. Therefore the broad
            # active-language count differs by design. From category matching
            # onward, every possible app result must match exactly.
            original_decision_funnel = list(counts.values())[2:]
            scope_decision_funnel = list(scope_counts.values())[2:]
            if original_decision_funnel != scope_decision_funnel or ids != scope_ids:
                raise SystemExit(
                    f"Decision scope differs from original source for {name}: "
                    f"decision counts {scope_decision_funnel} versus {original_decision_funnel}"
                )
            print(f"\n{name}")
            for label, value in counts.items():
                print(f"  {label}: {value}")
            print(
                "  Scope active selected-language feeds (expected smaller because "
                f"out-of-scope categories are omitted): {scope_counts['Active selected-language feeds']}"
            )
            preview = ",".join(str(value) for value in ids[:10])
            print(f"  Eligible ids, first 10 in displayed order: {preview}")
            print("  Decision-scope comparison: PASS")
    finally:
        connection.close()
        scope_connection.close()


if __name__ == "__main__":
    main()
