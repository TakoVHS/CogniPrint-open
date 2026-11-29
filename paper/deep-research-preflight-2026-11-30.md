# Deep-Research Pre-Freeze Audit — Known-Membership Replication

Status: **CURRENT INTERNAL ADVERSARIAL AUDIT / DOES NOT COUNT AS HUMAN REVIEW**

Date: 30 November 2026

Review target already sent externally:

`paper/known-membership-negative-replication-prereg-v0.1.md`

Immutable reviewer commit:

`3d8b4e921b855eca85f7777d59869962fdbc7646`

Human methodological-review gate:

`0/1`

## Purpose

This document records issues found after the immutable v0.1 preregistration
target had already been sent to human reviewers.

To preserve the audit trail, **do not silently rewrite v0.1 while reviews are
pending**. Each item below must receive a formal disposition after substantive
human review and before any v0.2 Research Lock.

No item in this document authorizes confirmatory data access.

## A. Sampling-model validity for Clopper--Pearson

Severity: **CRITICAL / MUST RESOLVE BEFORE FREEZE**

The current certificate treats each family/threshold acceptance count as a
binomial count and applies one-sided Clopper--Pearson bounds.

That is exact for an iid Bernoulli model with a common acceptance probability.
A benchmark assembled from fixed domains, prompts, source groups, or strata
need not satisfy that model automatically. Independent but non-identically
distributed Bernoulli trials form a Poisson-binomial problem; ordinary
homogeneous-binomial Clopper--Pearson intervals are not generically exact for
the average success probability.

Before Research Lock, the confirmatory design must choose and justify one
sampling interpretation:

1. an iid sampling design under which the Bernoulli model is defensible;
2. a stratified design with valid stratum-wise bounds and a predeclared
   aggregation rule;
3. a finite-population / without-replacement procedure appropriate to the
   selected corpus;
4. or another prospectively justified bound valid for the actual sampling
   design.

If this is not resolved, the finite-sample guarantee is not ready to freeze.

Relevant statistical warning: Mattner & Tasto (2014), *Confidence intervals for
average success probabilities*, arXiv:1403.0229, show that homogeneous
Clopper--Pearson intervals are not fully robust to inhomogeneous Bernoulli
chains.

## B. Sample-size and multiplicity comparability

Severity: **CRITICAL / MUST RESOLVE BEFORE FREEZE**

The certified lift is not a pure detector effect. It depends on:

- point acceptance rates;
- per-family certificate sample sizes;
- the number of known/unknown family strata;
- the number of thresholds;
- and the multiplicity allocation.

Therefore a second corpus with fewer samples or more strata can produce a
smaller certified lift even when its underlying point-estimate gate is equally
good or better.

Before freeze, the replication must predeclare either:

- a matched replication geometry (family count, threshold count, per-family
  certificate sample size, and alpha allocation matched to the RAID screen);
  or
- a separate point-estimate replication target plus a clearly secondary
  certified-lift analysis whose differing confidence geometry is acknowledged.

The confirmatory sample size must be chosen from a prospective
precision/information calculation, not merely from corpus availability.

## C. Outcome logic: H1 versus REFUTED

Severity: **HIGH / MUST RESOLVE BEFORE FREEZE**

v0.1 states

[
\mathrm{H1}:\quad \mathrm{Lift}_{0.5}\le1.20
\quad\text{for every eligible family},
]

but labels the result `REFUTED` only when every eligible family has lift at
least 1.50.

Logically, a single eligible family above 1.20 is already inconsistent with the
literal universal H1, while v0.1 would label many such outcomes `MIXED`.

Before freeze, avoid calling the four-way operational classification a
hypothesis test unless its logic is made exact.

Preferred repair:

- rename H1 to an **operational replication criterion R1**;
- rename `REFUTED` to `STRONG_REVERSAL` or equivalent;
- retain `MIXED` for heterogeneous / transition-band outcomes.

The numeric 1.20 and 1.50 boundaries must not be changed silently. Their
scientific justification should be reviewed explicitly.

## D. Competence gate under class imbalance

Severity: **HIGH / MUST RESOLVE BEFORE FREEZE**

P1 currently uses ordinary known-class accuracy >= 0.60.

If the confirmatory corpus is not exactly balanced across known classes,
ordinary accuracy can pass because of class prevalence rather than competent
multi-class discrimination.

Before freeze choose exactly one:

- enforce equal per-family known-class counts by design and retain accuracy;
- or replace P1 with a predeclared balanced metric such as balanced accuracy or
  macro-F1.

The metric, threshold, and class-balancing rule must be fixed before outcomes
are visible.

## E. Family ontology and deterministic corpus selection

Severity: **HIGH / MUST RESOLVE BEFORE FREEZE**

"Family" must mean the same level of ontology in development and replication:
specific generator/model labels, not an opportunistic mixture of provider,
architecture family, or model version.

If a corpus contains more eligible generators than required, the selection
rule must be deterministic and outcome-blind, or all eligible families must be
included under a predeclared multiplicity rule.

The Research Lock must record:

- exact generator/model identifiers and versions;
- the known/unknown ontology;
- inclusion/exclusion rule;
- how human text is treated;
- and whether the known set includes human as one of its source classes.

The primary semantic claim must be described as **known source-set membership**,
not generic "AI detection."

## F. Cross-corpus contamination and lineage audit

Severity: **HIGH / MUST RESOLVE BEFORE FREEZE**

M4, MAGE, RAID, and other public benchmarks reuse common domains and source
datasets. Independence of benchmark names does not guarantee independence of
source documents, prompts, or human reference material.

Before freeze, an outcome-blind custodian or deterministic pre-analysis audit
must check for:

- exact text duplicates;
- source/prompt identifiers shared with development data where available;
- near-duplicate or derived human source material when detectable without
  outcome inspection;
- generator/version overlap with the RAID development family set.

The audit must not expose confirmatory detector outcomes to the researcher.

## G. Reproducible software environment

Severity: **HIGH / MUST RESOLVE BEFORE FREEZE**

"One deterministic seed" is insufficient unless the software environment is
also frozen.

Research Lock should include:

- Python version;
- scikit-learn, NumPy and SciPy versions;
- TF-IDF tokenization/default parameters that are currently implicit;
- logistic-regression solver, tolerance, class weighting, random state where
  applicable, and convergence status;
- thread/BLAS settings if nondeterminism is observed;
- exact adapter and analysis-script hashes;
- one synthetic end-to-end reference artifact.

Any solver convergence warning in the confirmatory run must have a predeclared
disposition.

## H. Secondary-data preregistration disclosure

Severity: **MEDIUM / MUST ADD BEFORE EXTERNAL REGISTRATION**

The confirmatory candidate corpora already exist publicly and have been
analyzed by other researchers. That does not prevent prospective
preregistration, but the registration should explicitly state:

- the dataset existed before registration;
- other researchers have published analyses of it;
- this project has not accessed confirmatory rows/outcomes before Research
  Lock;
- only documentation/metadata used for corpus eligibility was inspected.

This is consistent with Center for Open Science guidance for preregistration
using existing data.

## I. Scope against modern detector literature

Severity: **HIGH / CLAIM NEUTRALIZATION**

The negative RAID result does not justify a statement that AI-text detection is
generally impossible or unreliable.

Existing and recent work shows both sides:

- RAID and M4 document serious unseen-generator/domain failures;
- MAGE reports nontrivial OOD detection performance;
- 2026 work such as DeBERTa-ConPara reports very strong benchmark performance
  across RAID/M4/MAGE under its tested conditions;
- PAWN++ reports strong MAGE transfer but severe degradation on realistic web
  rewrites;
- recent cross-model/domain studies continue to find generator/domain-dependent
  generalization.

Therefore the replication claim must remain:

> the frozen word 1--2 TF-IDF + multinomial-logistic-regression
> max-known-score gate did or did not reproduce its limited known-set
> certificate behavior on the named confirmatory families.

Do not generalize this into a theorem or universal claim about AI-text
detectability.

## J. Terminology

Severity: **MEDIUM / PUBLIC CLAIM HYGIENE**

Canonical public scientific language should prefer:

- "compact statistical text profile" over "fingerprint";
- "known source-set membership" over generic "AI origin";
- "runner-isolated deterministic rerun" over "independent replication";
- "raw-text non-persistence" over "privacy-preserving hashing";
- "authenticated provenance" only for external evidence, not content-derived
  inference.

Legacy grant/vision drafts may retain historical language only when visibly
non-canonical.

## Freeze decision

Current conclusion:

[
\boxed{
\text{PREREG v0.1 IS REVIEWABLE BUT NOT FREEZE-READY}
}
]

The correct next scientific transition remains:

[
0/1
\rightarrow
1/1
\rightarrow
\text{preserve review evidence}
\rightarrow
\text{disposition every point}
\rightarrow
\text{resolve A--J as applicable}
\rightarrow
\text{exact-head CI / integrity audit}
\rightarrow
\text{Research Lock}.
]

No confirmatory corpus is authorized before that sequence completes.
