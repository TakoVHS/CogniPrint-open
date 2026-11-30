"""Hash-only overlap audit for development and confirmatory manifests.

The script never reads raw text.  It compares identifiers/hashes supplied by a
custodian or adapter and emits only aggregate overlap counts plus hashed ids.
It is candidate pre-freeze infrastructure and does not authorize confirmatory
data access by the researcher.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


def load(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("records"), list):
        raise ValueError(f"{path}: expected object with records[]")
    return payload


def _values(records: list[dict[str, Any]], key: str) -> set[str]:
    return {
        str(row[key]).strip()
        for row in records
        if row.get(key) not in (None, "")
    }


def _redact(values: set[str]) -> list[str]:
    return sorted(
        hashlib.sha256(value.encode("utf-8")).hexdigest()
        for value in values
    )


def audit(dev: dict[str, Any], confirm: dict[str, Any]) -> dict[str, Any]:
    dev_records = dev["records"]
    con_records = confirm["records"]
    fields = ("content_sha256", "prompt_sha256", "source_id")
    overlaps: dict[str, Any] = {}
    for field in fields:
        shared = _values(dev_records, field) & _values(con_records, field)
        overlaps[field] = {
            "count": len(shared),
            "redacted_ids_sha256": _redact(shared),
        }

    def machine_lineages(payload: dict[str, Any], label: str) -> set[str]:
        values: set[str] = set()
        for family in payload.get("family_panel", []):
            if family.get("source_type") != "machine":
                continue
            lineage = str(family.get("lineage_family") or "").strip()
            if not lineage:
                raise ValueError(
                    f"{label}: machine family is missing frozen lineage_family"
                )
            values.add(lineage)
        return values

    dev_machine_lineages = machine_lineages(dev, "development manifest")
    con_machine_lineages = machine_lineages(confirm, "confirmatory manifest")
    shared_lineage = dev_machine_lineages & con_machine_lineages

    return {
        "schema": "known-membership-contamination-audit-v0.1",
        "raw_text_read": False,
        "development_records": len(dev_records),
        "confirmatory_records": len(con_records),
        "overlaps": overlaps,
        "machine_lineage_overlap": {
            "count": len(shared_lineage),
            "redacted_ids_sha256": _redact(shared_lineage),
        },
        "exact_content_overlap_pass": overlaps["content_sha256"]["count"] == 0,
        "machine_family_disjoint_pass": len(shared_lineage) == 0,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--development-manifest", type=Path, required=True)
    parser.add_argument("--confirmatory-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fail-on-content-overlap", action="store_true")
    parser.add_argument("--fail-on-family-overlap", action="store_true")
    args = parser.parse_args(argv)

    result = audit(load(args.development_manifest), load(args.confirmatory_manifest))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True))

    if args.fail_on_content_overlap and not result["exact_content_overlap_pass"]:
        return 2
    if args.fail_on_family_overlap and not result["machine_family_disjoint_pass"]:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
