#!/usr/bin/env python3

# Copyright 2026 Fellipe Lima
# SPDX-License-Identifier: Apache-2.0

from datetime import date
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
IGNORED_DIRS = {".git", ".github", "templates", "scripts", "docs"}


def validate_version_json(version_path: Path, errors: list[str]) -> None:
    if not version_path.is_file():
        errors.append("Missing version.json")
        return

    try:
        data = json.loads(version_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in version.json: {exc}")
        return

    if not isinstance(data, dict):
        errors.append("version.json root must be a JSON object")
        return

    schema_version = data.get("schema_version")
    if not isinstance(schema_version, int) or isinstance(schema_version, bool):
        errors.append("version.json: 'schema_version' must be an integer")

    version_code = data.get("version_code")
    if not isinstance(version_code, int) or isinstance(version_code, bool):
        errors.append("version.json: 'version_code' must be an integer")

    date_str = data.get("date")
    if not isinstance(date_str, str):
        errors.append("version.json: 'date' must be a YYYY-MM-DD string")
    else:
        try:
            date.fromisoformat(date_str)
        except ValueError:
            errors.append(f"version.json: invalid ISO date '{date_str}'")

    download_url = data.get("download_url")
    if not isinstance(download_url, str) or not download_url:
        errors.append("version.json: 'download_url' must be a non-empty string")
    elif isinstance(version_code, int) and not isinstance(version_code, bool):
        expected_suffix = f"/releases/download/v{version_code}/motum_db.zip"
        if not download_url.endswith(expected_suffix):
            errors.append(
                f"version.json: 'download_url' must end with '{expected_suffix}', "
                f"got '{download_url}'"
            )

    summary = data.get("update_summary")
    if not isinstance(summary, dict):
        errors.append("version.json: 'update_summary' must be an object")
        return

    for count_key in ("new_vehicles_count", "new_engines_count", "new_platforms_count"):
        val = summary.get(count_key)
        if not isinstance(val, int) or isinstance(val, bool) or val < 0:
            errors.append(f"version.json: 'update_summary.{count_key}' must be a non-negative integer")

    if not isinstance(summary.get("bug_fixes"), bool):
        errors.append("version.json: 'update_summary.bug_fixes' must be a boolean")

    highlights = summary.get("highlights")
    if not isinstance(highlights, list) or not all(
        isinstance(item, str) and item.strip() for item in highlights
    ):
        errors.append("version.json: 'update_summary.highlights' must be a list of non-empty strings")


def main() -> int:
    errors: list[str] = []
    checked_count = 0

    for path in sorted(ROOT.rglob("*.json")):
        rel = path.relative_to(ROOT)
        if any(part in IGNORED_DIRS for part in rel.parts):
            continue

        checked_count += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: {exc}")

    validate_version_json(ROOT / "version.json", errors)

    if errors:
        print("Database validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Validation passed ({checked_count} JSON files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())