"""Validate projects.json and keep the README table in sync, offline."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--write", action="store_true", help="refresh the README table")
args = parser.parse_args()

projects = json.loads((root / "projects.json").read_text(encoding="utf-8"))
if not isinstance(projects, list) or not projects:
    parser.error("projects.json must be a non-empty array")

fields = {"name", "url", "method", "role", "description", "source"}
seen = set()
rows = [
    "| Method | Project | Role | When to use it | Evidence |",
    "| --- | --- | --- | --- | --- |",
]
for i, project in enumerate(projects, 1):
    if not isinstance(project, dict) or project.keys() != fields:
        parser.error(f"record {i} must have exactly {sorted(fields)}")
    for key, value in project.items():
        if not isinstance(value, str) or not value.strip() or re.search(r"[|\r\n]", value):
            parser.error(f"record {i} has invalid text in {key}")
    url = project["url"]
    if not re.fullmatch(r"https://github\.com/[\w-]+/[\w.-]+", url):
        parser.error(f"invalid repository URL in record {i}")
    if url.casefold() in seen:
        parser.error(f"duplicate repository {url}")
    seen.add(url.casefold())
    source = urlsplit(project["source"])
    if source.scheme != "https" or not source.hostname or re.search(r"[\s()]", project["source"]):
        parser.error(f"invalid source URL in record {i}")
    rows.append(
        "| {method} | [{name}]({url}) | {role} | {description} | [Source]({source}) |".format(**project)
    )

readme = root / "README.md"
original = readme.read_text(encoding="utf-8")
start, end = "<!-- projects:start -->", "<!-- projects:end -->"
if original.count(start) != 1 or original.count(end) != 1 or original.index(start) > original.index(end):
    parser.error("expected one pair of project table markers in README.md")
before, _, table = original.partition(start)
updated = before + start + "\n\n" + "\n".join(rows) + "\n\n" + end + table.partition(end)[2]
if updated != original:
    if not args.write:
        parser.error("README table is stale. Run python3 check.py --write")
    readme.write_text(updated, encoding="utf-8")
print(f"Checked {len(projects)} projects and README table")
