"""Network-free integration time checks."""

import io
import json
import unittest
from unittest.mock import patch

import integration_latency as latency


def pull(number, events=()):
    return {
        "number": number, "baseRefName": "main", "createdAt": "2026-12-11T05:00:00Z",
        "mergedAt": "2026-12-11T11:30:00+02:00",
        "commits": {"nodes": [{"commit": {"authoredDate": "2026-12-11T01:00:00Z"}}]},
        "timelineItems": {"nodes": events},
    }


def sample(*rows):
    return {"data": {"repository": {"nameWithOwner": "org/book", "pullRequests": {"nodes": rows}}}}


class LatencyTest(unittest.TestCase):
    def test_review_start_is_separate_from_opening(self):
        event = {"__typename": "ReadyForReviewEvent", "createdAt": "2026-12-11T09:00:00Z"}
        result = latency.report(sample(pull(5, [event]), pull(4)), "main")
        self.assertEqual(result["merged_prs_by_creation_desc"], [5, 4])
        self.assertEqual(result["first_commit_to_merge"]["median_hours"], 8.5)
        self.assertEqual(result["opened_to_merge"]["median_hours"], 4.5)
        self.assertEqual(result["ready_for_review_to_merge"], {
            "n": 2, "median_hours": 2.5, "p90_hours": 4.5, "missing_or_invalid": 0,
        })

    def test_incomplete_data_does_not_count_as_zero(self):
        row = pull(1, [{"__typename": "ConvertToDraftEvent"}])
        row["commits"]["nodes"] = []
        other = pull(2, [{"__typename": "ReadyForReviewEvent", "createdAt": "2026-12-10T01:00:00Z"}])
        other["commits"]["nodes"][0]["commit"]["authoredDate"] = "2026-12-12T01:00:00Z"
        result = latency.report(sample(row, other), "main")
        self.assertEqual(result["opened_to_merge"]["n"], 2)
        for key in ("first_commit_to_merge", "ready_for_review_to_merge"):
            self.assertEqual(result[key], {
                "n": 0, "median_hours": None, "p90_hours": None, "missing_or_invalid": 2,
            })

    def test_p90_uses_nearest_rank(self):
        self.assertEqual(latency.summarize(range(1, 11))["p90_hours"], 9)
        self.assertEqual(latency.summarize(range(1, 12))["p90_hours"], 10)
        self.assertEqual(latency.summarize([None, 0])["median_hours"], 0)
        self.assertIsNone(latency.report(sample(), "main")["opened_to_merge"]["p90_hours"])

    def test_wrong_base_or_partial_response_fails(self):
        with self.assertRaises(ValueError):
            latency.report(sample(pull(1)), "develop")
        with self.assertRaises(ValueError):
            latency.report(dict(sample(), errors=["rate limited"]), "main")

    @patch("integration_latency.subprocess.check_output")
    def test_raw_and_replay(self, gh):
        gh.return_value = json.dumps(sample(pull(1))).encode()
        with patch("sys.argv", ["cli", "--repo", "org/book", "--raw", "--limit", "5"]), \
                patch("sys.stdout", new_callable=io.StringIO) as out:
            latency.main()
        command = gh.call_args.args[0]
        self.assertEqual(command[:3], ["gh", "api", "graphql"])
        self.assertIn("count=5", command)
        with patch("sys.argv", ["cli", "--input", "sample.json"]), \
                patch("pathlib.Path.read_bytes", return_value=out.getvalue().encode()), \
                patch("sys.stdout", new_callable=io.StringIO) as replay:
            latency.main()
        self.assertEqual(json.loads(replay.getvalue())["opened_to_merge"]["n"], 1)
        gh.assert_called_once()


if __name__ == "__main__":
    unittest.main()
