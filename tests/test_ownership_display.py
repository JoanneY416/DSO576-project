"""O2: source ownership metadata must survive display without becoming a filter.

Run without Streamlit: python -m unittest discover -s tests -p test_ownership_display.py -v
The AST loader executes the actual display function, without starting the page.
"""
import ast
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def display_function():
    tree = ast.parse((ROOT / "app.py").read_text(encoding="utf-8"))
    nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef)
             and n.name == "eligible_display_table"]
    scope = {"pd": pd, "CATEGORY_COLUMNS": [f"category{i}" for i in range(1, 9)]}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "app.py", "exec"), scope)
    return scope["eligible_display_table"]


class OwnershipDisplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = pd.read_csv(ROOT / "data/podcasts_sample.csv", low_memory=False)
        cls.source["latest_episode"] = pd.to_datetime(
            cls.source["newestItemPubdate"].replace(0, pd.NA), unit="s", utc=True
        )
        cls.source["episode_count"] = cls.source["episodeCount"]
        cls.source["discovery_score"] = cls.source["popularityScore"]

    def rows(self, *ids):
        return self.source.loc[self.source["id"].isin(ids)].copy()

    def display(self, rows):
        return display_function()(rows)

    def test_real_fox_news_metadata(self):
        row = self.display(self.rows(6059215)).iloc[0]
        self.assertEqual(row["Title"], "The FOX True Crime Podcast")
        self.assertEqual(row["Author / publisher (source)"], "Fox Audio Network")
        self.assertEqual(row["Owner (source)"], "Fox News")

    def test_real_iheart_owned_feed_is_visible_and_retained(self):
        table = self.display(self.rows(810178))
        self.assertEqual(len(table), 1)
        self.assertEqual(table.iloc[0]["Owner (source)"], "iHeartPodcasts")
        self.assertEqual(table.iloc[0]["Author / publisher (source)"],
                         "Fox Sports Radio and iHeartPodcasts")

    def test_blank_null_and_whitespace_are_explicit(self):
        rows = pd.concat([self.rows(810178)] * 4, ignore_index=True)
        rows["itunesAuthor"] = [None, "", " \t ", pd.NA]
        rows["itunesOwnerName"] = [float("nan"), pd.NA, "", "  "]
        table = self.display(rows)
        for column in ["Author / publisher (source)", "Owner (source)"]:
            self.assertEqual(table[column].tolist(), ["Not provided by source"] * 4)

    def test_missing_columns_have_explicit_fallback(self):
        rows = self.rows(810178).drop(columns=["itunesAuthor", "itunesOwnerName"])
        table = self.display(rows)
        self.assertEqual(table.iloc[0]["Owner (source)"], "Not provided by source")
        self.assertEqual(table.iloc[0]["Author / publisher (source)"], "Not provided by source")

    def test_trim_unicode_and_keep_distinct_fields(self):
        rows = self.rows(810178)
        rows["itunesAuthor"] = "  Équipe 播客  "
        rows["itunesOwnerName"] = "  Société 所有者  "
        row = self.display(rows).iloc[0]
        self.assertEqual(row["Author / publisher (source)"], "Équipe 播客")
        self.assertEqual(row["Owner (source)"], "Société 所有者")

    def test_preserve_rows_order_values_and_source(self):
        rows = self.rows(6059215, 810178).iloc[::-1]
        original = rows.copy(deep=True)
        table = self.display(rows)
        self.assertEqual(table.index.tolist(), rows.index.tolist())
        self.assertEqual(table["Title"].tolist(), rows["title"].tolist())
        self.assertEqual(table["Episodes"].tolist(), rows["episode_count"].tolist())
        self.assertEqual(table["Discovery score"].tolist(), rows["discovery_score"].tolist())
        self.assertEqual(table.columns.tolist()[:3],
                         ["Title", "Author / publisher (source)", "Owner (source)"])
        pd.testing.assert_frame_equal(rows, original)

    def test_empty_results_keep_schema(self):
        table = self.display(self.source.iloc[:0])
        self.assertTrue(table.empty)
        self.assertIn("Owner (source)", table.columns)
        self.assertIn("Author / publisher (source)", table.columns)


if __name__ == "__main__":
    unittest.main()
