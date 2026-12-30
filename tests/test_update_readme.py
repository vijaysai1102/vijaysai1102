import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_readme as updater


def release(tag: str, published_at: str | None, draft: bool = False) -> dict:
    return {"tag_name": tag, "published_at": published_at, "draft": draft, "html_url": f"https://example.com/{tag}"}


class ReleaseTests(unittest.TestCase):
    def test_counts_published_releases_and_ignores_drafts(self):
        values = updater.summarize_releases([
            release("v0.3.0", None, draft=True),
            release("v0.2.0", "2026-12-29T18:46:45Z"),
            release("v0.1.0", "2026-11-08T00:10:46Z"),
        ])
        self.assertEqual(values["megatron_release_count"], "2")
        self.assertIn(">v0.2.0</a>", values["megatron_version"])
        self.assertEqual(values["megatron_released"], "Dec 29, 2026")
        self.assertEqual(values["megatron_first_release"], "Nov 8, 2026")

    def test_only_drafts_is_an_error(self):
        with self.assertRaises(updater.SourceError):
            updater.summarize_releases([release("v0.1.0", None, draft=True)])


class ParserTests(unittest.TestCase):
    def test_history_latency_uses_the_history_column(self):
        report = (
            "| 25 | Before | 5.1 | 6,052 ms | 19.6% | 18,144 ms | 5,752 ms | 6,477 ms |\n"
            "| 25 | After | 68.7 | 366 ms | 0% | 549 ms | 507 ms | 1,365 ms |\n"
        )
        self.assertEqual(
            updater.parse_history_latency(report),
            {"ledgerflow_before": "18.1s", "ledgerflow_after": "0.55s"},
        )

    def test_changed_report_format_is_an_error(self):
        with self.assertRaises(updater.SourceError):
            updater.parse_history_latency("no table here")

    def test_service_count_ignores_the_frontend(self):
        readme = "| `api-gateway` | 8080 |\n| `order-service` | 8084 |\n| `frontend` | 3000 |\n"
        self.assertEqual(updater.parse_service_count(readme), {"fulfillops_services": "Two"})

    def test_stock_race_reports_no_overselling_in_words(self):
        readme = "| 200 orders at once for 50 units | 50 confirmed, 150 failed, 0 oversold |\n"
        self.assertEqual(updater.parse_stock_race(readme)["fulfillops_oversold"], "none")
        self.assertEqual(updater.parse_stock_race(readme)["fulfillops_orders"], "200")

    def test_backtest_reads_model_and_baseline(self):
        readme = "| Directional accuracy | **52.2%** | 50.0% |\n"
        self.assertEqual(updater.parse_backtest(readme), {"silver_accuracy": "52.2%", "silver_baseline": "50%"})

    def test_forecast_scores_read_the_last_column(self):
        readme = "| Temperature (°C) | ARIMA | 0.249 | 0.321 | **0.936** |\n| Precipitation (mm) | ARIMA | 0.024 | 0.031 | 0.010 |\n"
        self.assertEqual(
            updater.parse_forecast_scores(readme), {"weather_temperature": "0.936", "weather_precipitation": "0.010"}
        )

    def test_job_boards(self):
        readme = "feed, and roughly 1,300 Ashby, Lever\ntypical run sees 85–90k live postings."
        self.assertEqual(updater.parse_job_boards(readme), {"scanner_boards": "1,300", "scanner_postings": "85k+"})

    def test_project_date_skips_automation_commits(self):
        def commit(message: str, date: str) -> dict:
            return {"commit": {"message": message, "committer": {"date": date}}}

        commits = [commit("ci: notify", "2026-12-30T04:00:00Z"), commit("Fix demo", "2026-04-26T06:21:02Z")]
        self.assertEqual(updater.latest_project_change(commits), "Apr 26, 2026")
        with self.assertRaises(updater.SourceError):
            updater.latest_project_change(commits[:1])

    def test_recall_comes_from_the_resnet_row(self):
        readme = "| Baseline CNN | 74% | ~82% | ~88% | ~85% |\n| ResNet50 (fine-tuned) | 92% | 90.5% | 98.2% | 94.2% |\n"
        self.assertEqual(updater.parse_recall(readme), {"pneumonet_recall": "98.2%"})

    def test_rulebooks_list_every_season(self):
        readme = "| 2026 | [Section C, Issue 21, x](u) |\n| 2027 | [Section C, Issue 04, x](u) |\n"
        self.assertEqual(updater.parse_rulebooks(readme), {"f1_rulebooks": "2026 (Issue 21) and 2027 (Issue 4)"})

    def test_pull_request_titles_are_escaped(self):
        listed = updater.list_pull_requests({"items": [{"title": "fix [x] <b>", "html_url": "https://example.com/1"}]})
        self.assertIn(r"[fix \[x\] &lt;b&gt;](https://example.com/1)", listed["orca_pull_requests"])


class RenderTests(unittest.TestCase):
    def test_replaces_known_values_and_keeps_the_rest(self):
        readme = "a <!-- live:one -->old<!-- /live --> b <!-- live:two -->kept<!-- /live --> c"
        self.assertEqual(
            updater.render(readme, {"one": r"new \1"}),
            r"a <!-- live:one -->new \1<!-- /live --> b <!-- live:two -->kept<!-- /live --> c",
        )


if __name__ == "__main__":
    unittest.main()
