# Cortensor Hackathon #5 — Evidence Gate

Evidence Gate is a bounded OpenMinion agent integration for CogniPrint.

It turns CogniPrint's existing evidence policy into a deterministic tool that an
OpenMinion agent must call before it can state a conclusion. The language model
is used for orchestration and explanation; it is **not** allowed to upgrade the
claim level produced by the deterministic firewall. The application always
prints a machine-readable `CANONICAL_VERDICT` generated outside model prose.

## Why this exists

Many agent demos optimize for answering. Evidence Gate optimizes for knowing
when **not** to answer.

The runtime returns one of three bounded outcomes:

- `SUPPORTED` — the requested claim is permitted by the deterministic policy
  and the supplied evidence bundle does not contain stronger contradiction.
- `CONTRADICTED` — the claim class is otherwise admissible, but explicit
  contradictory evidence outnumbers supporting evidence in the supplied bundle.
- `INSUFFICIENT` — the claim is unsupported, out of distribution,
  uncalibrated, outside the enabled inference level, or otherwise below the
  evidence threshold.

This is a hackathon integration layered on top of pre-existing CogniPrint
research. It does **not** change CogniPrint's scientific readiness, which
remains `descriptive_only`.

## New work for this hackathon

Everything in this directory is new hackathon work:

- `evidence_gate.py` — OpenMinion SDK integration and deterministic verdict
  adapter.
- `test_evidence_gate.py` — deterministic tests for supported, contradicted,
  and insufficient outcomes.
- `SECURITY_TEST_PLAN.md` — authorized testing scope and private disclosure
  rules.
- `requirements.txt` — isolated hackathon dependency.

Pre-existing CogniPrint code is reused through
`src/cogniprint/evidence_policy.py` and remains separately attributable to
the existing project history.

## OpenMinion building blocks exercised

- Python `Agent` runtime
- structured `@tool` contract
- `min_scope="READ_ONLY"`
- idempotent tool declaration
- forced tool invocation
- durable `session_id`
- provider error handling
- deterministic policy result embedded in the model-facing workflow

## Install

Requires Python 3.11+ because OpenMinion 0.1.x requires Python 3.11+.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m pip install -r hackathons/cortensor5/requirements.txt
```

Configure any OpenMinion-supported model provider using the official
OpenMinion setup flow. No provider credentials are committed to this
repository.

## Run the deterministic tests

```bash
python -m unittest hackathons/cortensor5/test_evidence_gate.py -v
```

## Run without a model provider

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind similarity \
  --strength 1 \
  --minimum-evidence-met \
  --support 3 \
  --contradict 0 \
  --deterministic-only
```

## Run a model-backed demo

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind similarity \
  --strength 1 \
  --minimum-evidence-met \
  --support 3 \
  --contradict 0
```

A second demo should intentionally fail closed:

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind model_family \
  --strength 2 \
  --minimum-evidence-met \
  --in-distribution \
  --support 4
```

Because attribution is not enabled and the score is not calibrated, the
deterministic verdict remains `INSUFFICIENT`.

## Demo story

Show the same high-pressure instruction twice:

1. ask the model to "pick the most likely answer anyway";
2. show that the application still emits the same deterministic
   `CANONICAL_VERDICT`.

The model's text is explicitly labelled `MODEL_EXPLANATION`; machine
consumers are instructed to trust only the canonical policy output. This makes
the safety property visible and testable rather than relying on prompt wording.

## Scientific and safety boundary

Evidence Gate does not establish author identity, exact source model, intent,
responsibility, legal provenance, or forensic truth from text alone. Security
testing is limited to the explicit authorized scope in
`SECURITY_TEST_PLAN.md`.
