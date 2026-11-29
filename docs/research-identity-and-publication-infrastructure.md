# Research identity and publication infrastructure

Status: **CANONICAL / PRE-PUBLICATION**

Date: 30 November 2026

## Canonical researcher identity

Published name:

**Roman Adriashkin**

ORCID:

**0009-0009-6337-1806**

Canonical ORCID URL:

`https://orcid.org/0009-0009-6337-1806`

Repository:

`https://github.com/TakoVHS/CogniPrint-open`

Project homepage:

`https://cogniprint.org`

Canonical scientific status:

`descriptive_only`

## Identity consistency rule

Use the same primary published name across:

- ORCID;
- OpenReview;
- arXiv;
- Zenodo;
- OSF;
- TMLR;
- GitHub `CITATION.cff`;
- software releases;
- DOI metadata.

Do not alternate between `Adriashkin Roman`, `Roman A. Adriashkin`, and
`Roman Adriashkin` as primary publication names.

Historical account display names may remain unchanged if changing them would
create duplicate identity records.

## Affiliation rule

Do not represent CogniPrint as a university or academic institution.

Until a verifiable research-organization affiliation exists, the preferred
scholarly affiliation is:

**Independent Researcher**

The project name may be given separately as:

**CogniPrint**

Company or project affiliations may be added only when accurate for the
specific work and accepted by the destination venue.

## ORCID account state

The repository already contains the ORCID iD above.

Connected Gmail contains ORCID verification emails for this iD. Before any
public scholarly submission, the owner must confirm that at least one active
email address on the ORCID account is verified and that account recovery is
configured.

Do **not** create a second ORCID record.

## OpenReview account state

No OpenReview registration evidence was found in the connected Gmail during the
30 November 2026 audit.

Before TMLR submission:

- search for an existing OpenReview profile by name/email;
- create a new profile only if none exists;
- set preferred name to `Roman Adriashkin`;
- use `Independent Researcher` if no institutional affiliation applies;
- add the ORCID URL;
- add the project homepage and GitHub profile;
- verify permanent email;
- complete career/education history sufficiently for moderation;
- complete conflicts and publication history.

TMLR submission remains blocked until the OpenReview profile is active and
complete.

## arXiv account state

No arXiv account evidence was found in the connected Gmail during the audit.

Do not create or seek endorsement until a submission-ready manuscript exists.

If endorsement is required, start the submission first, obtain the category
endorsement request, and contact one suitable endorser personally. Do not
mass-email endorsers.

## Zenodo account state

No Zenodo account email was found in the connected Gmail audit, but repository
evidence proves that a public CogniPrint Zenodo record already exists:

- DOI: `10.5281/zenodo.20756421`;
- record: `20756421`;
- version: `0.1.2`.

Therefore the correct owner action is to **recover/link the existing Zenodo
account or GitHub integration, not create a duplicate**.

The existing record uses a historical legacy title. Preserve that record as
published history. For the next meaningful software release, use current
canonical metadata, verify the new version relationship, then link the new DOI
to ORCID and citation metadata.

## OSF account state

No OSF registration evidence was found in the connected Gmail during the audit.

Do not submit/freeze an OSF registration while the human review gate is
`0/1`.

After review/dispositions and v0.2 Research Lock:

- create a project/registration;
- use an existing-data/secondary-data or replication-appropriate template;
- embargo the registration for double-blind review if needed;
- create an anonymized view-only link;
- keep the registration and attached files free of identifying metadata when
  used for blinded peer review.

## Duplicate-identity rule

Before creating any new scholarly account:

1. search by canonical name;
2. search by current and historical email addresses;
3. recover an existing account where possible;
4. create a new account only when there is no existing account.

## Public website routing state

A publication-hardened Vercel production deployment exists and is `READY`:

- deployment: `dpl_77cPygogxun9DQq3oJEEuAEGEFm3`;
- source commit: `f5a6ccacd1ffd80bd706ccdf6e584929a1c66157`.

However the authoritative external DNS currently still points
`cogniprint.org` and `www.cogniprint.org` to GitHub Pages.

Until the owner performs the DNS cutover in
`docs/cogniprint-domain-cutover.md`, the live public website can legitimately
show older identity wording even though the verified Vercel deployment is
ready.

Do not treat Vercel alias assignment alone as proof that the public domain is
serving Vercel; verify DNS and live HTTP after propagation.

## Publication-identity gate

A submission is not publication-ready until:

- ORCID active and email verified;
- OpenReview active and complete;
- canonical name synchronized;
- affiliation accurate;
- project/repository links synchronized;
- no duplicate scholarly identities detected.
