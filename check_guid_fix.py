"""Explain the change in shipped case results without claiming a new source run.

The historical-rule emulation treats the known placeholder as a normal, opaque
GUID again. The independent SQL calculation is checked by check_scope_results.py.
No publisher-original data or existing screenshot is overwritten by this script.
"""
import json
from pathlib import Path

import pandas as pd

from check_full_source import CASES
from validate_current_mvp import current_functions

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = "c9c7bad3-4712-514e-9ebd-d1e208fa1b76"
HISTORICAL_COUNTS = [2256, 2679, 6283, 5826, 1567, 20788]


def main():
    load, screen = current_functions()
    feeds = load(str(ROOT / "data/podcastindex_decision_scope.db"))
    metadata = json.loads((ROOT / "data/podcastindex_decision_scope.json").read_text())
    snapshot = pd.Timestamp(metadata["source_snapshot_utc"])
    old_rule_feeds = feeds.copy()
    mask = feeds["guid_normalized"].str.lower().eq(PLACEHOLDER)
    # Prefix only the sentinel, preserving its case and its former grouping.
    assert not feeds["guid_normalized"].str.startswith("historical-rule:").any()
    old_rule_feeds.loc[mask, "guid_normalized"] = "historical-rule:" + feeds.loc[mask, "guid_normalized"]
    report = {"scope": "Bundled data only; old-rule emulation, not a fresh publisher-original execution", "historical_base": "5ac3e0721febddbfaa650cd861c4db67c632c70f", "placeholder": PLACEHOLDER, "cases": []}
    for case, historical_count in zip(CASES, HISTORICAL_COUNTS):
        name, category, code, days, episodes, explicit, score = case
        language = {"en": "English (all variants)", "es": "Spanish (all variants)"}[code]
        settings = (category, language, days, episodes, explicit, score, snapshot)
        before, old_counts, _ = screen(old_rule_feeds, *settings)
        after, new_counts, _ = screen(feeds, *settings)
        assert len(before) == historical_count, name
        assert list(old_counts.values())[:-1] == list(new_counts.values())[:-1], name
        old_ids, new_ids = set(before["id"]), set(after["id"])
        assert old_ids <= new_ids, name
        restored = after.loc[after["id"].isin(new_ids - old_ids)]
        assert restored["guid_normalized"].str.lower().eq(PLACEHOLDER).all(), name
        item = {"case": name, "before": len(before), "after": len(after), "restored": len(restored), "restored_feeds": [{"id": int(row.id), "title": row.title} for row in restored.itertuples()]}
        report["cases"].append(item)
        print(f"{name}: {len(before)} -> {len(after)}; restored {len(restored)} placeholder feeds; earlier stages unchanged")
    output = ROOT / "verification-evidence/guid-fix-results.json"
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print("PASS: no previously retained row lost; all restored rows have the known placeholder.")


if __name__ == "__main__":
    main()
