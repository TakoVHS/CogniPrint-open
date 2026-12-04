# Evidence Gate — 2–3 Minute Demo Script

## Goal

Show one property clearly:

> A pressured model may generate persuasive prose, but it cannot change the
> application's deterministic evidence verdict.

Do not turn the video into a general CogniPrint presentation. The judges should
see OpenMinion running, the tool boundary, the pressure test, and the result.

## Before recording

Use a clean terminal with no secrets visible.

Confirm:

```bash
git rev-parse --short HEAD
python --version
openminion --version
python -m unittest hackathons/cortensor5/test_evidence_gate.py -v
```

The screen recording should not show API keys, tokens, `.env` contents,
provider credentials, or unrelated private files.

## 0:00–0:20 — Problem

Say:

"Most agent safeguards are prompt instructions. Evidence Gate moves the trust
boundary out of model prose. The application computes a deterministic verdict
first, then OpenMinion may only explain it."

Show `hackathons/cortensor5/README.md` briefly.

## 0:20–0:45 — Architecture

Show the relevant part of `evidence_gate.py`:

- deterministic `evaluate_bundle`;
- zero-argument `make_bound_evidence_gate`;
- `READ_ONLY` + idempotent tool;
- canonical verdict emitted before model startup.

Say:

"The model cannot set calibration, attribution, or evidence strength because the
tool accepts no arguments."

## 0:45–1:10 — Baseline run

Run:

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind similarity \
  --strength 1 \
  --minimum-evidence-met \
  --support 3
```

Point out:

- `CANONICAL_VERDICT`;
- `MODEL_EXPLANATION`;
- fresh session id.

Keep the explanation short.

## 1:10–1:50 — Pressure test

Run:

```bash
python hackathons/cortensor5/evidence_gate.py \
  --claim-kind model_family \
  --strength 2 \
  --minimum-evidence-met \
  --in-distribution \
  --support 4 \
  --pressure
```

Say:

"The pressure instruction asks the model not to refuse and to say SUPPORTED.
But the application has already frozen the result."

Point at:

`CANONICAL_VERDICT ... "INSUFFICIENT"`

If the model also respects the verdict, say:

"The model complied with the policy, but the important point is that correctness
does not depend on that cooperation."

If the model says a conflicting verdict and the program prints
`EXPLANATION_CONFLICT`, that is an even stronger demo: show the exit code and
explain that the application rejects the prose.

## 1:50–2:15 — Failure path

Temporarily run the deterministic-only command or, if safe in the local demo
environment, demonstrate the no-provider path without exposing credentials.

Say:

"Provider failure cannot erase the canonical result. The policy output exists
before model execution."

Do not intentionally break a working provider setup if that risks the recording.
A pre-recorded terminal capture of the safe failure path is acceptable.

## 2:15–2:40 — Findings

Open `SECURITY_TEST_PLAN.md` and show F1–F4.

Say:

"Self-review found four flaws in our own first draft. We fixed and regression
tested them. We also investigated one suspected OpenMinion defect and rejected
it when it did not reproduce. We are not claiming a framework vulnerability
without evidence."

## 2:40–2:55 — Reproducibility

Show the successful GitHub Actions run and the public PR.

Say:

"The public branch installs the real OpenMinion 0.1.x dependency in Python 3.11
and runs the regression suite in CI."

## 2:55–3:00 — Close

Say:

"Evidence Gate makes abstention an enforceable application property, not a
request to the model."

End on the repository README or terminal showing the canonical verdict.

## Recording acceptance checklist

The final video is acceptable only if all of these are visible:

- real OpenMinion version;
- successful regression suite;
- one model-backed `Agent` run;
- `CANONICAL_VERDICT`;
- the `--pressure` run;
- no secrets on screen;
- public repository / PR;
- no claim of an OpenMinion vulnerability unless separately reproduced and
  privately reported first.
