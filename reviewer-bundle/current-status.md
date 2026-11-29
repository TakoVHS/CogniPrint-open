# CogniPrint Reviewer Bundle — Current Status

## Public release state

```text
Release: v0.1.2
Software archive DOI: 10.5281/zenodo.20756421 (public record verified)
Repository: https://github.com/TakoVHS/CogniPrint-open
Scientific readiness: descriptive_only
External methodological reviews: 0/1
```

## Gate state

The public source release, README, citation metadata, current-state summary, GitHub release, evidence ontology, Claim Firewall, evaluation contracts and reproducibility artifacts are available for inspection.

The historical software archive DOI `10.5281/zenodo.20756421` is publicly verified for release `v0.1.2`. The archived record preserves legacy title wording; future meaningful software releases must use the current evidence-bounded metadata rather than rewriting the historical record.

Software-archive verification does not change scientific readiness.

## Review state

No substantive external methodological review has been received. Targeted outreach has been sent, but the counter remains `0/1`.

Prepared outreach, automated acknowledgements, funding correspondence, AI-generated responses and generic encouragement do not count as methodological review evidence.

## Implemented trust architecture

The repository now contains:

- `cogniprint-evidence-v1` with `OBSERVED / INFERRED / ATTESTED / UNKNOWN` truth classes;
- Claim Firewall v1 with attribution disabled by default until explicit evidence/calibration/OOD gates are satisfied;
- machine-readable limitation codes;
- a provenance-conflict classifier that does not silently choose a winner;
- deterministic `.cogcase` integrity/manifest primitives;
- Data Constitution and reference/benchmark governance;
- calibration/OOD/holdout evaluation contract;
- an independent sealed-prediction evaluator separated from model fitting;
- C2PA, Article 50 evidence-mapping and NIST AI RMF mapping documents with explicit non-certification boundaries.

These are **research/evidence controls**, not validation that source attribution works.

## Next-stage research state

The repository also includes infrastructure/protocols for:

- pinned external RAID model-family pilot;
- leakage-safe transparent baselines;
- Attribution Challenge 001;
- open-world/robustness and model-drift research;
- human–AI intervention research;
- provenance/evidence separation;
- QVAC local-evidence prototype;
- Autonomys Evidence Capsule prototype.

Stage A M1/M2/M2.1 development evidence has executed, but no sealed confirmatory Challenge 001 result is claimed. No QVAC runtime PASS, Auto Drive CID round-trip, C2PA runtime validation, or digital `.cogcase` signature is currently claimed.

## What may change scientific status

The external-review counter may change only after a substantive independent methodological assessment from a qualified person/group is received and preserved with an appropriate permission boundary.

Scientific readiness may change only after dedicated empirical evidence, calibration/open-world evaluation, reproducibility evidence and review justify a stronger claim. Closing `0/1` alone does not change `descriptive_only`.

## Current next milestones

1. Obtain one substantive independent methodological critique and disposition every material point.
2. Decide prospectively whether Challenge 001 should `PROCEED_WITH_REDESIGN`, `NARROW`, or `ABANDON`.
3. Freeze the exact source/holdout, sampling, OOD/UNKNOWN, calibration, exclusion and stop rules without retuning the exposed Stage A outcomes.
4. Materialize final candidate Stage A/B manifests and require the zero-overlap leakage audit to pass.
5. Generate and verify the final Research Lock over the exact frozen state.
6. Submit the matching external OSF preregistration only after the freeze is complete.
7. Keep C2PA runtime/signature and other parallel product/research tracks separate from the statistical Challenge 001 gate.
