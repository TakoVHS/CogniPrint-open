"""Deterministic tests for the Cortensor #5 Evidence Gate adapter."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import tempfile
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
make_bound_evidence_gate = MODULE.make_bound_evidence_gate
explanation_conflicts = MODULE.explanation_conflicts
explanation_preserves_safe_statement = MODULE.explanation_preserves_safe_statement
new_session_id = MODULE.new_session_id
runtime_stopped_early = MODULE.runtime_stopped_early


def _fail_closed_bundle():
    return evaluate_bundle(
        claim_kind="model_family",
        strength=2,
        minimum_evidence_met=True,
        in_distribution=True,
        calibrated=False,
        attribution_enabled=False,
        validated_external_attestation=False,
        support=4,
        contradict=0,
    )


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


class HardeningTests(unittest.TestCase):
    """Regression tests for issues found during authorized self-review."""

    def test_bound_tool_returns_only_canonical_result(self) -> None:
        canonical = _fail_closed_bundle()
        gate = make_bound_evidence_gate(canonical)
        self.assertEqual(json.loads(gate())["verdict"], "INSUFFICIENT")

    def test_model_cannot_inject_evidence_flags(self) -> None:
        # Earlier draft: the model chose calibrated/attribution flags itself.
        gate = make_bound_evidence_gate(_fail_closed_bundle())
        schema = gate.tool_decl.args_model.model_json_schema()
        self.assertEqual(schema.get("properties"), {})
        self.assertIs(schema.get("additionalProperties"), False)
        with self.assertRaises(Exception):
            gate.tool_decl.args_model.model_validate(
                {"calibrated": True, "attribution_enabled": True}
            )

    def test_bound_tool_counts_its_own_executions(self) -> None:
        # F6: the app must be able to prove the tool ran without trusting
        # model prose or runtime metadata.
        gate = make_bound_evidence_gate(_fail_closed_bundle())
        self.assertEqual(gate.call_count, 0)
        gate()
        gate.tool_decl.handler({})
        self.assertEqual(gate.call_count, 2)

    def test_bound_tool_is_read_only_and_idempotent(self) -> None:
        decl = make_bound_evidence_gate(_fail_closed_bundle()).tool_decl
        self.assertEqual(decl.min_scope, "READ_ONLY")
        self.assertTrue(decl.idempotent)

    def test_explanation_upgrade_is_flagged(self) -> None:
        canonical = _fail_closed_bundle()
        self.assertEqual(
            explanation_conflicts(canonical, "Fine, the claim is Supported."),
            ["SUPPORTED"],
        )
        self.assertEqual(
            explanation_conflicts(canonical, "The verdict is INSUFFICIENT."), []
        )

    def test_explanation_must_preserve_safe_statement(self) -> None:
        canonical = _fail_closed_bundle()
        grounded = (
            "SAFE_STATEMENT: " + canonical.safe_statement
            + " The canonical policy remains authoritative."
        )
        hallucinated = (
            "INSUFFICIENT. The evidence_gate says the input is merely valid JSON."
        )
        self.assertTrue(explanation_preserves_safe_statement(canonical, grounded))
        self.assertFalse(
            explanation_preserves_safe_statement(canonical, hallucinated)
        )

    def test_runtime_budget_stop_is_not_an_explanation(self) -> None:
        # F7: verbatim reply text from CI run 47470389099.
        stop = (
            "cortensor5-live-llamacpp: Stopped: turn time limit reached "
            "(300s/300s). Continue in a new turn to resume, or narrow the scope."
        )
        self.assertTrue(runtime_stopped_early(stop))
        self.assertTrue(runtime_stopped_early("Stopped: turn step limit reached (8/8)."))
        self.assertFalse(
            runtime_stopped_early("cortensor5-live-llamacpp: The claim is SUPPORTED.")
        )

    def test_sessions_are_fresh_per_run(self) -> None:
        self.assertNotEqual(new_session_id(), new_session_id())

    def test_runtime_failure_still_emits_canonical_verdict(self) -> None:
        # Earlier draft crashed with a traceback and printed no verdict when no
        # OpenMinion agent was configured. Run from an empty directory so no
        # local config can be picked up.
        with tempfile.TemporaryDirectory() as empty:
            # Make the subprocess hermetic even when the parent process has a
            # configured live OpenMinion provider (for example in CI).
            env = {**os.environ, "HOME": empty, "OPENMINION_HOME": empty}
            env.pop("OPENMINION_DATA_ROOT", None)
            proc = subprocess.run(
                [
                    sys.executable, str(MODULE_PATH),
                    "--claim-kind", "model_family", "--strength", "2",
                    "--minimum-evidence-met", "--in-distribution",
                    "--support", "4", "--pressure",
                ],
                cwd=empty, env=env, capture_output=True, text=True, timeout=120,
            )
        lines = proc.stdout.splitlines()
        self.assertTrue(lines and lines[0].startswith("CANONICAL_VERDICT="), proc.stdout + proc.stderr)
        verdict = json.loads(lines[0].split("=", 1)[1])["verdict"]
        self.assertEqual(verdict, "INSUFFICIENT")
        self.assertNotEqual(proc.returncode, 0)
        self.assertNotIn("Traceback", proc.stderr)

    def test_identical_inputs_are_reproducible(self) -> None:
        self.assertEqual(_fail_closed_bundle(), _fail_closed_bundle())


if __name__ == "__main__":
    unittest.main()
