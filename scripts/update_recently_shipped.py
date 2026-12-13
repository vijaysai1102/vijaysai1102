"""Refresh the "Recently shipped" block of the profile README from public GitHub data."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

GITHUB_API_URL = "https://api.github.com"
PROFILE_OWNER = "vijaysai1102"
PROFILE_REPOSITORY = f"{PROFILE_OWNER}/{PROFILE_OWNER}"
RELEASE_REPOSITORIES = (
    "Megatron-HQ/Megatron",
    "vijaysai1102/PingBack",
    "vijaysai1102/world-cup-2026-cst-tracker",
)
REPOSITORY_SOURCES = (
    f"/users/{PROFILE_OWNER}/repos?type=owner&sort=pushed&per_page=50",
    "/orgs/Megatron-HQ/repos?type=public&sort=pushed&per_page=50",
)
RELEASES_PER_REPOSITORY = 3
RELEASES_SHOWN = 5
REPOSITORIES_SHOWN = 5
START_MARKER = "<!-- recently-shipped:start -->"
END_MARKER = "<!-- recently-shipped:end -->"
README_PATH = Path(__file__).resolve().parent.parent / "README.md"
REQUEST_TIMEOUT_SECONDS = 20
DESCRIPTION_MAX_LENGTH = 60


@dataclass(frozen=True)
class Release:
    repository: str
    tag: str
    url: str
    published_on: str


@dataclass(frozen=True)
class Repository:
    name: str
    description: str
    url: str
    pushed_on: str


def fetch_json(path: str, token: str | None) -> list[dict]:
    request = urllib.request.Request(f"{GITHUB_API_URL}{path}")
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", "profile-readme-updater")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        return json.load(response)


def to_date(timestamp: str) -> str:
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).date().isoformat()


def display_date(iso_date: str) -> str:
    parsed = datetime.fromisoformat(iso_date)
    return f"{parsed:%b} {parsed.day}, {parsed.year}"


def parse_releases(repository: str, payload: list[dict]) -> list[Release]:
    return [
        Release(repository, item["tag_name"], item["html_url"], to_date(item["published_at"]))
        for item in payload
        if not item.get("draft") and not item.get("prerelease") and item.get("published_at")
    ]


def is_showcase_repository(item: dict) -> bool:
    return (
        not item.get("fork")
        and not item.get("archived")
        and not item.get("private")
        and bool(item.get("description"))
        and item["full_name"] != PROFILE_REPOSITORY
    )


def parse_repositories(payload: list[dict]) -> list[Repository]:
    return [
        Repository(item["full_name"], item["description"].strip(), item["html_url"], to_date(item["pushed_at"]))
        for item in payload
        if is_showcase_repository(item)
    ]


def newest_releases(releases: list[Release], limit: int) -> list[Release]:
    return sorted(releases, key=lambda release: release.published_on, reverse=True)[:limit]


def newest_repositories(repositories: list[Repository], limit: int) -> list[Repository]:
    unique_by_name = {repository.name: repository for repository in repositories}
    return sorted(unique_by_name.values(), key=lambda repository: repository.pushed_on, reverse=True)[:limit]


def short_name(full_name: str) -> str:
    return full_name.split("/", 1)[1]


def shorten(text: str, limit: int = DESCRIPTION_MAX_LENGTH) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def render_section(releases: list[Release], repositories: list[Repository]) -> str:
    release_lines = [
        f"- [{short_name(release.repository)} {release.tag}]({release.url}) · {display_date(release.published_on)}"
        for release in releases
    ]
    repository_lines = [
        f"- [{short_name(repository.name)}]({repository.url}) · {shorten(repository.description)}"
        for repository in repositories
    ]
    return "\n".join([
        '<table><tr><td valign="top" width="50%">',
        "",
        "**Latest releases**",
        "",
        *release_lines,
        "",
        '</td><td valign="top" width="50%">',
        "",
        "**Recently updated**",
        "",
        *repository_lines,
        "",
        "</td></tr></table>",
    ])


def replace_between_markers(document: str, section: str) -> str:
    start = document.find(START_MARKER)
    end = document.find(END_MARKER)
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"README must contain {START_MARKER} followed by {END_MARKER}")
    return f"{document[: start + len(START_MARKER)]}\n{section}\n{document[end:]}"


def collect_releases(token: str | None) -> list[Release]:
    releases: list[Release] = []
    for repository in RELEASE_REPOSITORIES:
        payload = fetch_json(f"/repos/{repository}/releases?per_page={RELEASES_PER_REPOSITORY}", token)
        releases.extend(parse_releases(repository, payload))
    return newest_releases(releases, RELEASES_SHOWN)


def collect_repositories(token: str | None) -> list[Repository]:
    repositories: list[Repository] = []
    for source in REPOSITORY_SOURCES:
        repositories.extend(parse_repositories(fetch_json(source, token)))
    return newest_repositories(repositories, REPOSITORIES_SHOWN)


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    try:
        releases = collect_releases(token)
        repositories = collect_repositories(token)
    except urllib.error.URLError as error:
        print(f"GitHub API request failed; README left unchanged: {error}", file=sys.stderr)
        return 1
    if not releases or not repositories:
        print("GitHub API returned no releases or repositories; README left unchanged.", file=sys.stderr)
        return 1

    current = README_PATH.read_text(encoding="utf-8")
    updated = replace_between_markers(current, render_section(releases, repositories))
    if updated == current:
        print("Recently shipped is already current.")
        return 0
    README_PATH.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Updated Recently shipped: {len(releases)} releases, {len(repositories)} repositories.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
