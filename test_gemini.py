import unittest
from unittest.mock import patch, Mock
import providers as p


class GeminiQuotaTests(unittest.TestCase):
    @patch.object(p, "_store_cached_provider")
    @patch.object(p, "_get_agy_valid_token", return_value="test")
    @patch.object(p.requests, "post")
    def test_refresh_and_summary(self, post, token, store):
        cfg = {"auth": {"antigravity": {"plan": "test"}}}

        def fetch(fraction, groups):
            models = {name: {"quotaInfo": {"remainingFraction": fraction}}
                      for name in ("gemini-a", "gemini-b")}
            post.side_effect = [Mock(status_code=200, **{"json.return_value": data})
                                for data in ({"models": models}, {"groups": groups})]
            return p.fetch_antigravity_usage(cfg, force=True)["boxes"]

        groups = [{"displayName": "Claude", "buckets": [{"remainingFraction": 1}]}]
        self.assertEqual([b["remaining_pct"] for b in fetch(.975, groups)], [97.5, 100])
        first = fetch(0, groups)[0]
        self.assertEqual(first["title"], "Gemini")
        self.assertIn("quota_notice", first)
        self.assertEqual(first["remaining_pct"], 0)
        self.assertEqual(len(fetch(None, groups)), 1)
        groups.append({"displayName": "Gemini", "buckets": [{"window": "weekly", "remaining": {"remainingFraction": 0}}]})
        self.assertEqual([b["remaining_pct"] for b in fetch(.9, groups)], [0, 100])
        self.assertNotIn("quota_notice", fetch(.9, groups)[0])
