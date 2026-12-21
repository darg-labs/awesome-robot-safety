#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must be
installed and authenticated. For every entry that links to a GitHub repository
the script asks the GitHub API for stars, licence, last push, archive status
and description. Entries that link elsewhere are kept with empty GitHub fields.

Usage: python3 scripts/build_corpus.py [--readme README.md] [--out data/corpus.csv]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
GITHUB = re.compile(r"^https://github\.com/(?P<owner>[^/\s]+)/(?P<repo>[^/\s#?]+)")
SKIP_SECTIONS = {"Contents"}


def parse_entries(readme: Path) -> list[dict[str, str]]:
    entries = []
    section = ""
    in_code = False
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section in SKIP_SECTIONS or not section:
            continue
        match = ENTRY.match(line.strip())
        if match:
            entries.append({"section": section, "name": match["name"], "url": match["url"]})
    return entries


def gh_repo(owner_repo: str) -> dict:
    result = subprocess.run(
        ["gh", "api", f"repos/{owner_repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh api repos/{owner_repo} failed: {result.stderr.strip()}")
    return json.loads(result.stdout)


def build_row(entry: dict[str, str]) -> dict[str, str]:
    row = {column: "" for column in COLUMNS}
    row.update(entry)
    match = GITHUB.match(entry["url"])
    if not match:
        return row
    owner_repo = f"{match['owner']}/{match['repo'].removesuffix('.git')}"
    data = gh_repo(owner_repo)
    licence = data.get("license") or {}
    row.update(
        {
            # The API follows renames, so full_name is the canonical owner/name.
            "owner_repo": data.get("full_name", owner_repo),
            "stars": str(data.get("stargazers_count", "")),
            "license_spdx": licence.get("spdx_id") or "",
            "pushed_at": data.get("pushed_at") or "",
            "archived": "true" if data.get("archived") else "false",
            "description_from_github": (data.get("description") or "").strip(),
        }
    )
    if row["owner_repo"].lower() != owner_repo.lower():
        print(f"note: {owner_repo} redirects to {row['owner_repo']}", file=sys.stderr)
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "corpus.csv")
    args = parser.parse_args()

    entries = parse_entries(args.readme)
    if not entries:
        print("no entries found", file=sys.stderr)
        return 1

    rows = []
    failures = 0
    for entry in entries:
        try:
            rows.append(build_row(entry))
        except RuntimeError as error:
            print(f"error: {error}", file=sys.stderr)
            failures += 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
