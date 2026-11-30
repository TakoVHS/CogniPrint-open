"""Outcome-blind family-panel and role builder for candidate replication v0.2.

Input is metadata only: exact family ids, a frozen lineage/overlap annotation,
and source-group ids. No raw text, detector scores, outcome statistics, or
performance-derived family decisions are read.

The candidate matched geometry requires:
- one human source class;
- six machine families absent from the RAID development machine set;
- at least 3,000 source groups common to all seven selected classes after any
  predeclared exposure quarantine;
- exact roles 1,536 train / 864 certificate / 600 test.

Optional input key `quarantined_source_group_sha256` contains SHA-256 hashes of
source-group identifiers that must be excluded before common-set selection.

This is candidate infrastructure only and is not active until human review and
Research Lock.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROLE_COUNTS = {
    "train": 1536,
    "certificate": 864,
    "test": 600,
}


def key(seed: str, namespace: str, value: str) -> str:
    return hashlib.sha256(
        f"{seed}\x1f{namespace}\x1f{value}".encode("utf-8")
    ).hexdigest()


def load_metadata(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("metadata must be a JSON object")
    if not isinstance(payload.get("families"), list):
        raise ValueError("metadata must contain families[]")
    return payload


def build_panel(payload: dict[str, Any], seed: str) -> dict[str, Any]:
    families = payload["families"]
    quarantine = {
        str(value).strip().lower()
        for value in payload.get("quarantined_source_group_sha256", [])
        if str(value).strip()
    }
    for value in quarantine:
        if len(value) != 64 or any(ch not in "0123456789abcdef" for ch in value):
            raise ValueError("invalid quarantined source-group SHA-256")

    humans = []
    machines = []
    for item in families:
        source_type = item.get("source_type")
        if source_type not in {"human", "machine"}:
            raise ValueError("family source_type must be human or machine")

        family_id = str(item.get("family_id") or "").strip()
        if not family_id:
            raise ValueError("family is missing exact family_id")

        lineage_family = str(item.get("lineage_family") or "").strip()
        if not lineage_family:
            raise ValueError(f"{family_id}: lineage_family must be frozen")

        overlap = item.get("development_overlap")
        if not isinstance(overlap, bool):
            raise ValueError(
                f"{family_id}: development_overlap must be an explicit boolean"
            )

        if source_type == "human":
            if overlap:
                raise ValueError("human class cannot be marked development_overlap")
            humans.append(item)
            continue

        if overlap:
            continue
        machines.append(item)

    if len(humans) != 1:
        raise ValueError("candidate geometry requires exactly one human class")

    by_lineage: dict[str, list[dict[str, Any]]] = {}
    for item in machines:
        by_lineage.setdefault(str(item["lineage_family"]).strip(), []).append(item)

    if len(by_lineage) < 6:
        raise ValueError(
            "fewer than six distinct eligible non-overlap machine lineages"
        )

    representatives: list[dict[str, Any]] = []
    for lineage, candidates in by_lineage.items():
        representative = min(
            candidates,
            key=lambda item: key(seed, "exact-family", str(item["family_id"])),
        )
        representatives.append(representative)

    representatives = sorted(
        representatives,
        key=lambda item: key(seed, "lineage", str(item["lineage_family"])),
    )
    selected = [humans[0], *representatives[:6]]

    group_sets: list[set[str]] = []
    for item in selected:
        groups = {
            str(value).strip()
            for value in item.get("source_group_ids", [])
            if str(value).strip()
            and hashlib.sha256(str(value).strip().encode("utf-8")).hexdigest()
            not in quarantine
        }
        if len(groups) < 3000:
            raise ValueError(
                f"{item['family_id']}: fewer than 3000 source groups"
            )
        group_sets.append(groups)

    common = set.intersection(*group_sets)
    if len(common) < 3000:
        raise ValueError(
            f"only {len(common)} source groups are common to all selected classes"
        )

    selected_groups = sorted(
        common,
        key=lambda value: key(seed, "group", value),
    )[:3000]

    ordered_for_roles = sorted(
        selected_groups,
        key=lambda value: key(seed, "role", value),
    )
    roles: dict[str, str] = {}
    cursor = 0
    for role in ("train", "certificate", "test"):
        count = ROLE_COUNTS[role]
        for group in ordered_for_roles[cursor : cursor + count]:
            roles[group] = role
        cursor += count

    assert cursor == 3000
    assert len(roles) == 3000

    return {
        "schema": "known-membership-panel-selection-v0.1",
        "selection_seed": seed,
        "family_panel": [
            {
                key_: item.get(key_)
                for key_ in (
                    "family_id",
                    "source_type",
                    "provider",
                    "model_name",
                    "model_version",
                    "lineage_family",
                    "development_overlap",
                    "documentation_source",
                )
            }
            for item in selected
        ],
        "common_source_groups": selected_groups,
        "roles": roles,
        "role_counts": dict(ROLE_COUNTS),
        "quarantined_source_group_sha256": sorted(quarantine),
        "selection_rule": (
            "exclude predeclared source-group SHA-256 quarantine; "
            "exclude machine classes with frozen development_overlap=true; "
            "choose one deterministic exact class per lineage; choose first six "
            "distinct eligible lineages by sha256(seed, lineage); first 3000 "
            "common source groups"
        ),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--seed", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)

    result = build_panel(load_metadata(args.metadata), args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
