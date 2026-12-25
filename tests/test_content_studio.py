"""Offline checks of the optional Python in the standalone skill."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
NOW = "2026-12-25T16:00:00Z"


def row(key, published="2026-12-01T10:00:00Z", views=5000, **fields):
    item = dict(url="https://example.org/" + key, published=published, collected=NOW,
                views=views, platform="YouTube", format="Shorts", account="A", topic="sport")
    return {**item, **fields}


def sample(**fields):
    return [row("pick", "2026-12-18T16:00:00Z", 1000000, candidate=True) | fields,
            *(row(str(i), f"2026-12-{i:02}T12:00:00Z") for i in range(1, 6))]


class ContentStudio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        name = "navidu-content-studio"
        source = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert source.startswith("---\nname: " + name + "\n")
        for path in [ROOT / "skills" / name / "SKILL.md", ROOT / "README.md"]:
            if any("\u0400" <= ch <= "\u04ff" for ch in path.read_text(encoding="utf-8")):
                raise AssertionError(f"Expected English only in {path}")
        code = source.split("```python\n")[1].split("\n```")[0]
        cls.scope = {}
        exec(code, cls.scope)

    def score(self, rows):
        with patch("urllib.request.OpenerDirector.open", side_effect=AssertionError("offline")):
            return self.scope["rank"](rows, NOW)

    def test_exact_boundaries_and_history_older_than_week(self):
        for pub in (NOW, "2026-12-18T16:00:00Z", "2026-12-18T20:00:00+04:00"):
            hit, = self.score(sample(published=pub))["confirmed"]
            self.assertEqual((hit["median"], hit["n"], hit["multiple"]), (5000, 5, 200))

    def test_empty_and_exclusions(self):
        for change in ({"views": 999999}, {"published": "2026-12-18T15:59:59Z"}):
            result = self.score(sample(**change))
            self.assertEqual(result["confirmed"], [])
            self.assertEqual(len(result["excluded"]), 1)
        self.assertFalse(self.score([])["confirmed"])

    def test_strict_median_without_extra_threshold(self):
        rows = sample()
        for r in rows[1:]:
            r["views"] = 1000000
        self.assertEqual(len(self.score(rows)["excluded"]), 1)
        rows[0]["views"] += 1
        self.assertEqual(len(self.score(rows)["confirmed"]), 1)

    def test_manual_input_missing_or_stale(self):
        for change in ({"published": "7 days ago"}, {"published": "2026-12-18"},
                       {"published": "2026-12-25T16:00:01Z"}, {"views": "1M"},
                       {"views": None}, {"collected": "2026-12-21T00:00:00Z"},
                       {"account": ""}, {"url": ""}):
            self.assertEqual(len(self.score(sample(**change))["unverified"]), 1)
        rows = sample()
        for r in rows[1:]:
            r["views"] = 0
        hit, = self.score(rows)["unverified"]
        self.assertEqual(hit["median"], 0)
        self.assertNotIn("multiple", hit)

    def test_no_self_duplicates_later_or_unrelated_videos(self):
        rows = sample()[:-1]
        rows += [rows[0], rows[1], row("later", NOW), row("same", rows[0]["published"]),
                 row("channel", account="B"), row("network", platform="VK"),
                 row("long", format="Long"), row("subject", topic="cooking")]
        self.assertEqual(self.score(rows)["unverified"][0]["n"], 4)

    def test_even_median_and_limit(self):
        rows = sample()[:1] + [row(str(i), f"2026-12-{i:02}T12:00:00Z", i) for i in range(1, 13)]
        hit, = self.score(rows)["confirmed"]
        self.assertEqual((hit["n"], hit["median"]), (10, 7.5))

    def test_sort(self):
        rows = []
        for account, day, views in (("A", 22, 1000000), ("B", 21, 1500000), ("C", 23, 1000000)):
            rows.extend([r | {"url": r["url"] + account, "account": account}
                         for r in sample(published=f"2026-12-{day}T12:00:00Z", views=views)])
        self.assertEqual([a["account"] for a in self.score(rows)["confirmed"]], ["B", "C", "A"])

    def test_search_and_details_are_separate(self):
        vid = "a01b23c45d6"
        card = {"shortsLockupViewModel": {"entityId": "shorts-shelf-item-" + vid, "accessibilityText": "1M"}}
        page = {"playabilityStatus": {"status": "OK"}, "videoDetails": {"videoId": vid, "channelId": "A", "title": "Test"},
                "microformat": {"playerMicroformatRenderer": {"isShortsEligible": True, "publishDate": NOW, "viewCount": "999999"}}}
        with patch("urllib.request.OpenerDirector.open") as http:
            read = http.return_value.__enter__.return_value.read
            read.return_value = ("var ytInitialData = " + json.dumps([card, card]) + ";").encode()
            self.assertEqual(self.scope["shorts"]("football shorts"), {vid: "1M"})
            self.assertIn("search_query=football+shorts", http.call_args.args[0])
            self.assertIn(vid, self.scope["shorts"]("@club"))
            self.assertIn("/@club/shorts", http.call_args.args[0])
            read.return_value = ("var ytInitialPlayerResponse = " + json.dumps(page)).encode()
            self.assertEqual(self.scope["detail"](vid)["views"], 999999)
            read.return_value = b'var ytInitialPlayerResponse = {"playabilityStatus":{"status":"LOGIN_REQUIRED"}}'
            with self.assertRaises(ValueError):
                self.scope["detail"](vid)
            with self.assertRaises(ValueError):
                self.scope["detail"]("https://example.org/")


if __name__ == "__main__":
    unittest.main()
