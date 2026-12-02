"""Build the complete source slice supported by Podcast Opportunity Explorer.

The app's supported decisions are limited to English or Spanish feeds in True
Crime, Kids, Health, or Music. This builder starts from the unchanged Podcast
Index SQLite source and retains every row that any supported app setting can
return: a selected language variant, a selected category in any category field,
activity within the broadest (180-day) window, any explicit flag, zero or more
episodes, and discovery score zero or higher.
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime, timedelta
import json
from pathlib import Path
import sqlite3


ROOT = Path(__file__).resolve().parent
DEFAULT_SOURCE = ROOT.parent / "dataset_podcast-index" / "data" / "podcastindex_feeds.db"
DEFAULT_OUTPUT = ROOT / "data" / "podcastindex_decision_scope.db"
SUPPORTED_LANGUAGES = ("en", "es")
SUPPORTED_CATEGORIES = ("true crime", "kids", "health", "music")
MAXIMUM_ACTIVITY_DAYS = 180


def category_condition() -> str:
    return " OR ".join(
        f"lower(trim(category{index})) IN ({','.join('?' for _ in SUPPORTED_CATEGORIES)})"
        for index in range(1, 9)
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()
    source = arguments.source.expanduser().resolve()
    output = arguments.output.expanduser().resolve()
    metadata = output.with_suffix(".json")
    if not source.is_file():
        raise SystemExit(f"Original source database not found: {source}")
    if output.exists() or metadata.exists():
        raise SystemExit(f"Refusing to overwrite existing output: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(f"file:{source}?mode=ro", uri=True) as original:
        original_count, snapshot = original.execute(
            "SELECT COUNT(*), MAX(CASE WHEN newestItemPubdate > 0 THEN newestItemPubdate END) FROM podcasts"
        ).fetchone()
        active_start = snapshot - int(timedelta(days=MAXIMUM_ACTIVITY_DAYS).total_seconds())
        # The category parameters occur once for each of eight category columns.
        parameters = [
            active_start,
            snapshot,
            *SUPPORTED_LANGUAGES,
            *[f"{language}-%" for language in SUPPORTED_LANGUAGES],
            *(SUPPORTED_CATEGORIES * 8),
        ]
        language_condition = "(" + " OR ".join(
            ["lower(trim(replace(language, '_', '-'))) = ?" for _ in SUPPORTED_LANGUAGES]
            + ["lower(trim(replace(language, '_', '-'))) LIKE ?" for _ in SUPPORTED_LANGUAGES]
        ) + ")"
        query = f"""
            CREATE TABLE podcasts AS
            SELECT *
            FROM original.podcasts
            WHERE newestItemPubdate > 0
              AND newestItemPubdate >= ?
              AND newestItemPubdate <= ?
              AND {language_condition}
              AND popularityScore >= 0
              AND ({category_condition()})
        """
        with sqlite3.connect(output) as scoped:
            scoped.execute("ATTACH DATABASE ? AS original", (str(source),))
            scoped.execute(query, parameters)
            scoped.execute("CREATE INDEX podcasts_id ON podcasts(id)")
            scoped.execute("CREATE INDEX podcasts_language ON podcasts(language)")
            scoped.commit()
            scoped_count = scoped.execute("SELECT COUNT(*) FROM podcasts").fetchone()[0]

    details = {
        "source": str(source),
        "source_rows": original_count,
        "source_snapshot_utc": datetime.fromtimestamp(snapshot, UTC).isoformat(),
        "source_bytes": source.stat().st_size,
        "maximum_activity_days": MAXIMUM_ACTIVITY_DAYS,
        "supported_language_bases": list(SUPPORTED_LANGUAGES),
        "supported_categories": list(SUPPORTED_CATEGORIES),
        "minimum_discovery_score": 0,
        "minimum_episodes": 0,
        "scope_rows": scoped_count,
        "scope_bytes": output.stat().st_size,
    }
    metadata.write_text(json.dumps(details, indent=2) + "\n")
    print(f"Original rows: {original_count}")
    print(f"Source snapshot: {details['source_snapshot_utc']}")
    print(f"Scoped rows: {scoped_count}")
    print(f"Scoped database: {output}")
    print(f"Scoped bytes: {output.stat().st_size}")
    print(f"Scope metadata: {metadata}")


if __name__ == "__main__":
    main()
