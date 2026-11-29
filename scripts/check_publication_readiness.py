#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml


CANONICAL_NAME = "Roman Adriashkin"
CANONICAL_ORCID = "0009-0009-6337-1806"
CANONICAL_AFFILIATION = "Independent Researcher"
CANONICAL_EMAIL = "roman@cogniprint.org"
CANONICAL_REPO = "https://github.com/TakoVHS/CogniPrint-open"
CANONICAL_HOME = "https://cogniprint.org"


def valid_orcid_checksum(orcid: str) -> bool:
    digits = orcid.replace("-", "")
    if not re.fullmatch(r"\d{15}[\dX]", digits):
        return False
    total = 0
    for ch in digits[:15]:
        total = (total + int(ch)) * 2
    remainder = total % 11
    result = (12 - remainder) % 11
    check = "X" if result == 10 else str(result)
    return digits[-1] == check


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(root: Path) -> list[str]:
    errors: list[str] = []

    cff = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    cm = load_json(root / "codemeta.json")
    state = load_json(root / "docs/publication-readiness-status.json")

    cff_author = (cff.get("authors") or [{}])[0]
    cff_name = (
        f"{cff_author.get('given-names', '')} "
        f"{cff_author.get('family-names', '')}"
    ).strip()
    if cff_name != CANONICAL_NAME:
        errors.append("CITATION.cff canonical name mismatch")
    if cff_author.get("affiliation") != CANONICAL_AFFILIATION:
        errors.append("CITATION.cff affiliation mismatch")
    if CANONICAL_ORCID not in cff_author.get("orcid", ""):
        errors.append("CITATION.cff ORCID mismatch")
    if cff.get("repository-code") != CANONICAL_REPO:
        errors.append("CITATION.cff repository mismatch")
    if cff.get("url") != CANONICAL_HOME:
        errors.append("CITATION.cff homepage mismatch")

    if not valid_orcid_checksum(CANONICAL_ORCID):
        errors.append("canonical ORCID checksum is invalid")

    cm_author = (cm.get("author") or [{}])[0]
    cm_name = f"{cm_author.get('givenName','')} {cm_author.get('familyName','')}".strip()
    if cm_name != CANONICAL_NAME:
        errors.append("CodeMeta canonical name mismatch")
    if cm_author.get("email") != CANONICAL_EMAIL:
        errors.append("CodeMeta contact email mismatch")
    if cm.get("codeRepository") != CANONICAL_REPO:
        errors.append("CodeMeta repository mismatch")
    if cm.get("url") != CANONICAL_HOME:
        errors.append("CodeMeta homepage mismatch")

    identity = state["canonical_identity"]
    expected_identity = {
        "published_name": CANONICAL_NAME,
        "orcid": CANONICAL_ORCID,
        "affiliation": CANONICAL_AFFILIATION,
        "contact_email": CANONICAL_EMAIL,
        "homepage": CANONICAL_HOME,
        "repository": CANONICAL_REPO,
    }
    if identity != expected_identity:
        errors.append("publication-readiness canonical identity drift")

    website = state["external_accounts"].get("website_domain") or {}
    if website.get("dns_state") != "OWNER_ACTION_REQUIRED":
        errors.append(
            "website_domain.dns_state must remain OWNER_ACTION_REQUIRED "
            "until live DNS cutover and HTTP verification are complete"
        )
    if website.get("vercel_state") != "READY":
        errors.append("website_domain verified Vercel production must be READY")
    if not (root / "docs/cogniprint-domain-cutover.md").is_file():
        errors.append("missing cogniprint.org DNS cutover/rollback plan")

    gates = state["scientific_gates"]
    required_fail_closed = {
        "human_methodological_review": "0/1",
        "confirmatory_data_accessed": False,
        "research_lock": "NOT_FROZEN",
        "tmlr_submission": "CLOSED",
        "arxiv_submission": "CLOSED",
        "merge": "BLOCKED",
    }
    for key, expected in required_fail_closed.items():
        if gates.get(key) != expected:
            errors.append(
                f"publication readiness gate {key}={gates.get(key)!r}; "
                f"expected {expected!r}"
            )

    required_files = [
        "docs/publication-roadmap.md",
        "docs/research-identity-and-publication-infrastructure.md",
        "docs/zenodo-software-preservation-plan.md",
        "docs/cogniprint-domain-cutover.md",
        "paper/osf-secondary-data-registration-draft.md",
        "paper/tmlr-submission-manifest.md",
        "paper/arxiv-submission-manifest.md",
        "paper/credit-contribution-statement.md",
        "paper/llm-assistance-disclosure.md",
    ]
    for relative in required_files:
        if not (root / relative).is_file():
            errors.append(f"missing publication infrastructure file: {relative}")

    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors = check(root)
    if errors:
        print("Publication readiness check failed:")
        for item in errors:
            print(f"- {item}")
        return 1
    print(
        "Publication infrastructure is internally consistent. "
        "Scientific submission gates remain intentionally closed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
