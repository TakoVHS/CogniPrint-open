"""Synthetic tests for candidate preregistration support infrastructure."""

from __future__ import annotations

import importlib.util
import json
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(name: str, relative: str):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


panel = load_module("kmpanel", "scripts/build_known_membership_panel.py")
contamination = load_module(
    "kmcontam", "scripts/audit_known_membership_contamination.py"
)
envlock = load_module(
    "kmenv", "scripts/build_known_membership_environment_lock.py"
)


def family(
    family_id: str,
    source_type: str,
    groups: list[str],
    *,
    lineage_family: str | None = None,
    development_overlap: bool = False,
):
    return {
        "family_id": family_id,
        "source_type": source_type,
        "provider": None,
        "model_name": family_id,
        "model_version": "v1",
        "lineage_family": lineage_family or family_id,
        "development_overlap": development_overlap,
        "documentation_source": "synthetic-test",
        "source_group_ids": groups,
    }


class PanelBuilderTests(unittest.TestCase):
    def test_panel_is_deterministic_and_exact_geometry(self) -> None:
        groups = [f"g{i:04d}" for i in range(3200)]
        payload = {
            "families": [
                family("human", "human", groups),
                *[
                    family(f"new-{i}", "machine", groups)
                    for i in range(9)
                ],
            ]
        }
        a = panel.build_panel(payload, "public-seed")
        b = panel.build_panel(payload, "public-seed")
        self.assertEqual(a, b)
        self.assertEqual(len(a["family_panel"]), 7)
        self.assertEqual(len(a["common_source_groups"]), 3000)
        self.assertEqual(a["role_counts"], {
            "train": 1536,
            "certificate": 864,
            "test": 600,
        })
        self.assertEqual(
            {role: list(a["roles"].values()).count(role)
             for role in panel.ROLE_COUNTS},
            a["role_counts"],
        )

    def test_quarantined_source_group_is_excluded_before_selection(self) -> None:
        groups = [f"g{i:04d}" for i in range(3201)]
        exposed = "g0000"
        exposed_hash = __import__("hashlib").sha256(exposed.encode("utf-8")).hexdigest()
        payload = {
            "quarantined_source_group_sha256": [exposed_hash],
            "families": [
                family("human", "human", groups),
                *[
                    family(f"new-{i}", "machine", groups)
                    for i in range(6)
                ],
            ],
        }
        result = panel.build_panel(payload, "public-seed")
        self.assertNotIn(exposed, result["common_source_groups"])
        self.assertNotIn(exposed, result["roles"])
        self.assertEqual(
            result["quarantined_source_group_sha256"],
            [exposed_hash],
        )
        self.assertEqual(len(result["common_source_groups"]), 3000)

    def test_exact_model_with_development_lineage_overlap_is_ineligible(self) -> None:
        groups = [f"g{i:04d}" for i in range(3100)]
        payload = {
            "families": [
                family("human", "human", groups),
                family(
                    "meta-llama/Meta-Llama-3-8B-Instruct",
                    "machine",
                    groups,
                    lineage_family="llama",
                    development_overlap=True,
                ),
                *[
                    family(f"new-{i}", "machine", groups)
                    for i in range(5)
                ],
            ]
        }
        with self.assertRaises(ValueError):
            panel.build_panel(payload, "seed")

    def test_missing_overlap_classification_fails_closed(self) -> None:
        groups = [f"g{i:04d}" for i in range(3100)]
        ambiguous = family("ambiguous-model", "machine", groups)
        del ambiguous["development_overlap"]
        payload = {
            "families": [
                family("human", "human", groups),
                ambiguous,
                *[
                    family(f"new-{i}", "machine", groups)
                    for i in range(6)
                ],
            ]
        }
        with self.assertRaises(ValueError):
            panel.build_panel(payload, "seed")

    def test_multiple_exact_models_do_not_inflate_lineage_count(self) -> None:
        groups = [f"g{i:04d}" for i in range(3100)]
        payload = {
            "families": [
                family("human", "human", groups),
                *[
                    family(f"unique-{i}", "machine", groups)
                    for i in range(4)
                ],
                family(
                    "flan-t5-small",
                    "machine",
                    groups,
                    lineage_family="flan-t5",
                ),
                family(
                    "flan-t5-large",
                    "machine",
                    groups,
                    lineage_family="flan-t5",
                ),
                family(
                    "flan-t5-xxl",
                    "machine",
                    groups,
                    lineage_family="flan-t5",
                ),
            ]
        }
        with self.assertRaises(ValueError):
            panel.build_panel(payload, "seed")

    def test_common_group_requirement_is_fail_closed(self) -> None:
        base = [f"g{i:04d}" for i in range(3100)]
        shifted = [f"x{i:04d}" for i in range(3100)]
        payload = {
            "families": [
                family("human", "human", base),
                family("new-0", "machine", shifted),
                *[
                    family(f"new-{i}", "machine", base)
                    for i in range(1, 6)
                ],
            ]
        }
        with self.assertRaises(ValueError):
            panel.build_panel(payload, "seed")


class ContaminationAuditTests(unittest.TestCase):
    def test_hash_only_overlap_detection(self) -> None:
        dev = {
            "family_panel": [
                {
                    "family_id": "old-a-v1",
                    "source_type": "machine",
                    "lineage_family": "old-a",
                }
            ],
            "records": [
                {
                    "content_sha256": "a" * 64,
                    "prompt_sha256": "b" * 64,
                    "source_id": "source-1",
                }
            ],
        }
        confirm = {
            "family_panel": [
                {
                    "family_id": "new-a-v1",
                    "source_type": "machine",
                    "lineage_family": "new-a",
                }
            ],
            "records": [
                {
                    "content_sha256": "a" * 64,
                    "prompt_sha256": "c" * 64,
                    "source_id": "source-2",
                }
            ],
        }
        result = contamination.audit(dev, confirm)
        self.assertEqual(result["overlaps"]["content_sha256"]["count"], 1)
        self.assertFalse(result["exact_content_overlap_pass"])
        self.assertTrue(result["machine_family_disjoint_pass"])
        encoded = json.dumps(result)
        self.assertNotIn("source-1", encoded)
        self.assertNotIn("source-2", encoded)

    def test_lineage_overlap_detects_different_exact_model_ids(self) -> None:
        dev = {
            "family_panel": [
                {
                    "family_id": "llama-old-checkpoint",
                    "source_type": "machine",
                    "lineage_family": "llama",
                }
            ],
            "records": [],
        }
        confirm = {
            "family_panel": [
                {
                    "family_id": "meta-llama/Meta-Llama-3-8B-Instruct",
                    "source_type": "machine",
                    "lineage_family": "llama",
                }
            ],
            "records": [],
        }
        result = contamination.audit(dev, confirm)
        self.assertEqual(result["machine_lineage_overlap"]["count"], 1)
        self.assertFalse(result["machine_family_disjoint_pass"])


class EnvironmentLockTests(unittest.TestCase):
    def test_lock_contains_hashes_and_scientific_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "x.txt"
            path.write_text("fixture\n", encoding="utf-8")
            result = envlock.build([path])
            self.assertEqual(
                result["schema"], "known-membership-environment-lock-v0.1"
            )
            self.assertEqual(len(result["files"][path.as_posix()]), 64)
            self.assertEqual(
                result["scientific_config"]["matched_geometry"]["certificate"],
                864,
            )
            self.assertIn("scikit-learn", result["packages"])


class ResearchLockTemplateTests(unittest.TestCase):
    def test_candidate_lock_is_fail_closed(self) -> None:
        path = ROOT / "paper" / "known-membership-research-lock-v0.2-candidate.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(payload["status"], "NOT_FROZEN")
        self.assertEqual(payload["human_review_gate"], "0/1")
        self.assertFalse(payload["confirmatory_data_accessed"])
        self.assertIsNone(payload["confirmatory_corpus_selected"])
        self.assertTrue(payload["candidate_corpus_preview_exposure_occurred"])
        self.assertEqual(
            len(payload["candidate_corpus_preview_exposure"]["exposed_source_group_sha256"]),
            2,
        )
        self.assertTrue(payload["required_before_freeze"])
        self.assertTrue(
            all(
                value is False
                for value in payload["required_before_freeze"].values()
            )
        )
        geometry = payload["candidate_geometry"]
        self.assertEqual(
            geometry["train"] + geometry["certificate"] + geometry["test"],
            geometry["per_family_total"],
        )
        self.assertEqual(
            geometry["certificate"] + geometry["test"],
            geometry["evaluation_frame"],
        )
        self.assertEqual(
            geometry["nonzero_thresholds"]
            * geometry["source_classes"],
            geometry["bounds_per_fold"],
        )


if __name__ == "__main__":
    unittest.main()
