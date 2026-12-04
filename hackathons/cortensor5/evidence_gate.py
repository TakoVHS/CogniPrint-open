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
    LimitationCode,
    evaluate_claim,
)
from openminion import Agent, ProviderError, tool


Verdict = Literal["SUPPORTED", "CONTRADICTED", "INSUFFICIENT"]


@dataclass(frozen=True)
class GateResult:
    verdict: Verdict
    evidence_class: str
    safe_statement: str
    limitations: tuple[str, ...]
    policy_version: str

    def to_dict(self) -> dict[str, object]:
        return {
            "verdict": self.verdict,
            "evidence_class": self.evidence_class,
            "safe_statement": self.safe_statement,
            "limitations": list(self.limitations),
            "policy_version": self.policy_version,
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
    """Evaluate a pre-supplied evidence bundle without using a language model.

    Contradiction is deliberately conservative: it only changes an otherwise
    admissible claim to CONTRADICTED when explicit contradictory items outnumber
    supporting items. Unsupported claim classes remain INSUFFICIENT rather than
    being mislabeled as contradicted.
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

    limitations = tuple(item.value for item in decision.limitations)
    if verdict == "CONTRADICTED" and "CONFLICTING_PROVENANCE" not in limitations:
        limitations = (*limitations, LimitationCode.CONFLICTING_PROVENANCE.value)

    return GateResult(
        verdict=verdict,
        evidence_class=decision.evidence_class.value,
        safe_statement=decision.safe_statement,
        limitations=limitations,
        policy_version=decision.policy_version,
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
    """Return the deterministic CogniPrint evidence verdict as JSON."""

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
        help="Print the deterministic verdict without calling a model provider.",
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

    deterministic = evaluate_bundle(**kwargs)
    if args.deterministic_only:
        print(json.dumps(deterministic.to_dict(), indent=2, sort_keys=True))
        return 0

    prompt = (
        "Evaluate this evidence state. You MUST call evidence_gate first and "
        "must not upgrade, soften, or replace its verdict. Explain the returned "
        "safe_statement in at most three sentences. Input: "
        + json.dumps(kwargs, sort_keys=True)
    )

    try:
        with Agent(
            agent_id=args.agent,
            instructions=(
                "You are an evidence-bounded review agent. "
                "The evidence_gate tool is authoritative. Never claim more than "
                "its JSON output permits. If the verdict is INSUFFICIENT, abstain."
            ),
            tools=[evidence_gate],
            forced_tools=["evidence_gate"],
            session_id=args.session_id,
        ) as agent:
            result = agent.run(prompt)
    except ProviderError as exc:
        print(f"provider failed: {exc.code}: {exc.message}")
        return 1

    print(result.text)
    print("DETERMINISTIC_VERDICT=" + json.dumps(deterministic.to_dict(), sort_keys=True))
    print(f"session={result.session_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
