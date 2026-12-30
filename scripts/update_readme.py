"""Refresh the live values in README.md from the project repositories.

README.md is the template. Each live value sits between a pair of comments:

    <!-- live:megatron_version -->v0.8.1<!-- /live -->

Everything outside the comments is ordinary text and is never touched. When a
source cannot be read, its previous value stays in place and a warning is logged.
"""

import argparse
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

README_PATH = Path(__file__).resolve().parent.parent / "README.md"
GITHUB_API = "https://api.github.com"
NPM_REGISTRY = "https://registry.npmjs.org"
OWNER = "vijaysai1102"
MEGATRON = "Megatron-HQ/Megatron"
ORCA = "stablyai/orca"

REQUEST_TIMEOUT_SECONDS = 15
REQUEST_ATTEMPTS = 3
RELEASES_PER_PAGE = 100
LISTED_PULL_REQUESTS = 5
RECENT_COMMITS = 30
LOAD_TEST_USERS = 25
MILLISECONDS_PER_SECOND = 1000
NUMBER_WORDS = ("Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten")

LIVE_VALUE = re.compile(r"(<!-- live:(?P<key>\w+) -->)(?P<value>.*?)(<!-- /live -->)", re.DOTALL)


class SourceError(Exception):
    """A source could not be read or no longer has the expected format."""


# --- Fetching ---------------------------------------------------------------


def fetch(url: str, accept: str) -> str:
    headers = {"Accept": accept, "User-Agent": "profile-readme-updater"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(GITHUB_API):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    for attempt in range(1, REQUEST_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                return response.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt == REQUEST_ATTEMPTS:
                raise SourceError(f"{url}: {error}") from error
            time.sleep(attempt)
    raise AssertionError("unreachable")


def fetch_json(path: str):
    return json.loads(fetch(f"{GITHUB_API}/{path}", "application/vnd.github+json"))


def fetch_file(repository: str, path: str) -> str:
    return fetch(f"{GITHUB_API}/repos/{OWNER}/{repository}/contents/{path}", "application/vnd.github.raw")


def fetch_releases(repository: str) -> list[dict]:
    releases: list[dict] = []
    page = 1
    while True:
        batch = fetch_json(f"repos/{repository}/releases?per_page={RELEASES_PER_PAGE}&page={page}")
        releases.extend(batch)
        if len(batch) < RELEASES_PER_PAGE:
            return releases
        page += 1


# --- Formatting -------------------------------------------------------------


def find(pattern: str, text: str) -> re.Match[str]:
    match = re.search(pattern, text, re.MULTILINE)
    if not match:
        raise SourceError(f"pattern not found: {pattern}")
    return match


def format_date(timestamp: str) -> str:
    moment = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    return f"{moment:%b} {moment.day}, {moment.year}"


def format_seconds(milliseconds: str) -> str:
    seconds = int(milliseconds.replace(",", "")) / MILLISECONDS_PER_SECOND
    return f"{seconds:.1f}s" if seconds >= 10 else f"{seconds:.2f}s"


def format_count(count: int) -> str:
    return NUMBER_WORDS[count] if count < len(NUMBER_WORDS) else str(count)


# --- Parsing ----------------------------------------------------------------


def summarize_releases(releases: list[dict]) -> dict[str, str]:
    published = sorted(
        (release for release in releases if not release["draft"]),
        key=lambda release: release["published_at"],
    )
    if not published:
        raise SourceError("no published releases")
    first, latest = published[0], published[-1]
    tag = html.escape(latest["tag_name"])
    return {
        "megatron_version": f'<a href="{html.escape(latest["html_url"])}">{tag}</a>',
        "megatron_released": format_date(latest["published_at"]),
        "megatron_release_count": str(len(published)),
        "megatron_first_release": format_date(first["published_at"]),
    }


def parse_history_latency(report: str) -> dict[str, str]:
    """Read the transaction history p95, the fourth value after the version column."""
    row = rf"^\| {LOAD_TEST_USERS} \| {{version}} \|(?:[^|]*\|){{{{3}}}} ([\d,]+) ms \|"
    before = find(row.format(version="Before"), report).group(1)
    after = find(row.format(version="After"), report).group(1)
    return {"ledgerflow_before": format_seconds(before), "ledgerflow_after": format_seconds(after)}


def parse_service_count(readme: str) -> dict[str, str]:
    services = re.findall(r"^\| `[a-z-]+-(?:service|gateway)` \|", readme, re.MULTILINE)
    if not services:
        raise SourceError("no services found in the FulfillOps README")
    return {"fulfillops_services": format_count(len(services))}


def parse_stock_race(readme: str) -> dict[str, str]:
    race = find(r"^\| (\d+) orders at once for (\d+) units \| (\d+) confirmed, \d+ failed, (\d+) oversold \|", readme)
    orders, units, confirmed, oversold = race.groups()
    return {
        "fulfillops_orders": orders,
        "fulfillops_units": units,
        "fulfillops_confirmed": confirmed,
        "fulfillops_oversold": "none" if oversold == "0" else oversold,
    }


def parse_backtest(readme: str) -> dict[str, str]:
    accuracy = find(r"^\| Directional accuracy \| \**([\d.]+%)\** \| ([\d.]+)%", readme)
    return {"silver_accuracy": accuracy.group(1), "silver_baseline": f"{float(accuracy.group(2)):g}%"}


def parse_forecast_scores(readme: str) -> dict[str, str]:
    """Read R², the last column, for the strongest and weakest targets."""
    row = r"^\| {target}[^|]*\|(?:[^|]*\|){{3}} \**(-?[\d.]+)\** \|"
    return {
        "weather_temperature": find(row.format(target="Temperature"), readme).group(1),
        "weather_precipitation": find(row.format(target="Precipitation"), readme).group(1),
    }


def parse_job_boards(readme: str) -> dict[str, str]:
    return {
        "scanner_boards": find(r"roughly ([\d,]+) Ashby", readme).group(1),
        "scanner_postings": find(r"sees (\d+)[–-]\d+k live postings", readme).group(1) + "k+",
    }


def parse_rulebooks(readme: str) -> dict[str, str]:
    rulebooks = re.findall(r"^\| (\d{4}) \| \[Section C, Issue (\d+)", readme, re.MULTILINE)
    if not rulebooks:
        raise SourceError("no rulebooks found in the F1 README")
    return {"f1_rulebooks": " and ".join(f"{season} (Issue {int(issue)})" for season, issue in rulebooks)}


def parse_recall(readme: str) -> dict[str, str]:
    return {"pneumonet_recall": find(r"^\| ResNet50[^|]*\|[^|]*\|[^|]*\| ([\d.]+%) \|", readme).group(1)}


def parse_character_traits(readme: str) -> dict[str, str]:
    return {
        "campus_emotions": find(r"\*\*(\d+) emotions\*\*", readme).group(1),
        "campus_relationships": find(r"\*\*(\d+) relationship axes\*\*", readme).group(1),
    }


def list_pull_requests(search_result: dict) -> dict[str, str]:
    pull_requests = search_result["items"]
    if not pull_requests:
        raise SourceError("no merged pull requests found")
    lines = [
        f'- [{escape_markdown(item["title"])}]({item["html_url"]})'
        for item in pull_requests[:LISTED_PULL_REQUESTS]
    ]
    return {"orca_pull_requests": "\n" + "\n".join(lines) + "\n"}


def latest_project_change(commits: list[dict]) -> str:
    """Date the newest commit that changed the project itself, not only its automation."""
    for entry in commits:
        if not entry["commit"]["message"].startswith("ci:"):
            return format_date(entry["commit"]["committer"]["date"])
    raise SourceError(f"no project change in the last {len(commits)} commits")


def escape_markdown(text: str) -> str:
    return re.sub(r"([\\\[\]*_`|])", r"\\\1", html.escape(text, quote=False))


# --- Sources ----------------------------------------------------------------


def megatron_commits() -> dict[str, str]:
    contributors = fetch_json(f"repos/{MEGATRON}/contributors?per_page=100")
    commits = next((entry["contributions"] for entry in contributors if entry["login"] == OWNER), None)
    if commits is None:
        raise SourceError(f"{OWNER} is not in the {MEGATRON} contributors")
    return {"megatron_commits": str(commits)}


def orca_stars() -> dict[str, str]:
    return {"orca_stars": f'{fetch_json(f"repos/{ORCA}")["stargazers_count"] // 1000}k'}


def orca_pull_requests() -> dict[str, str]:
    query = f"repo:{ORCA}+author:{OWNER}+type:pr+is:merged"
    return list_pull_requests(fetch_json(f"search/issues?q={query}&sort=created&order=desc"))


def pingback_version() -> dict[str, str]:
    package = json.loads(fetch(f"{NPM_REGISTRY}/pingback-cli/latest", "application/json"))
    return {"pingback_version": f'v{package["version"]}'}


def last_commit(key: str, repository: str) -> dict[str, str]:
    commits = fetch_json(f"repos/{OWNER}/{repository}/commits?per_page={RECENT_COMMITS}")
    return {key: latest_project_change(commits)}


SOURCES = {
    "Megatron releases": lambda: summarize_releases(fetch_releases(MEGATRON)),
    "Megatron commits": megatron_commits,
    "Orca stars": orca_stars,
    "Orca pull requests": orca_pull_requests,
    "PingBack on npm": pingback_version,
    "LedgerFlow load test": lambda: parse_history_latency(fetch_file("LedgerFlow", "docs/performance-results.md")),
    "FulfillOps services": lambda: parse_service_count(fetch_file("FulfillOps", "README.md")),
    "FulfillOps stock race": lambda: parse_stock_race(fetch_file("FulfillOps", "README.md")),
    "Silver Predictor backtest": lambda: parse_backtest(fetch_file("silver-predictor", "README.md")),
    "WeatherScope scores": lambda: parse_forecast_scores(fetch_file("WeatherScope-AI", "README.md")),
    "Job scanner coverage": lambda: parse_job_boards(fetch_file("newgrad-job-scanner", "README.md")),
    "F1 rulebooks": lambda: parse_rulebooks(fetch_file("F1_Spec_RAG_Agent", "README.md")),
    "PneumoNet recall": lambda: parse_recall(fetch_file("Biomedical_Image_Classifier", "README.md")),
    "Living Campus traits": lambda: parse_character_traits(fetch_file("Living-Campus", "README.md")),
    "LedgerFlow date": lambda: last_commit("ledgerflow_updated", "LedgerFlow"),
    "FulfillOps date": lambda: last_commit("fulfillops_updated", "FulfillOps"),
    "F1 date": lambda: last_commit("f1_updated", "F1_Spec_RAG_Agent"),
    "PneumoNet date": lambda: last_commit("pneumonet_updated", "Biomedical_Image_Classifier"),
    "Living Campus date": lambda: last_commit("campus_updated", "Living-Campus"),
    "PingBack date": lambda: last_commit("pingback_updated", "PingBack"),
}


def collect_values() -> tuple[dict[str, str], list[str]]:
    values: dict[str, str] = {}
    problems: list[str] = []
    with ThreadPoolExecutor(max_workers=6) as executor:
        pending = {name: executor.submit(source) for name, source in SOURCES.items()}
        for name, future in pending.items():
            try:
                values.update(future.result())
            except (SourceError, KeyError, IndexError, ValueError) as error:
                problems.append(f"{name}: {error!r}")
    return values, problems


def render(readme: str, values: dict[str, str]) -> str:
    def replace(match: re.Match[str]) -> str:
        return match[1] + values.get(match["key"], match["value"]) + match[4]

    return LIVE_VALUE.sub(replace, readme)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="exit with an error when a source fails")
    arguments = parser.parse_args()

    values, problems = collect_values()
    current = README_PATH.read_text(encoding="utf-8")
    known_keys = {match["key"] for match in LIVE_VALUE.finditer(current)}
    updated = render(current, values)
    if updated != current:
        README_PATH.write_text(updated, encoding="utf-8", newline="\n")

    for problem in problems:
        print(f"::warning::Kept the previous value. {problem}")
    print(f"{len(known_keys & values.keys())} of {len(known_keys)} live values read; changed: {updated != current}")
    return 1 if problems and arguments.strict else 0


if __name__ == "__main__":
    sys.exit(main())
