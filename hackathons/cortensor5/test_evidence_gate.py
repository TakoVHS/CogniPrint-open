"""Deterministic tests for the Cortensor #5 Evidence Gate adapter."""

from __future__ import annotations

import importlib.util
import pathlib
import sys
import unittest


MODULE_PATH = pathlib.Path(__file__).with_name("evidence_gate.py")
SPEC = importlib.util.spec_from_file_location("cortensor5_evidence_gate", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
# dataclasses and some runtime libraries resolve the importing module through
# sys.modules while the class body executes.
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)
evaluate_bundle = MODULE.evaluate_bundle


class EvidenceGateTests(unittest.TestCase):
    def test_supported_similarity(self) -> None:
        result = evaluate_bundle(
            claim_kind="similarity",
            strength=1,
            minimum_evidence_met=True,
            in_distribution=False,
            calibrated=False,
            attribution_enabled=False,
            validated_external_attestation=False,
            support=3,
            contradict=0,
        )
        self.assertEqual(result.verdict, "SUPPORTED")
        self.assertEqual(result.evidence_class, "OBSERVED")

    def test_contradiction_downgrades_otherwise_admissible_claim(self) -> None:
        result = evaluate_bundle(
            claim_kind="similarity",
            strength=1,
            minimum_evidence_met=True,
            in_distribution=False,
            calibrated=False,
            attribution_enabled=False,
            validated_external_attestation=False,
            support=1,
            contradict=2,
        )
        self.assertEqual(result.verdict, "CONTRADICTED")
        self.assertEqual(result.support_count, 1)
        self.assertEqual(result.contradiction_count, 2)

    def test_model_family_fails_closed_without_calibration_and_enablement(self) -> None:
        result = evaluate_bundle(
            claim_kind="model_family",
            strength=2,
            minimum_evidence_met=True,
            in_distribution=True,
            calibrated=False,
            attribution_enabled=False,
            validated_external_attestation=False,
            support=10,
            contradict=0,
        )
        self.assertEqual(result.verdict, "INSUFFICIENT")
        self.assertIn("UNCALIBRATED_SCORE", result.limitations)
        self.assertIn("DESCRIPTIVE_ONLY", result.limitations)

    def test_high_stakes_authorship_is_not_inferred(self) -> None:
        result = evaluate_bundle(
            claim_kind="authorship",
            strength=3,
            minimum_evidence_met=True,
            in_distribution=True,
            calibrated=True,
            attribution_enabled=True,
            validated_external_attestation=False,
            support=100,
            contradict=0,
        )
        self.assertEqual(result.verdict, "INSUFFICIENT")
        self.assertIn("UNSUPPORTED_CLAIM", result.limitations)

    def test_negative_counts_rejected(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_bundle(
                claim_kind="similarity",
                strength=1,
                minimum_evidence_met=True,
                in_distribution=False,
                calibrated=False,
                attribution_enabled=False,
                validated_external_attestation=False,
                support=-1,
                contradict=0,
            )


if __name__ == "__main__":
    unittest.main()
