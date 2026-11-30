# CogniPrint — descriptive text statistics and evidence-bounded claims

**CogniPrint is an open-source research framework for measuring compact, interpretable text-statistics profiles and testing which claims those measurements can and cannot support.**

The long-term research question is larger than binary “AI vs. human” detection:

> **What production process is consistent with the evidence, where did that process change, and what remains unknown?**

CogniPrint starts from a deliberately narrow mathematical core: interpretable text profiles that can be reproduced, compared, perturbed, hashed, and audited.

Current scientific readiness remains **`descriptive_only`**.

## Why this matters

A digital artifact may pass through several models, human editors, translation systems, agents, and publishing tools before it reaches a user.

In that environment, “AI-generated” can become a very incomplete description. The research problem is to understand measurable text statistics while keeping content-derived inference separate from authenticated provenance records.

The project name is historical shorthand. Scientifically, the implemented object is a reproducible statistical profile or reference distribution — not a unique biological-style fingerprint and not proof of a particular model or person.

The project asks:

- which measurable signals repeat within controlled generation processes;
- which differ across source families or versions;
- which survive paraphrasing, translation, human editing, and model-to-model rewriting;
- where statistical regimes change within mixed-production artifacts;
- when the correct output is `UNKNOWN / OUT OF DISTRIBUTION / INSUFFICIENT EVIDENCE`;
- which conclusions require external provenance rather than text alone.

## Evidence, not verdicts

CogniPrint is not intended to end with a single “87% AI” score.

The research direction is to produce reproducible evidence packages containing, where available:

- artifact hashes;
- feature/extractor versions;
- measured coordinates;
- reference-registry revisions;
- candidate results and alternatives;
- transformation/robustness diagnostics;
- calibration and abstention state;
- provenance assertions;
- software commits and reproduction commands;
- explicit non-claims.

**Every conclusion should map to evidence. Every uncertainty should remain visible.**

## What exists today

Current public release: **v0.1.2**.

Implemented research components include:

- a documented 12-dimensional profile `φ(T)` built from interpretable statistics;
- Euclidean-distance and cosine-similarity comparison;
- corpus-relative exploratory thresholds and diagnostics;
- controlled perturbation analysis `Δφ`;
- corpus aggregation and dispersion measurements;
- entropy and word/character n-gram analysis;
- reproducibility scripts, tests, benchmark material, evidence artifacts, and manuscript source;
- pinned external RAID pilot infrastructure;
- leakage-safe transparent baseline evaluation;
- bounded local-evidence and Evidence Capsule prototypes with explicit privacy/non-claim boundaries.

The current release is intentionally labelled **`descriptive_only`**. Broader attribution and lineage claims remain unvalidated.

## Executed Stage A evidence

CogniPrint now has real development-stage RAID evidence, including unfavorable results that are preserved rather than hidden.

### Historical M1

On the fixed RAID Pilot A closed-set comparison:

- CogniPrint 12D macro-F1: `0.535883`;
- character 3–5 hashed TF-IDF: `0.578782`;
- word 1–2 hashed TF-IDF: `0.595220`.

The tested lexical baselines outperformed the compact 12D representation.

### M2 — calibration, abstention and open-set development

The first real pinned M2 run completed on 24 November 2026 with exact source/features/selection/source-contract hash gates and a separate runner-isolated deterministic rerun that reproduced the persisted result byte-for-byte. This is reproducibility evidence, not independent scientific replication.

Aggregate four-fold point estimates:

| Representation | Macro-F1 | NLL | Brier | AURC | False-known |
| --- | ---: | ---: | ---: | ---: | ---: |
| CogniPrint 12D cosine centroid | 0.382981 | 1.348983 | 0.710081 | 0.511947 | 0.657500 |
| Character 3–5 hashed TF-IDF | 0.447966 | 1.241039 | 0.673324 | 0.338034 | **0.485000** |
| Word 1–2 hashed TF-IDF | **0.515231** | **1.234877** | **0.670327** | **0.303210** | 0.512500 |

The result is **negative/mixed**, not a 12D win.

Additional findings:

- scalar temperature scaling worsened held-out 12D NLL in all four folds;
- both n-gram representations hit the frozen lower temperature bound `T=0.05`;
- max-confidence open-set ranking remained weak;
- conformal prediction was extremely conservative and rarely emitted singleton known-class claims.

Correct interpretation:

> Current evidence favors abstention and claim narrowing rather than stronger source attribution.

Records:

- [M2 protocol](docs/raid-calibration-m2-development.md)
- [M2 result](docs/raid-m2-results-2026-11-24.md)
- [machine-readable summary](evidence/raid-m2/2026-11-24/summary.json)
- [reviewer-facing result](reviewer-bundle/m2-results.md)

These are Stage A development results. Challenge 001 Stage B remains `NOT_AUTHORISED_TO_START`.


### M2.1 post-result diagnostics

A separately labelled post-result diagnostic run clarified the M2 failure modes:

- conformal unknown empty-set rate was zero in every fold/representation; near-zero false-known was almost entirely multi-class ambiguity;
- exploratory matched-coverage risk did not reveal a hidden 12D advantage;
- the n-gram temperature lower bound `T=0.05` was materially restrictive for their cosine-score scale;
- widening the lower temperature range did not rescue 12D calibration.

M2.1 is **exploratory failure analysis**, not a replacement for M2 #1.

- [M2.1 protocol](docs/raid-m2-1-post-result-diagnostics.md)
- [M2.1 result](docs/raid-m2-1-results-2026-11-24.md)
- [M2.1 machine-readable summary](evidence/raid-m2-1/2026-11-24/summary.json)

## Evidence-gated research programme

Capabilities are intended to unlock only after dedicated benchmark evidence.

### Level 0 — descriptive text profiling — implemented

Construct compact statistical profiles and measure how they behave under controlled transformations.

### Level 1 — model-family candidates — research target

Test whether model-family information survives leakage-safe benchmarks beyond simple length/surface/n-gram baselines.

A future output must permit `UNKNOWN` rather than force every artifact into a known class.

### Level 2 — specific-model candidate — future research target

Attempt only if family-level evidence survives model-version, domain, prompt and transformation stress tests.

### Level 3 — generation configuration — future research target

Study whether decoding/configuration properties are measurable under controlled conditions.

### Level 4 — human–AI intervention map — research target

Study sentence/span-level **statistical regime changes** and controlled revision chains without converting change points into authorship claims.

### Level 5 — cross-model generation lineage — long-term research target

Study multi-stage chains such as:

`human → model A → human edit → model B → translation → publishing system`

This is not a current validated capability.

## Attribution Challenge 001

The next flagship experiment is a preregistration-ready blind challenge rather than a cosmetic version bump.

It is designed to test — or falsify — the model-family information hypothesis using:

- controlled source families and human controls;
- prompt/domain/length balancing;
- lineage-safe splits;
- transparent baselines;
- blinded predictions before label reveal;
- calibration;
- held-out unseen families;
- mandatory `UNKNOWN / insufficient evidence`;
- paraphrase, translation, human-edit and AI-to-AI rewrite stress tracks;
- explicit stop/falsification criteria;
- a public failure report.

Protocol: [`docs/attribution-challenge-001.md`](docs/attribution-challenge-001.md)

## Fingerprint Registry and drift

Model behaviour changes over time. A useful reference fingerprint cannot be assumed permanent.

CogniPrint therefore defines a research registry keyed conceptually by:

`family → source/version → observation window → benchmark configuration → feature-map version`

The registry is for observed benchmark distributions, not immutable model identities.

Specification: [`docs/fingerprint-registry-v0.1.md`](docs/fingerprint-registry-v0.1.md)

## Where CogniPrint fails

Failure reporting is part of the project, not a hidden caveat.

Future attribution results must report degradation under short text, domain shift, prompt leakage, length/n-gram confounding, paraphrase, translation, human editing, unseen models, model drift, multilingual transfer, adversarial rewriting, calibration failure and provenance conflicts.

Failure charter: [`docs/where-cogniprint-fails.md`](docs/where-cogniprint-fails.md)

## Provenance evidence

Content-derived measurements and authenticated provenance are different evidence classes.

Possible external provenance inputs include:

- hashes;
- signed content credentials;
- document history;
- model/tool execution logs;
- timestamps;
- repository/publication records;
- lawful workflow records.

CogniPrint does **not** claim that a commissioning person or organisation can be inferred from prose alone.

## Scientific boundary

Current CogniPrint outputs do **not** currently establish:

- author identity;
- unique source model;
- definitive AI origin;
- generation-lineage reconstruction;
- the person or organisation that requested generation;
- intent or responsibility;
- legal or forensic provenance;
- a final classifier suitable for high-stakes decisions.

These boundaries are part of the design. A provenance system becomes more credible when each conclusion states what evidence supports it, what alternatives remain, and when it must abstain.

## Scientific status

- Readiness: `descriptive_only`
- External methodological reviews: `0/1`
- Release: `v0.1.2`
- DOI: pending direct public Zenodo verification
- Repository: https://github.com/TakoVHS/CogniPrint-open
- Project website: https://cogniprint.org

## Reviewer entry points

- [`docs/research-vision.md`](docs/research-vision.md)
- [`docs/attribution-challenge-001.md`](docs/attribution-challenge-001.md)
- [`docs/where-cogniprint-fails.md`](docs/where-cogniprint-fails.md)
- [`docs/fingerprint-registry-v0.1.md`](docs/fingerprint-registry-v0.1.md)
- [`docs/current-state-summary.md`](docs/current-state-summary.md)
- [`docs/terminology-policy.md`](docs/terminology-policy.md)
- [`docs/research-identity-and-publication-infrastructure.md`](docs/research-identity-and-publication-infrastructure.md)
- [`docs/publication-roadmap.md`](docs/publication-roadmap.md)
- [`paper/deep-research-preflight-2026-11-30.md`](paper/deep-research-preflight-2026-11-30.md)
- [`docs/scientific-claim-review-m2-2026-11-24.md`](docs/scientific-claim-review-m2-2026-11-24.md)
- [`docs/evidence-dossier.md`](docs/evidence-dossier.md)
- [`docs/external-review.md`](docs/external-review.md)
- [`docs/reviewer-response-template.md`](docs/reviewer-response-template.md)
- [`paper/main.tex`](paper/main.tex)
- [`CITATION.cff`](CITATION.cff)

## Reproduce

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .
python -m unittest tests/test_public_release_export.py -v
python scripts/check_public_benchmark_v11.py
python scripts/secret_scan.py
```

## License

Software is released under the MIT License. Dataset and evidence reuse boundaries are documented in [`DATA_LICENSE.md`](DATA_LICENSE.md) and source-specific provenance records.
