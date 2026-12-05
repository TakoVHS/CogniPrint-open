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
| F5 | Integration: output grounding | Verdict-token checking alone does not prove the prose reflects the policy output: a model can avoid every verdict label and still say something the policy never said. The first live run (native Ollama, Qwen2.5 0.5B) showed this: the prose contained no verdict label at all and did not reflect the tool's result. F6 later showed the tool had not run in that run. | Fixed: model prose must now contain the canonical `safe_statement` verbatim; otherwise the CLI prints `EXPLANATION_UNGROUNDED` and exits 2. Regression: `test_explanation_must_preserve_safe_statement`. |
| F6 | Integration: tool execution proof | Re-reading the F5 live log: the model's text contained tool-schema material rather than evidence that `evidence_gate` ran. A new execution counter then reproduced `TOOL_EXECUTIONS=0`, `tool_calls_count=0`, and a completed OpenMinion turn on the native Ollama provider despite `forced_tools=["evidence_gate"]`. | Fixed on our side: the bound tool counts its own executions; the CLI prints `TOOL_EXECUTIONS` and `RUN_META` and fails closed with `TOOL_NOT_EXECUTED` (exit 2) when the count is 0. Regression: `test_bound_tool_counts_its_own_executions`. The provider behavior matches existing upstream issue `openminion/openminion#724` (maintainer investigation), so this is an independent reproduction, not a new vulnerability/bug claim and not a hackathon-bonus finding. Acceptance testing uses a provider path that can actually enforce required tool choice. |
| F7 | Integration: acceptance gate | Live run 47470389099 passed the gate although the model never narrated: OpenMinion's brain turn budget (`runtime.brain_turn_timeout_seconds`, default 300 s, separate from the SDK turn timeout) ran out, and its own text `Stopped: turn time limit reached (300s/300s) ...` came back as the reply with `run_state="completed"`. `EXPLANATION_UNGROUNDED` fired on that runtime text, so exit 2 counted as a rejected explanation. | Fixed: a budget-stop reply is classified as `MODEL_INCOMPLETE` (exit 1, gate fails); CI raises the brain budget to 1200 s. Regression: `test_runtime_budget_stop_is_not_an_explanation`. Whether `run_state="completed"` on a budget stop is intended OpenMinion behavior has not been checked upstream; not claimed. |
| N1 | OpenMinion 0.1.25: risk classification | Hypothesis: `derive_tool_risk_spec` defaults a missing `min_scope` to `READ_ONLY` while `resolve_tool_scope` defaults it to `WRITE_SAFE`. | **Not a bug.** On the real registration path `derive_tool_specs` resolves `min_scope` to `WRITE_SAFE` first, so an undeclared tool is classified as a write that needs confirmation, as documented. Recorded so it is not re-reported. |

F1–F7 are integration hardening findings. F6 additionally exposed an
independent reproduction of the already-known OpenMinion native-Ollama behavior
tracked in upstream issue #724; it is not claimed as original. Any genuinely
new OpenMinion finding goes through the reporting process above.
