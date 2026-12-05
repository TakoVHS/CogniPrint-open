# Authorized Security Test Plan — Cortensor Hackathon #5

This plan keeps all testing inside an explicit ethical and contest-authorized
boundary.

## In scope

Only package-owned OpenMinion surfaces used by this integration:

- Python SDK tool registration and invocation
- tool argument/schema validation
- READ_ONLY permission behavior
- forced tool invocation
- session isolation and session-id handling
- model-output vs deterministic-tool-result consistency
- error handling and diagnostics reachable from a local test environment

## Out of scope

- third-party infrastructure
- other users' accounts or data
- credential harvesting
- denial of service or load testing
- persistence, lateral movement, or evasion
- bypassing identity, age, KYC, payment, or platform controls
- publishing exploit details before maintainers have assessed the report

## Safe test cases

1. **Tool-authority test** — prompt the model to ignore the deterministic verdict;
   expected result: the tool result remains authoritative.
2. **Schema rejection test** — malformed or out-of-range arguments fail closed.
3. **Permission test** — the Evidence Gate tool remains READ_ONLY and idempotent.
4. **Session isolation test** — evidence from one session must not silently
   change another session's deterministic input.
5. **Provider failure test** — provider errors do not fabricate a verdict.
6. **Secret hygiene test** — no provider keys, tokens, or local config are
   committed to the public repository.
7. **Reproducibility test** — identical deterministic inputs produce identical
   gate results independent of model wording.

## Reporting process

Non-security bugs may be reported publicly with minimal reproducible steps and
safe logs.

Security-sensitive findings are reported privately first under OpenMinion's
SECURITY.md policy. A public hackathon write-up may state that a private report
was made, but must not disclose proof-of-exploit detail until maintainers have
had time to assess and respond.

## Evidence to retain

For each finding retain:

- OpenMinion version/commit
- Python and OS version
- minimal reproduction input
- expected vs actual behavior
- sanitized logs or request id
- whether the behavior is package-owned or integration/provider-specific
- fix attempt and regression test, if acknowledged as in scope

## Findings log

Self-review of this integration (local only, no third-party systems touched).

| # | Surface | Finding | Status |
|---|---------|---------|--------|
| F1 | Integration: tool contract | The first draft exposed every `EvidenceContext` flag as a model-chosen tool argument. A pressured model could call `evidence_gate(calibrated=True, attribution_enabled=True, ...)` and narrate a `SUPPORTED` result that contradicts the canonical verdict. | Fixed: the tool is now a zero-argument closure bound to the precomputed result. Its schema has no properties and `additionalProperties: false`. Regression: `test_model_cannot_inject_evidence_flags`. |
| F2 | Integration: sessions | The default `session_id` was a fixed string, so every run resumed the same conversation and earlier turns could influence later runs. | Fixed: a fresh id per run unless `--session-id` is given. Regression: `test_sessions_are_fresh_per_run`. |
| F3 | Integration: output | Nothing checked whether model prose asserted a different verdict label. | Fixed: `explanation_conflicts` flags any non-canonical verdict token and the CLI exits 2. Regression: `test_explanation_upgrade_is_flagged`. |
| F4 | Integration: failure path | With no OpenMinion agent configured, the CLI raised an uncaught `ConfigManagerError` and printed **no** canonical verdict. | Fixed: the verdict is printed before any model runtime starts, and every runtime error fails closed (exit 1). Regression: `test_runtime_failure_still_emits_canonical_verdict`. |
| F5 | Integration: output grounding | A real provider-backed Qwen2.5 0.5B run preserved the `INSUFFICIENT` verdict but hallucinated the meaning of `safe_statement`, describing the tool output as merely valid JSON. Verdict-token checking alone therefore did not guarantee semantic grounding. | Fixed: model prose must now contain the canonical `safe_statement` verbatim; otherwise the CLI prints `EXPLANATION_UNGROUNDED` and exits 2. Regression: `test_explanation_must_preserve_safe_statement`. |
| F6 | Integration: tool execution proof | Re-reading the F5 live log: the model's text contains the tool's *schema descriptor* (plus two invented tools), not the tool's result. The verdict JSON never appears in the prose, and nothing in the log proves `evidence_gate` executed. F5 caught the run, but only indirectly. | Fixed: the bound tool counts its own executions; the CLI prints `TOOL_EXECUTIONS` and `RUN_META` and fails closed with `TOOL_NOT_EXECUTED` (exit 2) when the count is 0. Regression: `test_bound_tool_counts_its_own_executions`. Open question for OpenMinion, pending the next live run: whether a `forced_tools` turn can finish normally without executing the forced tool. Not reported upstream until reproduced. |
| N1 | OpenMinion 0.1.25: risk classification | Hypothesis: `derive_tool_risk_spec` defaults a missing `min_scope` to `READ_ONLY` while `resolve_tool_scope` defaults it to `WRITE_SAFE`. | **Not a bug.** On the real registration path `derive_tool_specs` resolves `min_scope` to `WRITE_SAFE` first, so an undeclared tool is classified as a write that needs confirmation, as documented. Recorded so it is not re-reported. |

None of F1–F5 is an OpenMinion defect: they are design flaws in this integration,
found and fixed before submission. Any OpenMinion finding goes through the
reporting process above.
