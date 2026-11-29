# CogniPrint publication roadmap

Status: **CANONICAL / FAIL-CLOSED**

Date: 30 November 2026

The publication strategy separates researcher identity, preregistration,
software preservation, preprint dissemination, and journal review.

## Object graph

### Researcher

Persistent identity:

- Roman Adriashkin
- ORCID: `0009-0009-6337-1806`

### Protocol

Target repository:

- OSF registration after human review and v0.2 Research Lock.
- Operational route as of 30 November 2026: start the registration directly
  through OSF Registries rather than depending on creation of a new OSF Project
  or component. Keep mutable working materials in GitHub and preserve immutable
  release objects in Zenodo where appropriate.

Purpose:

- timestamped preregistration;
- existing-data disclosure;
- frozen methods/outcome rules;
- anonymous view-only link for blinded peer review when needed.

### Software

Archive:

- GitHub release archived to Zenodo.

Existing verified archive:

- CogniPrint v0.1.2 — DOI `10.5281/zenodo.20756421`;
- legacy archived title: *CogniPrint: A mathematical framework for cognitive fingerprint analysis of text*.

The legacy title is preserved as historical metadata. The next software release
must use the current canonical evidence-bounded terminology.

Purpose:

- immutable software snapshot;
- software DOI;
- versioned metadata;
- citation target for code.

### Preprint

Target repository:

- arXiv after manuscript maturity and endorsement/category requirements are
  satisfied.

Purpose:

- discoverability;
- stable preprint identifier;
- public manuscript version.

### Peer-reviewed article

Primary current target:

- Transactions on Machine Learning Research (TMLR) through OpenReview.

The venue remains conditional on the final contribution after the human review
and confirmatory result. No submission occurs merely because CI passes.

## Phase 0 — identity

Required:

- [x] one canonical published name: Roman Adriashkin;
- [x] ORCID recorded in repository metadata;
- [x] public project homepage exists;
- [x] public contact email in repository metadata;
- [x] publication-hardened Vercel production deployment built from exact Git SHA;
- [ ] external DNS cut over from legacy GitHub Pages records to the verified Vercel deployment;
- [ ] live homepage/profile re-verified after DNS propagation;
- [ ] ORCID account email verification confirmed by owner;
- [ ] duplicate ORCID records checked;
- [ ] OpenReview existing-profile search completed;
- [ ] OpenReview profile active and complete.

### Website publication surface

Verified target deployment:

- Vercel project: `cogniprint-org`;
- production deployment: `dpl_77cPygogxun9DQq3oJEEuAEGEFm3`;
- source commit: `f5a6ccacd1ffd80bd706ccdf6e584929a1c66157`;
- deployment state: `READY`.

The external DNS still routes the domain to GitHub Pages and must be changed by
the domain owner before the publication-hardened surface becomes the live
origin.

Exact cutover/rollback plan:

`docs/cogniprint-domain-cutover.md`

This is an infrastructure identity blocker only; it does not alter the
scientific human-review gate.

## Phase 1 — human methodological review

Required:

- [ ] human review gate `1/1`;
- [ ] complete review evidence preserved;
- [ ] every material point dispositioned;
- [ ] candidate v0.2 amendments accepted/rejected with reasons.

No OSF freeze, confirmatory run, TMLR submission, or arXiv submission before
this phase closes.

## Phase 2 — Research Lock / OSF

Required:

- [ ] final preregistration v0.2;
- [ ] corpus eligibility established outcome-blind;
- [ ] finite-population sampling rule frozen;
- [ ] family panel seed frozen;
- [ ] environment lock generated;
- [ ] contamination audit completed;
- [ ] custody mode fixed;
- [ ] exact commit recorded;
- [ ] current OSF Registries workflow re-checked immediately before submission;
- [ ] registration started directly from OSF Registries unless an eligible
  pre-existing OSF object is deliberately reused;
- [ ] OSF registration created;
- [ ] embargo/anonymized view-only link selected if double-blind review requires
  it;
- [ ] OSF identifier/DOI added to repository metadata only after it exists.

## Phase 3 — confirmatory execution

Required:

- [ ] exactly one authorized run;
- [ ] prediction/result artifact hashes preserved;
- [ ] all predeclared outcomes reported;
- [ ] no post-result family/threshold removal;
- [ ] negative/mixed result preserved if observed;
- [ ] manuscript updated without claim escalation.

## Phase 4 — software preservation / Zenodo

v0.1.2 is already archived and its DOI has been verified.

Do not archive every development commit and do not duplicate v0.1.2.

For the **next** meaningful tagged release after the research snapshot is
stable:

Required:

- [ ] recover/verify the existing Zenodo account/integration that owns v0.1.2;
- [ ] GitHub repository connection verified;
- [ ] release tag frozen;
- [ ] CITATION.cff validation PASS;
- [ ] CodeMeta validation PASS;
- [ ] software artifact checksums generated;
- [ ] GitHub release published;
- [ ] new Zenodo software version archived;
- [ ] new version DOI recorded;
- [ ] parent/concept-version relationship to the historical archive verified;
- [ ] software DOI imported/linked in ORCID;
- [ ] CITATION.cff updated with DOI after minting.

Do not add a `.zenodo.json` unless a Zenodo-specific field is actually needed;
Zenodo gives it precedence over `CITATION.cff`, which would create a second
metadata source of truth.

## Phase 5 — TMLR package

Required:

- [ ] OpenReview profile active and complete;
- [ ] manuscript anonymous;
- [ ] all identifying acknowledgements removed from review PDF;
- [ ] funding/competing-interest/human-subject metadata prepared;
- [ ] LLM assistance disclosure updated against live TMLR policy;
- [ ] references/prior-art audit complete;
- [ ] exact-head manuscript PDF clean;
- [ ] anonymized OSF link safe for double-blind review;
- [ ] code/data links do not deanonymize the submission;
- [ ] human author can defend every theorem, claim and experimental choice.

## Phase 6 — arXiv

Default publication policy:

- do not seek endorsement before a submission-ready manuscript exists;
- choose category from the final paper, not from historical metadata;
- current candidate primary category: `cs.LG`;
- candidate cross-list: `cs.CL` only if the final manuscript materially fits
  language/NLP scope;
- if endorsement is required, start the submission first and use the
  endorsement request generated by arXiv;
- contact one suitable endorser personally rather than mass-mailing.

Timing relative to TMLR must be decided at final submission according to the
double-blind strategy then in force.

## Phase 7 — post-publication graph

After identifiers actually exist:

- [ ] TMLR/publication identifier -> ORCID;
- [ ] arXiv identifier -> ORCID;
- [ ] software DOI -> ORCID;
- [ ] OSF DOI/registration -> ORCID where appropriate;
- [ ] `CITATION.cff` `preferred-citation` points to the peer-reviewed paper;
- [ ] website publication page updated;
- [ ] Google Scholar entry checked;
- [ ] Semantic Scholar author/article record checked;
- [ ] duplicate bibliographic records merged where possible.

## ROR policy

No ROR application is planned now.

A research-organization identifier should be considered only after a real
multi-person scholarly organization exists and there is an evidence base of
research outputs/affiliations that makes the organization eligible.

## Hard rule

Publication infrastructure may be prepared before human review.

Publication **actions** that create public scientific records remain gated by
the scientific process.

Current state:

`PREPARED_INFRASTRUCTURE / HUMAN_REVIEW_0_OF_1 / NO_CONFIRMATORY_DATA / NO_SUBMISSION`
