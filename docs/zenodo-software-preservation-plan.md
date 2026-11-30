# Zenodo Software Preservation Plan

Status: **PREPARED / NO DOI MINTED**

## Object to preserve

CogniPrint research software.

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

Before release:

- [ ] existing Zenodo account searched;
- [ ] sign in/link through ORCID or GitHub where possible;
- [ ] GitHub repository enabled in Zenodo;
- [ ] repository ownership/connection verified.

## Release criteria

Do not mint a DOI for every development commit.

Create a DOI-bearing software release only when:

- the research snapshot is meaningful;
- software metadata is synchronized;
- tests are green;
- documentation is complete enough for reuse;
- release notes describe scientific boundaries;
- the tag is immutable.

## Candidate release sequence

1. freeze exact commit;
2. update version intentionally;
3. validate `CITATION.cff`;
4. validate `codemeta.json`;
5. build/check package;
6. generate checksums;
7. create GitHub release;
8. allow Zenodo to archive the release;
9. verify Zenodo metadata before final publication where the workflow permits;
10. record version DOI;
11. record concept/version relationship;
12. add DOI to ORCID;
13. update `CITATION.cff` with DOI;
14. add peer-reviewed paper later through `preferred-citation`.

## DOI policy

Do not represent:

- software DOI as article DOI;
- OSF preregistration DOI as article DOI;
- arXiv identifier as peer-reviewed DOI.

Each identifier names a different scholarly object.

## Current gate

`ZENODO_RELEASE = PREPARED_NOT_PUBLISHED`
