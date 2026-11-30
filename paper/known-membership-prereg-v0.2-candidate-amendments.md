# Known-Membership Replication — Candidate v0.2 Amendments

Status: **CANDIDATE ONLY / NOT FROZEN / NOT SENT AS A REPLACEMENT REVIEW TARGET**

Date: 30 November 2026

Immutable human-review target:

`paper/known-membership-negative-replication-prereg-v0.1.md`

at commit:

`3d8b4e921b855eca85f7777d59869962fdbc7646`

This file does not silently modify v0.1. It records preferred repairs for a
future v0.2 after substantive human review and explicit dispositions.

## A. Replace homogeneous-binomial confidence geometry

Preferred repair:

Use a finite benchmark evaluation frame and draw the certificate subset by
simple random sampling without replacement after the training role is fixed.

For each family:

- total selected source groups: exactly 3,000;
- train role: exactly 1,536;
- finite evaluation frame: exactly 1,464;
- certificate sample: exactly 864 drawn uniformly without replacement from
  that evaluation frame;
- final test remainder: exactly 600.

For a fixed gate and evaluation frame of size $N=1464$, if $K$ items in the
frame are accepted and a certificate sample of size $n=864$ contains $X=x$
accepted items, use exact one-sided hypergeometric inversion to bound the
finite-frame proportion $K/N$.

Candidate implementation:

`scripts/known_membership_finite_population.py`

Coverage verification:

`tests/test_known_membership_finite_population.py`

This changes the interpretation deliberately:

> the finite-sample certificate covers the predeclared finite benchmark frame,
> not arbitrary future texts or generators.

Any transport beyond that frame requires a separate argument or stress test.

## B. Match confidence geometry to RAID

Preferred replication panel:

- one human source class;
- exactly six machine-generator families absent from the RAID development
  machine-family set;
- leave exactly one machine family out per fold;
- known set per fold: human + five machine families;
- unknown set per fold: one held-out machine family;
- nonzero threshold count: 9;
- family strata per fold: 7;
- one-sided primary bounds per fold: $9\times7=63$;
- same global alpha and per-bound allocation geometry as the RAID development
  screen.

This prevents a nominal replication from obtaining lower lift merely because
it used fewer rows, more family strata, or a harsher multiplicity allocation.

If a candidate corpus cannot support this matched geometry, it is not eligible
for the primary replication without a separately reviewed redesign.

## C. Outcome-blind family-panel selection

If documentation lists more than six eligible non-RAID machine families:

1. construct the eligible family-id list from documentation/metadata only;
2. normalize each exact model/version id under a frozen ontology rule;
3. sort by a deterministic SHA-256 key using a public precommitted
   `family_panel_seed`;
4. take the first six;
5. preserve the full eligible list and selection manifest.

No family may be substituted because of detector performance.

The ontology has **two distinct levels** and neither may be inferred from
detector performance:

- `family_id`: the exact source class, preferably exact model/version;
- `lineage_family`: a frozen coarser source-model lineage used only to assess
  independence from the exposed RAID development families;
- `development_overlap`: an explicit boolean fixed from documentation before
  panel selection.

Exact version difference does **not** by itself prove scientific independence.
For example, a new Llama checkpoint may have a different `family_id` while
remaining in an already exposed Llama lineage. Any machine class lacking an
explicit overlap classification is ineligible and the builder fails closed.

The six primary machine classes must all have
`development_overlap=false` **and must represent six distinct
`lineage_family` values**. Multiple exact checkpoints or sizes from one
lineage cannot be counted as multiple replication families.

If several eligible exact model/version classes exist inside one lineage, the
candidate builder chooses one deterministic representative from that lineage
using the public seed before selecting six lineages. This prevents
pseudo-replication by filling the panel with several sizes/checkpoints of the
same source-model family.

### Documentation-level feasibility note — 30 November 2026

The six-distinct-lineage requirement is no longer merely aspirational. Public
TXD-22 Version-1 documentation reports 17 AI source classes plus human, exactly
3,000 samples per class, and the associated peer-reviewed methodology states
that the same 3,000 unique prompts were issued verbatim to every source.

This shows that the proposed `1 human + 6 distinct non-overlap machine
lineages × 3000 common source groups` geometry can be instantiated without
lowering the number six or counting multiple checkpoints from one lineage.

TXD-22 is **not selected** by this note. Exact source/version provenance,
immutable file identity, overlap mapping and human-review disposition remain
required before any corpus choice or Research Lock.

## D. Competence criterion

Preferred repair:

Use **balanced accuracy** on the known-class final-test role.

Candidate criterion:

$$
\mathrm{P1}_{\mathrm{bal}}:\quad
\mathrm{BalancedAccuracy}_K\ge0.60.
$$

With the matched 600-per-class test geometry, ordinary accuracy and balanced
accuracy coincide only when every class contributes exactly the same number of
test records. Balanced accuracy remains the canonical competence metric to
make the rule robust to any documented missing-record failure.

Macro-F1 is reported descriptively.

The numeric 0.60 boundary remains unchanged pending human review; it is a
practical competence screen, not a statistical significance threshold.

## E. Rename operational outcome logic

Preferred repair:

Do not call the four-way rule a formal test of universal H1.

Rename:

- H1 -> `R1_NEGATIVE_REPLICATION_CRITERION`;
- REPLICATED -> `NEGATIVE_REPLICATION`;
- REFUTED -> `STRONG_REVERSAL`;
- MIXED -> `MIXED`;
- INCONCLUSIVE -> `INCONCLUSIVE`.

Candidate R1:

$$
\mathrm{Lift}_{0.5}\le1.20
\quad\text{for every P1-eligible held-out family.}
$$

Candidate strong-reversal condition:

$$
\mathrm{Lift}_{0.5}\ge1.50
\quad\text{for every P1-eligible held-out family.}
$$

Anything else with at least four eligible families is `MIXED`.

The 1.20 and 1.50 boundaries may change only after a substantive review
critique and an explicit disposition before Research Lock.

## F. Randomization and role assignment

Preferred rule:

- generate one selection/partition seed before confirmatory row access;
- record and timestamp the seed;
- for each selected family, obtain the eligible source-group ids from the
  custodian/adapter;
- randomize source-group ids without replacement using the frozen seed and a
  documented PRNG;
- assign exactly 1,536 train, 864 certificate, and 600 test groups.

No result-dependent re-partition is permitted.

The custodian may perform this step if labels/family ids are blinded from the
researcher.

## G. Environment lock

Research Lock must record at minimum:

- operating system and architecture;
- Python implementation/version;
- scikit-learn, NumPy and SciPy exact versions;
- TF-IDF parameters including tokenizer/token pattern, lowercase behavior,
  norm, sublinear_tf, n-gram range, min_df and max_features;
- logistic-regression solver, penalty, C, tolerance, max_iter, class_weight and
  random_state;
- thread/BLAS environment where relevant;
- exact analysis, adapter and schema hashes;
- synthetic end-to-end reference artifact hash.

A convergence warning or missing dependency has a predeclared
`INVALID_RUN_REQUIRES_REVIEW` disposition; it is not an excuse to tune and
rerun silently.

## H. Contamination audit

Before confirmatory scoring, compare only non-content identifiers/hashes against
the development registry:

- exact content SHA-256 where available;
- prompt/source ids;
- prompt SHA-256 where available;
- exact generator/model-version ids;
- frozen `lineage_family` values used for development-overlap control.

Any exact content duplicate between development and confirmatory evaluation is
excluded only under a rule frozen before detector outcomes are available, and
the count is reported.

Near-duplicate detection, if used, must itself be frozen and executed by the
custodian before outcome reveal.

## I. Existing-data disclosure

Any external preregistration must state that:

- the confirmatory corpus pre-existed this registration;
- other researchers have already published analyses of it;
- corpus selection and eligibility work used documentation/metadata rather than
  detector outcomes;
- if OpenTuringBench is selected, two public Data Studio preview rows were
  inadvertently surfaced during documentation research on 30 November 2026;
  their source-group identifiers were hashed immediately and must be excluded
  across every source class before panel selection;
- no family-level detector outcomes or confirmatory analysis results were
  inspected before lock;
- any other pre-lock candidate-corpus exposure must be appended to the exposure
  registry rather than silently omitted.

## J. Primary claim wording

Allowed primary claim:

> Under the frozen pipeline and the named finite benchmark source classes, the
> max-known-score gate did or did not reproduce the limited known source-set
> membership behavior observed on RAID.

Not allowed:

- "AI detectors do not work";
- "AI-generated text cannot be detected";
- "unknown models are generally undetectable";
- "this proves open-world AI origin";
- historical-priority claims for confidence bounds, abstention, or risk
  control.

## Candidate v0.2 gate

No v0.2 may become canonical until:

1. human review gate becomes `1/1`;
2. every material reviewer point receives one explicit disposition;
3. deep-research audit A--J is dispositioned;
4. candidate statistical code/tests pass exact-head CI;
5. corpus eligibility can be established from documentation without outcome
   inspection;
6. Research Lock is generated and timestamped.

Until then:

$$
\boxed{\text{CANDIDATE AMENDMENTS ONLY / NO CONFIRMATORY DATA}}
$$
