#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml

EXPECTED_AUTHOR = "Roman Adriashkin"
EXPECTED_ORCID = "0009-0009-6337-1806"
EXPECTED_SOFTWARE_TITLE = "CogniPrint: Reproducible text statistics and evidence-bounded claims"
EXPECTED_PROJECT_NAME = "CogniPrint"
EXPECTED_PROJECT_URL = "https://cogniprint.org"
EXPECTED_REPOSITORY_URL = "https://github.com/TakoVHS/CogniPrint-open"
EXPECTED_CONTACT_EMAIL = "roman@cogniprint.org"
EXPECTED_AFFILIATION = "Independent Researcher"
EXPECTED_YEAR = "2026"


def normalize_author(value: str) -> str:
    text = " ".join((value or "").replace(",", " ").split()).strip()
    if text.casefold() in {"adriashkin roman", "roman adriashkin"}:
        return EXPECTED_AUTHOR
    return text


def normalize_orcid(value: str) -> str:
    text = (value or "").strip()
    match = re.search(r"(\d{4}-\d{4}-\d{4}-\d{4})", text)
    return match.group(1) if match else text


def extract_citation_metadata(path: Path) -> dict[str, str]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    author_data = (data.get("authors") or [{}])[0]
    author = normalize_author(
        author_data.get("name")
        or f"{author_data.get('given-names', '')} {author_data.get('family-names', '')}".strip()
    )
    return {
        "author": author,
        "orcid": normalize_orcid(author_data.get("orcid", "")),
        "title": data.get("title", ""),
        "project_url": data.get("url", ""),
        "repository_url": data.get("repository-code", ""),
        "affiliation": author_data.get("affiliation", ""),
        "version": str(data.get("version", "")),
        "year": str(data.get("date-released", "")).split("-")[0] if data.get("date-released") else "",
        "type": data.get("type", ""),
    }


def extract_codemeta(path: Path) -> dict[str, str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    author = (data.get("author") or [{}])[0]
    affiliation = author.get("affiliation") or {}
    return {
        "author": normalize_author(
            f"{author.get('givenName', '')} {author.get('familyName', '')}".strip()
        ),
        "orcid": normalize_orcid(author.get("@id", "")),
        "name": data.get("name", ""),
        "project_url": data.get("url", ""),
        "repository_url": data.get("codeRepository", ""),
        "email": author.get("email", ""),
        "affiliation": affiliation.get("name", "") if isinstance(affiliation, dict) else str(affiliation),
        "version": str(data.get("version", "")),
    }


def extract_pyproject(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")

    def first(pattern: str) -> str:
        match = re.search(pattern, text, flags=re.MULTILINE)
        return match.group(1).strip() if match else ""

    author_match = re.search(
        r'authors\s*=\s*\[\s*\{\s*name\s*=\s*"([^"]+)"\s*,\s*email\s*=\s*"([^"]+)"',
        text,
        flags=re.MULTILINE,
    )
    author = author_match.group(1) if author_match else ""
    email = author_match.group(2) if author_match else ""

    return {
        "author": normalize_author(author),
        "email": email,
        "name": first(r'^name\s*=\s*"([^"]+)"'),
        "repository_url": first(r'^Repository\s*=\s*"([^"]+)"'),
        "project_url": first(r'^Homepage\s*=\s*"([^"]+)"'),
        "version": first(r'^version\s*=\s*"([^"]+)"'),
    }


def collect_metadata(root: Path) -> dict[str, dict[str, str]]:
    return {
        "CITATION.cff": extract_citation_metadata(root / "CITATION.cff"),
        "codemeta.json": extract_codemeta(root / "codemeta.json"),
        "pyproject.toml": extract_pyproject(root / "pyproject.toml"),
    }


def validate_metadata(metadata: dict[str, dict[str, str]]) -> list[str]:
    errors: list[str] = []

    cff = metadata["CITATION.cff"]
    if cff["author"] != EXPECTED_AUTHOR:
        errors.append(f"CITATION.cff: author {cff['author']!r} != {EXPECTED_AUTHOR!r}")
    if cff["orcid"] != EXPECTED_ORCID:
        errors.append(f"CITATION.cff: ORCID {cff['orcid']!r} != {EXPECTED_ORCID!r}")
    if cff["title"] != EXPECTED_SOFTWARE_TITLE:
        errors.append(f"CITATION.cff: title {cff['title']!r} != canonical software title")
    if cff["project_url"] != EXPECTED_PROJECT_URL:
        errors.append("CITATION.cff: homepage mismatch")
    if cff["repository_url"] != EXPECTED_REPOSITORY_URL:
        errors.append("CITATION.cff: repository mismatch")
    if cff["affiliation"] != EXPECTED_AFFILIATION:
        errors.append("CITATION.cff: affiliation mismatch")
    if cff["type"] != "software":
        errors.append("CITATION.cff: type must be software")
    if cff["year"] != EXPECTED_YEAR:
        errors.append("CITATION.cff: release year mismatch")

    cm = metadata["codemeta.json"]
    if cm["author"] != EXPECTED_AUTHOR:
        errors.append("codemeta.json: author mismatch")
    if cm["orcid"] != EXPECTED_ORCID:
        errors.append("codemeta.json: ORCID mismatch")
    if cm["name"] != EXPECTED_PROJECT_NAME:
        errors.append("codemeta.json: project name mismatch")
    if cm["project_url"] != EXPECTED_PROJECT_URL:
        errors.append("codemeta.json: homepage mismatch")
    if cm["repository_url"] != EXPECTED_REPOSITORY_URL:
        errors.append("codemeta.json: repository mismatch")
    if cm["email"] != EXPECTED_CONTACT_EMAIL:
        errors.append("codemeta.json: contact email mismatch")
    if cm["affiliation"] != EXPECTED_AFFILIATION:
        errors.append("codemeta.json: affiliation mismatch")

    pp = metadata["pyproject.toml"]
    if pp["author"] != EXPECTED_AUTHOR:
        errors.append("pyproject.toml: author mismatch")
    if pp["email"] != EXPECTED_CONTACT_EMAIL:
        errors.append("pyproject.toml: email mismatch")
    if pp["project_url"] != EXPECTED_PROJECT_URL:
        errors.append("pyproject.toml: homepage mismatch")
    if pp["repository_url"] != EXPECTED_REPOSITORY_URL:
        errors.append("pyproject.toml: repository mismatch")

    versions = {cff["version"], cm["version"], pp["version"]}
    if len(versions) != 1:
        errors.append(f"version mismatch across metadata: {sorted(versions)}")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    metadata = collect_metadata(root)
    errors = validate_metadata(metadata)
    if errors:
        print("Metadata consistency check failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Metadata consistency check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
