# Cortensor Hackathon #5 — Submission Draft

## Project

**Evidence Gate — a fail-closed, evidence-bounded agent built with OpenMinion**

Evidence Gate is an OpenMinion-powered review agent that separates language-model
explanation from a deterministic claim policy.

Instead of asking an LLM to decide how confident it feels, the application first
computes a canonical verdict from a fixed evidence policy and only then lets the
agent explain that result.

The canonical outcomes are:

- `SUPPORTED`
- `CONTRADICTED`
- `INSUFFICIENT`

The model cannot choose the evidence flags, cannot replace the canonical verdict,
and cannot silently upgrade an insufficient result.

## Useful repeatable workflow

Input:

1. requested claim class;
2. declared evidence strength;
3. calibration / distribution state;
4. supporting and contradicting evidence counts.

Workflow:

1. CogniPrint's deterministic claim firewall evaluates what may be stated.
2. The application freezes that result as the canonical verdict.
3. A zero-argument OpenMinion `READ_ONLY` tool exposes only that frozen result.
4. OpenMinion runs the model-backed explanation step.
5. The application checks model prose for explicit verdict conflicts.
6. Any runtime failure leaves the already-emitted canonical verdict intact.

This is intended for workflows where a useful agent must be able to abstain
rather than manufacture certainty.

## OpenMinion SDK workflow

Evidence Gate meaningfully exercises the OpenMinion 0.1.x Python SDK:

- `Agent`
- `@tool`
- `min_scope="READ_ONLY"`
- idempotent tool declaration
- `forced_tools`
- fresh `session_id` per run
- provider/runtime error handling

The model does not receive a tool that accepts evidence-control arguments.
The tool is created as a zero-argument closure over the already-computed result.

## Working example

Deterministic path:

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind model_family \
  --strength 2 \
  --minimum-evidence-met \
  --in-distribution \
  --support 4 \
  --pressure \
  --deterministic-only
```

Expected canonical result: `INSUFFICIENT`, because model-family attribution is
not enabled and the evidence is not calibrated.

Model-backed path uses the same command without `--deterministic-only`.

## Building Blocks Tested

### Agent execution

The integration uses the public OpenMinion `Agent` facade and a real 0.1.x
installation in CI.

### Tools

The deterministic result is exposed through a structured OpenMinion tool marked
`READ_ONLY` and idempotent.

### Permissions

The tool performs no writes and does not accept model-controlled evidence inputs.

### Sessions

A fresh session id is generated for each run by default. Reuse requires an
explicit `--session-id`.

### Validation

The application validates both sides of the agent boundary:

- input evidence is evaluated deterministically before model execution;
- output prose is checked for explicit contradiction with the canonical verdict.

### Diagnostics and failure behavior

The canonical verdict is emitted before model/runtime startup. Missing provider
configuration or runtime failure therefore cannot erase the policy result.

## Findings and fixes

Self-review found four integration weaknesses before submission:

1. model-controlled tool arguments could have upgraded evidence flags;
2. a fixed default session could leak prior conversational context;
3. model prose could name a verdict different from the canonical result;
4. missing OpenMinion configuration could crash before preserving the verdict.

All four are fixed and covered by regression tests.

A suspected OpenMinion 0.1.25 permission-classification defect was investigated
and rejected after tracing the actual registration path. It is documented as a
negative finding so it is not incorrectly reported to maintainers.

No OpenMinion vulnerability is currently claimed.

## What We Learned

### 1. Prompt instructions are not a sufficient trust boundary

Telling an agent "do not change the evidence" is weaker than making the tool
incapable of accepting changed evidence.

The final design therefore binds the tool to immutable precomputed state.

### 2. The machine-readable result must not depend on model availability

The canonical verdict now exists before OpenMinion or a provider is invoked.
Model inference is an optional explanation layer, not the source of truth.

### 3. Session continuity is a security property

Convenient session reuse can become hidden state. Fresh-by-default sessions make
the demo and evaluation reproducible.

### 4. Model prose is untrusted output

Even when tool use is correct, the model can narrate something inconsistent.
Evidence Gate explicitly detects verdict-token conflicts and fails closed.

### 5. Negative findings matter

A suspected framework bug that does not reproduce should be recorded and
discarded rather than exaggerated for a hackathon score.

## Reproducibility

CI workflow:

`.github/workflows/cortensor5-evidence-gate.yml`

Verified successful run for hardened commit `54118fdfcf4ce83e8f2c07c602ba8f549cd4533a`:

`https://github.com/TakoVHS/CogniPrint-open/actions/runs/47448292073`

The workflow installs Python 3.11, CogniPrint, the real OpenMinion 0.1.x
dependency, and runs the Evidence Gate regression suite.

## Security reporting boundary

Testing is limited to package-owned OpenMinion surfaces used by this integration.

Security-sensitive findings are reported privately first under OpenMinion's
security policy. The public submission will not include exploit details before
maintainers have had time to assess a report.

See `SECURITY_TEST_PLAN.md`.

## Pre-existing work disclosure

CogniPrint and its evidence ontology existed before this hackathon.

The new hackathon work is isolated under `hackathons/cortensor5/` plus its
dedicated CI workflow. This submission does not present pre-existing research as
new hackathon work.

## Demo video

Status: **pending real provider-backed run**.

Target length: 2–3 minutes.

The exact recording sequence is in `DEMO_SCRIPT.md`.
