"""Cross-check the shipped scope in SQL, including full ordered result IDs.

This is additional verification of the bundled data, not a replacement for the
publisher-original check in check_full_source.py or proof of extraction coverage.
"""
import hashlib
import json
from pathlib import Path
import sqlite3

import pandas as pd

from check_full_source import CASES, screen_case
from validate_current_mvp import current_functions

ROOT = Path(__file__).resolve().parent


def audit_scope():
    path = ROOT / "data/podcastindex_decision_scope.db"
    metadata = json.loads(path.with_suffix(".json").read_text())
    snapshot = pd.Timestamp(metadata["source_snapshot_utc"])
    load, screen = current_functions()
    feeds = load(str(path))
    report = {
        "scope": "Bundled SQLite cross-check only; not publisher-original verification",
        "database_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "source_snapshot_utc": snapshot.isoformat(),
        "rows": len(feeds),
        "cases": [],
    }
    with sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True) as sql:
        low, high = sql.execute("SELECT MIN(popularityScore), MAX(popularityScore) FROM podcasts").fetchone()
        report["score_range"] = [low, high]
        for name, category, code, days, episodes, explicit, score in CASES:
            expected_counts, expected_ids = screen_case(
                sql, len(feeds), int(snapshot.timestamp()), category,
                code, days, episodes, explicit, score,
            )
            language = {"en": "English (all variants)", "es": "Spanish (all variants)"}[code]
            actual, counts, _ = screen(
                feeds, category, language, days, episodes, explicit, score, snapshot,
            )
            assert list(counts.values()) == list(expected_counts.values()), (name, counts, expected_counts)
            actual_ids = [int(value) for value in actual["id"]]
            assert actual_ids == expected_ids, f"{name}: members or order differ"
            report["cases"].append({
                "name": name, "eligible": len(actual_ids),
                "all_funnel_counts": list(counts.values()),
                "ordered_ids_sha256": hashlib.sha256(json.dumps(actual_ids).encode()).hexdigest(),
                "first_ten_ids": actual_ids[:10],
                "status": "PASS: all funnel counts and every ordered ID agree",
            })
        report["opening_feed_inspection"] = [
            {"id": int(row.id), "title": row.title,
             "categories": [row[f"category{i}"] for i in range(1, 9) if row[f"category{i}"]],
             "description": str(row.get("description", ""))}
            for _, row in screen(feeds, "true crime", "English (all variants)", 90, 20, "Any", 0, snapshot)[0].head(10).iterrows()
        ]
    return report


def main():
    report = audit_scope()
    output = ROOT / "verification-evidence/scope-results.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(report["scope"])
    print(f"Rows: {report['rows']}; score range: {report['score_range']}")
    for case in report["cases"]:
        print(f"{case['name']}: {case['eligible']} eligible; {case['status']}")
    print("Opening feeds inspected:")
    for row in report["opening_feed_inspection"]:
        print(f"  {row['id']}: {row['title']}")
    print(f"Saved {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
