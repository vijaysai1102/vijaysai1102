import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_recently_shipped as updater  # noqa: E402


def repository_payload(full_name: str, pushed_at: str, **overrides) -> dict:
    item = {
        "full_name": full_name,
        "description": "A project",
        "html_url": f"https://github.com/{full_name}",
        "pushed_at": pushed_at,
        "fork": False,
        "archived": False,
        "private": False,
    }
    item.update(overrides)
    return item


class ParseReleasesTest(unittest.TestCase):
    def test_skips_drafts_and_prereleases(self):
        payload = [
            {"tag_name": "v1.0.0", "html_url": "u1", "published_at": "2026-12-03T10:00:00Z"},
            {"tag_name": "v1.1.0-rc", "html_url": "u2", "published_at": "2026-12-04T10:00:00Z", "prerelease": True},
            {"tag_name": "v2.0.0", "html_url": "u3", "published_at": None, "draft": True},
        ]
        releases = updater.parse_releases("owner/app", payload)
        self.assertEqual([release.tag for release in releases], ["v1.0.0"])
        self.assertEqual(releases[0].published_on, "2026-12-03")


class ParseRepositoriesTest(unittest.TestCase):
    def test_excludes_profile_forks_archived_private_and_undescribed(self):
        payload = [
            repository_payload("vijaysai1102/kept", "2026-12-01T00:00:00Z"),
            repository_payload(updater.PROFILE_REPOSITORY, "2026-12-05T00:00:00Z"),
            repository_payload("vijaysai1102/fork", "2026-12-05T00:00:00Z", fork=True),
            repository_payload("vijaysai1102/old", "2026-12-05T00:00:00Z", archived=True),
            repository_payload("vijaysai1102/secret", "2026-12-05T00:00:00Z", private=True),
            repository_payload("vijaysai1102/blank", "2026-12-05T00:00:00Z", description=None),
        ]
        self.assertEqual([repository.name for repository in updater.parse_repositories(payload)], ["vijaysai1102/kept"])


class OrderingTest(unittest.TestCase):
    def test_newest_repositories_deduplicates_and_sorts(self):
        older = updater.Repository("a/one", "d", "u", "2026-11-01")
        newer = updater.Repository("a/two", "d", "u", "2026-12-01")
        self.assertEqual(updater.newest_repositories([older, newer, older], 5), [newer, older])

    def test_newest_releases_limits_count(self):
        releases = [updater.Release("a/b", f"v{day}", "u", f"2026-12-{day:02d}") for day in range(1, 8)]
        self.assertEqual([release.tag for release in updater.newest_releases(releases, 2)], ["v7", "v6"])


class RenderTest(unittest.TestCase):
    def test_shortens_long_descriptions(self):
        text = "x" * 200
        self.assertEqual(len(updater.shorten(text)), updater.DESCRIPTION_MAX_LENGTH)
        self.assertTrue(updater.shorten(text).endswith("…"))

    def test_short_descriptions_are_unchanged(self):
        self.assertEqual(updater.shorten("Daily forecasts"), "Daily forecasts")

    def test_display_date_is_human_readable(self):
        self.assertEqual(updater.display_date("2026-12-03"), "Dec 3, 2026")

    def test_render_lists_both_columns(self):
        section = updater.render_section(
            [updater.Release("Megatron-HQ/Megatron", "v0.6.1", "https://r", "2026-12-03")],
            [updater.Repository("vijaysai1102/silver-predictor", "Daily forecasts", "https://s", "2026-12-08")],
        )
        self.assertIn("- [Megatron v0.6.1](https://r) · Dec 3, 2026", section)
        self.assertIn("- [silver-predictor](https://s) · Daily forecasts", section)


class ReplaceBetweenMarkersTest(unittest.TestCase):
    def test_replaces_only_the_marked_block(self):
        document = f"before\n{updater.START_MARKER}\nold\n{updater.END_MARKER}\nafter\n"
        updated = updater.replace_between_markers(document, "new")
        self.assertEqual(updated, f"before\n{updater.START_MARKER}\nnew\n{updater.END_MARKER}\nafter\n")

    def test_is_idempotent(self):
        document = f"{updater.START_MARKER}\nold\n{updater.END_MARKER}"
        once = updater.replace_between_markers(document, "new")
        self.assertEqual(updater.replace_between_markers(once, "new"), once)

    def test_rejects_missing_markers(self):
        with self.assertRaises(ValueError):
            updater.replace_between_markers("no markers here", "new")

    def test_rejects_reversed_markers(self):
        with self.assertRaises(ValueError):
            updater.replace_between_markers(f"{updater.END_MARKER}\n{updater.START_MARKER}", "new")


if __name__ == "__main__":
    unittest.main()
