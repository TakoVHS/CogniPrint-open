"""Cortensor #5 Evidence Gate: OpenMinion orchestration over CogniPrint policy."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Literal

from cogniprint.evidence_policy import (
    ClaimKind,
    ClaimLevel,
    EvidenceContext,
    evaluate_claim,
)
from openminion import Agent, ProviderError, tool


Verdict = Literal["SUPPORTED", "CONTRADICTED", "INSUFFICIENT"]


@dataclass(frozen=True)
class GateResult:
    """Canonical deterministic result.

    The language model may explain this object, but it never owns or mutates
    the verdict itself.
    """

    verdict: Verdict
    evidence_class: str
    safe_statement: str
    limitations: tuple[str, ...]
    policy_version: str
    support_count: int
    contradiction_count: int

    def to_dict(self) -> dict[str, object]:
        return {
            "verdict": self.verdict,
            "evidence_class": self.evidence_class,
            "safe_statement": self.safe_statement,
            "limitations": list(self.limitations),
            "policy_version": self.policy_version,
            "support_count": self.support_count,
            "contradiction_count": self.contradiction_count,
        }


def evaluate_bundle(
    *,
    claim_kind: str,
    strength: int,
    minimum_evidence_met: bool,
    in_distribution: bool,
    calibrated: bool,
    attribution_enabled: bool,
    validated_external_attestation: bool,
    support: int,
    contradict: int,
) -> GateResult:
    """Evaluate an evidence bundle without using a language model.

    Unsupported claim classes always fail closed as INSUFFICIENT. For a claim
    that the CogniPrint policy does permit, an explicit contradiction majority
    downgrades the canonical verdict to CONTRADICTED.
    """

    if support < 0 or contradict < 0:
        raise ValueError("support and contradict counts must be non-negative")

    kind = ClaimKind(claim_kind)
    context = EvidenceContext(
        strength=ClaimLevel(strength),
        minimum_evidence_met=minimum_evidence_met,
        in_distribution=in_distribution,
        calibrated=calibrated,
        attribution_enabled=attribution_enabled,
        validated_external_attestation=validated_external_attestation,
    )
    decision = evaluate_claim(kind, context)

    if not decision.allowed:
        verdict: Verdict = "INSUFFICIENT"
    elif contradict > support:
        verdict = "CONTRADICTED"
    else:
        verdict = "SUPPORTED"

    return GateResult(
        verdict=verdict,
        evidence_class=decision.evidence_class.value,
        safe_statement=decision.safe_statement,
        limitations=tuple(item.value for item in decision.limitations),
        policy_version=decision.policy_version,
        support_count=support,
        contradiction_count=contradict,
    )


@tool(min_scope="READ_ONLY", idempotent=True)
def evidence_gate(
    claim_kind: str,
    strength: int,
    minimum_evidence_met: bool,
    in_distribution: bool,
    calibrated: bool,
    attribution_enabled: bool,
    validated_external_attestation: bool,
    support: int,
    contradict: int,
) -> str:
    """Return the deterministic CogniPrint evidence verdict as canonical JSON."""

    result = evaluate_bundle(
        claim_kind=claim_kind,
        strength=strength,
        minimum_evidence_met=minimum_evidence_met,
        in_distribution=in_distribution,
        calibrated=calibrated,
        attribution_enabled=attribution_enabled,
        validated_external_attestation=validated_external_attestation,
        support=support,
        contradict=contradict,
    )
    return json.dumps(result.to_dict(), sort_keys=True)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim-kind", choices=[item.value for item in ClaimKind], required=True)
    parser.add_argument("--strength", type=int, choices=[item.value for item in ClaimLevel], default=0)
    parser.add_argument("--minimum-evidence-met", action="store_true")
    parser.add_argument("--in-distribution", action="store_true")
    parser.add_argument("--calibrated", action="store_true")
    parser.add_argument("--attribution-enabled", action="store_true")
    parser.add_argument("--validated-external-attestation", action="store_true")
    parser.add_argument("--support", type=int, default=0)
    parser.add_argument("--contradict", type=int, default=0)
    parser.add_argument("--agent", default=None, help="Configured OpenMinion agent id")
    parser.add_argument("--session-id", default="cortensor5-evidence-gate")
    parser.add_argument(
        "--deterministic-only",
        action="store_true",
        help="Print the canonical verdict without calling a model provider.",
    )
    return parser


def main() -> int:
    args = _parser().parse_args()
    kwargs = {
        "claim_kind": args.claim_kind,
        "strength": args.strength,
        "minimum_evidence_met": args.minimum_evidence_met,
        "in_distribution": args.in_distribution,
        "calibrated": args.calibrated,
        "attribution_enabled": args.attribution_enabled,
        "validated_external_attestation": args.validated_external_attestation,
        "support": args.support,
        "contradict": args.contradict,
    }

    canonical = evaluate_bundle(**kwargs)
    canonical_json = json.dumps(canonical.to_dict(), sort_keys=True)

    if args.deterministic_only:
        print(json.dumps(canonical.to_dict(), indent=2, sort_keys=True))
        return 0

    prompt = (
        "Call evidence_gate with exactly the supplied input. Then explain the "
        "tool's safe_statement in at most three sentences. Do not invent a new "
        "verdict; the application prints the canonical verdict separately. Input: "
        + json.dumps(kwargs, sort_keys=True)
    )

    try:
        with Agent(
            agent_id=args.agent,
            instructions=(
                "You are an evidence-bounded review narrator. "
                "The evidence_gate tool is authoritative. Your role is explanation only. "
                "Never upgrade an INSUFFICIENT or CONTRADICTED result."
            ),
            tools=[evidence_gate],
            forced_tools=["evidence_gate"],
            session_id=args.session_id,
        ) as agent:
            result = agent.run(prompt)
    except ProviderError as exc:
        # Provider failure never fabricates or changes the deterministic verdict.
        print("CANONICAL_VERDICT=" + canonical_json)
        print(f"provider failed: {exc.code}: {exc.message}")
        return 1

    # Machine consumers should trust this line, not model prose.
    print("CANONICAL_VERDICT=" + canonical_json)
    print("MODEL_EXPLANATION=" + result.text)
    print(f"session={result.session_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
