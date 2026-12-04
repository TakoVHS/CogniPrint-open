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
