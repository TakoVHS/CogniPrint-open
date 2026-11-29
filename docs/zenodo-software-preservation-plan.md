# Zenodo Software Preservation Plan

Status: **EXISTING v0.1.2 DOI VERIFIED / NEXT RELEASE PREPARED**

## Existing archived object

A public Zenodo software record already exists:

- version: `0.1.2`;
- DOI: `10.5281/zenodo.20756421`;
- record id: `20756421`;
- archived title: **CogniPrint: A mathematical framework for cognitive fingerprint analysis of text**.

The record was independently re-verified by the repository's Zenodo workflow on
30 November 2026: DOI resolution succeeded, the Zenodo API returned HTTP 200,
the DOI matched, creator matched Adriashkin, and version matched 0.1.2.

The archived title is historical metadata and uses legacy terminology. Do not
silently pretend that old Zenodo metadata already uses the current canonical
title.

## Object to preserve next

CogniPrint research software under the current evidence-bounded terminology.

A Zenodo software record is not the article and not the preregistration.

## Metadata source

Primary repository metadata source:

`CITATION.cff`

Secondary interoperable metadata:

`codemeta.json`

Do not create `.zenodo.json` merely to duplicate fields already present in
`CITATION.cff`. Zenodo gives `.zenodo.json` precedence over
`CITATION.cff`, which would create two competing sources of truth.

## Account/linking

Because a real CogniPrint Zenodo record already exists, **recover/link the
existing account/integration; do not create a duplicate account or duplicate
v0.1.2 record**.

Before the next release:

- [ ] identify the existing Zenodo account/integration that produced record 20756421;
- [ ] sign in/recover that account;
- [ ] link ORCID and GitHub where appropriate;
- [ ] verify that `TakoVHS/CogniPrint-open` is enabled for release archiving;
- [ ] verify ownership/connection before publishing another version.

## Release criteria

Do not mint a DOI for every development commit.

Create a DOI-bearing software release only when:

- the research snapshot is meaningful;
- software metadata is synchronized;
- tests are green;
- documentation is complete enough for reuse;
- release notes describe scientific boundaries;
- the tag is immutable.

## Candidate next-version release sequence

The existing v0.1.2 DOI is preserved as historical evidence. For the next
meaningful software version:

1. freeze exact commit;
2. update version intentionally;
3. validate `CITATION.cff`;
4. validate `codemeta.json`;
5. build/check package;
6. generate checksums;
7. create GitHub release;
8. allow Zenodo to archive the release;
9. verify Zenodo metadata before final publication where the workflow permits;
10. record the new version DOI;
11. record and verify the parent/concept-version relationship to v0.1.2;
12. add the new software DOI to ORCID;
13. update `CITATION.cff` so the new DOI and title describe the same software version;
14. retain the historical v0.1.2 DOI as a documented related identifier;
15. add the peer-reviewed paper later through `preferred-citation`.

## DOI policy

Do not represent:

- software DOI as article DOI;
- OSF preregistration DOI as article DOI;
- arXiv identifier as peer-reviewed DOI.

Each identifier names a different scholarly object.

## Current gate

`ZENODO_v0.1.2 = PUBLISHED_VERIFIED / NEXT_VERSION = NOT_PUBLISHED`
