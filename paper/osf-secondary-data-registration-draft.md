# OSF Secondary-Data / Replication Registration Draft

Status: **DRAFT / NOT SUBMITTED / NOT FROZEN**

This document is intentionally author-neutral so it can be used as the basis
for an embargoed/anonymized OSF registration during double-blind review.

## OSF submission route — November 2026 platform transition

Current operational route:

- create the preregistration directly through **OSF Registries** using the
  start-from-scratch registration flow;
- do **not** make creation of a new OSF Project or component a prerequisite;
- keep mutable working materials in the canonical GitHub repository and preserve
  immutable software/research releases in Zenodo where appropriate;
- link external research outputs to the registration by persistent identifier or
  public resource link when the registration workflow permits it;
- if the registration is intended for blinded review, use an embargo and an
  anonymized registration view-only link, and audit all attached metadata/files
  for identifying information before submission.

Reason: OSF's 2026 Projects transition changes the role of new Projects while
Registrations remain the dedicated prospective-plan mechanism. This operational
change does **not** relax the Research Lock or human-review gate.

## Study title

Finite-Population Replication of a Negative Known-Source-Set Membership
Certificate Result

## Study type

Prospective replication using an existing public dataset.

## Existing-data disclosure

The confirmatory corpus will have existed before this registration and may have
been analyzed previously by other researchers.

Before Research Lock, this project permits inspection only of documentation and
metadata needed to decide eligibility, licensing, family ontology, sample-size
feasibility, and grouping rules.

The researcher must not inspect confirmatory rows, family-level detector
outcomes, or result statistics before the Research Lock.

## Development result being replicated

The development screen on RAID found that a frozen word 1--2 TF-IDF +
multinomial logistic-regression max-known-score gate had useful closed-set
discrimination but essentially no certified lift over the accept-all reference
at useful known acceptance.

The development result is not itself confirmatory evidence.

## Primary replication criterion

Candidate v0.2 operational criterion:

$$
\mathrm{Lift}_{0.5} \le 1.20
$$

for every competence-eligible held-out family.

The final numerical boundaries and labels are frozen only after substantive
human methodological review and explicit disposition.

## Candidate strong-reversal criterion

$$
\mathrm{Lift}_{0.5} \ge 1.50
$$

for every competence-eligible held-out family.

## Competence screen

Candidate v0.2 metric:

balanced accuracy on the known-class final-test role.

Candidate threshold:

$$
\mathrm{BalancedAccuracy}_K \ge 0.60.
$$

## Sampling model

Candidate v0.2 design uses a finite benchmark evaluation frame and uniform
sampling without replacement for the certificate role.

Exact one-sided hypergeometric confidence bounds are used for finite-frame
acceptance proportions.

This design is not finalized until human review disposition.

## Candidate matched geometry

Per selected source class:

- 3,000 common source groups;
- 1,536 train;
- 864 certificate;
- 600 final test.

Panel:

- one human source class;
- six machine families absent from the RAID development machine-family set.

Threshold family:

$$
\{0,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,0.99\}.
$$

## Outcome-blind family selection

If more than six non-RAID machine families are eligible, the family panel is
selected by a deterministic SHA-256 rule using a precommitted public seed.

No family may be substituted based on detector performance.

## Exclusions

Only exclusions specified before confirmatory outcome access are allowed.

Exact cross-corpus content duplication and exact generator-family overlap are
handled by the frozen contamination policy.

## Analysis plan

The final preregistration must include:

- exact family panel;
- exact source-group selection rule;
- exact seed;
- exact software environment;
- exact confidence allocation;
- exact competence rule;
- exact operational outcome labels;
- exact handling of missing records and convergence warnings.

## Stopping rule

Exactly one authorized confirmatory analysis run.

Any invalidating implementation defect must be documented with the original
failed artifact preserved before a rerun is considered.

## Blinding / custody

Preferred mode:

independent custodian/evaluator controls family manifest and reveal.

Fallback mode:

`PROSPECTIVE / LOCKED / NOT SEALED`.

The fallback must never be described as independently blinded.

## Deviations

All deviations from the frozen registration must be documented as deviations.
They may not silently replace preregistered analysis.

## Registration privacy

For double-blind peer review:

- use embargo;
- remove author-identifying metadata/files;
- generate an anonymized view-only link;
- audit the link in a logged-out/incognito session before sharing.

## Current hard gate

$$
\boxed{\text{HUMAN REVIEW 0/1 — DO NOT SUBMIT THIS REGISTRATION YET}}
$$
