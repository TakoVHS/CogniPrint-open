# Known-membership study: replication vs remediation boundary

Status: **METHODOLOGICAL DECISION MEMO / NO GATE UNLOCK**

Date: 30 November 2026

Exact parent branch at preparation time:

`d4b129d5aa3180fb65dc7ec4fe7a03bfdba4f74a`

This memo does **not** modify the preregistered candidate pipeline, authorize a
confirmatory corpus, freeze Research Lock, or promote any scientific claim.

## Decision

The existing negative-replication candidate and any future method-improvement
study are separate experiments.

### Track A — unchanged negative replication

Track A asks whether the already specified static max-known-probability gate
replicates its negative RAID development behavior on a genuinely different
multi-generator corpus.

The scientific value of Track A depends on preserving the pipeline that
produced the development result. Therefore Track A must not adopt conditional
thresholds, a replacement OOD score, a new calibration family, importance
weighting, new detector features, or a different risk-control procedure merely
because those methods might improve the observed Stage A result.

Any substantive human-review correction required for validity must be recorded
before Research Lock and must explicitly state whether the change still permits
the study to be called a replication. If the correction changes the scientific
object materially, Track A is narrowed, versioned, or abandoned rather than
silently rewritten.

The existing candidate protocol remains:

`paper/known-membership-negative-replication-prereg-v0.1.md`

and remains:

`DRAFT / NOT FROZEN / HUMAN REVIEW REQUIRED`.

### Track B — prospective remediation study

Track B is a separate future study whose purpose would be to test whether a
prospectively justified uncertainty/risk-control procedure can improve
known-vs-unknown behavior under explicit distribution assumptions.

Candidate method families may be selected from the literature **before any
Track-B confirmatory outcomes are observed**, for example:

- context/stylistics-conditional thresholding;
- selection-conditional conformal procedures;
- high-probability risk control with an explicit covariate-shift model;
- other open-set/OOD procedures whose target, validity assumptions and
  deployment scope are specified before evaluation.

This memo does not choose among those methods and does not freeze a Track-B
method.

Track B must have its own protocol version, hypothesis, calibration/data roles,
selection rule, distribution-shift assumptions, baselines, stopping rule,
Research Lock, and result artifact. It cannot be used to overwrite or
reinterpret Track A after the fact.

## Why this separation is necessary

The RAID benchmark reports that machine-generated-text detectors can fail under
unseen generative models, domains, decoding changes and adversarial
transformations. The CogniPrint RAID development screen is consistent with one
specific version of that problem: useful closed-set discrimination did not
translate into useful known-set-membership separation under a static
max-known-score gate.

MoSEs (EMNLP 2025) specifically proposes stylistics-aware **conditional
threshold estimation** because static thresholds can be inadequate. That is a
methodological alternative, not a neutral repair to an already exposed static
threshold experiment.

Modern conformal/risk-control work likewise makes the validity target and the
data-generating assumptions explicit. CAP studies selection-conditional
coverage/FCR control, while high-probability risk control under covariate shift
shows that calibration-to-target distribution mismatch requires additional
assumptions or correction rather than being ignored.

Therefore replacing the exposed Track-A gate with one of these methods after
seeing its RAID failure would answer a different question.

## Publication consequence

A negative Track-A replication is scientifically reportable if its protocol is
valid and faithfully executed. TMLR explicitly welcomes replication studies and
evaluates submissions primarily on technical correctness of claims rather than
requiring a positive result.

A successful Track-B remediation would be a separate positive methodological
result. A failed Track-B remediation would also be informative if the
assumptions, scope and failure criteria were prospectively fixed.

Neither outcome authorizes stronger provenance, exact-model, authorship,
forensic, or high-stakes claims.

## Current gate state

- external methodological review: `0/1`;
- external mathematical review: `0/1`;
- scientific readiness: `descriptive_only`;
- Research Lock: `NOT_FROZEN`;
- confirmatory data accessed: `false`;
- Stage B / confirmatory execution: `NOT_AUTHORISED_TO_START`;
- OSF registration: `NOT_SUBMITTED`;
- TMLR submission: `CLOSED`;
- arXiv submission: `CLOSED`.

## References

- Dugan et al. (2024), *RAID: A Shared Benchmark for Robust Evaluation of
  Machine-Generated Text Detectors*, ACL 2024,
  DOI: `10.18653/v1/2024.acl-long.674`.
- Wu et al. (2025), *MoSEs: Uncertainty-Aware AI-Generated Text Detection via
  Mixture of Stylistics Experts with Conditional Thresholds*, EMNLP 2025,
  DOI: `10.18653/v1/2025.emnlp-main.294`.
- Bao et al. (2025), *CAP: A General Algorithm for Online Selective Conformal
  Prediction with FCR Control*, JMLR 26.
- Almeida et al. (2025), *High Probability Risk Control Under Covariate Shift*,
  PMLR 266:133–152.
- TMLR FAQ, current policy checked 30 November 2026: replication studies are
  welcome.
