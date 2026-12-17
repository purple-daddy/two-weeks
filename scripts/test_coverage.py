#!/usr/bin/env python3
"""Tests for the sources guard and the findings prompt (run: python3 -m unittest scripts/test_coverage.py -v). Offline: DNS is patched."""
import datetime
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import update_daily as U  # noqa: E402

TODAY = datetime.date(2026, 12, 17)


class Coverage(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(U, "public_https", lambda u: u.startswith("https://"))   # no DNS in tests
        p.start()
        self.addCleanup(p.stop)

    def test_empty_checked_is_a_failed_run(self):
        with self.assertRaises(RuntimeError):
            U.require_coverage({}, "2026-11-17", TODAY)
        with self.assertRaises(RuntimeError):
            U.require_coverage({"sources": []}, "2026-11-17", TODAY)

    def test_only_bad_sources_is_a_failed_run(self):
        bad = {"sources": [{"url": "http://example.com/a"}, "https://example.com/string-row", {"url": "not a url"}]}
        with self.assertRaises(RuntimeError):
            U.require_coverage(bad, "2026-11-17", TODAY)

    def test_one_good_source_passes(self):
        got = U.require_coverage({"sources": [{"url": "https://www.teslarati.com/x", "what": "search"}]}, "2026-11-17", TODAY)
        self.assertEqual(got, ["https://www.teslarati.com/x"])

    def test_sources_list_is_capped(self):
        many = {"sources": [{"url": f"https://example.com/{i}"} for i in range(200)]}
        self.assertEqual(len(U.require_coverage(many, "2026-11-17", TODAY)), 50)

    def test_checked_of_the_wrong_type_is_a_failed_run(self):
        with self.assertRaises(RuntimeError):
            U.require_coverage({"sources": "https://example.com/a"}, "2026-11-17", TODAY)

    def test_parse_answer_keeps_checked(self):
        ans = U.parse_answer('{"promises": [], "checked": {"sources": [{"url": "https://a.example/x"}]}}')
        self.assertEqual(ans["checked"]["sources"][0]["url"], "https://a.example/x")
        self.assertEqual(U.parse_answer('{"promises": []}')["checked"], {})

    def test_prompt_demands_sources(self):
        p = U.research_prompt(TODAY, "2026-11-17")
        self.assertIn("checked.sources", p)
        self.assertIn("An empty list is a failed run", p)


if __name__ == "__main__":
    unittest.main()
