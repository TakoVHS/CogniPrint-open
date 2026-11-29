# cogniprint.org — DNS cutover to reproducible Vercel production

Status: **OWNER-AUTHENTICATED DNS CHANGE REQUIRED**

Date: 30 November 2026

## Why this exists

The Vercel project `cogniprint-org`
(`prj_QjwDKjCbHRX94ewC9r8Z10E9nbyg`) now has a production deployment built
from an exact Git commit, but the public DNS still points to GitHub Pages.

Therefore Vercel's alias API and the public HTTP origin currently disagree.

## Verified Vercel production

Deployment:

`dpl_77cPygogxun9DQq3oJEEuAEGEFm3`

State:

`READY`

Exact source:

- repository: `TakoVHS/TakoVHS.github.io`;
- branch: `design/cogniprint-research-surface-20261124`;
- commit: `f5a6ccacd1ffd80bd706ccdf6e584929a1c66157`.

Vercel aliases attached without alias error:

- `cogniprint.org`;
- `www.cogniprint.org`;
- `cogniprint-org.vercel.app`.

Rollback deployment retained:

`dpl_5LQeW4c74ZcSWrVkjeSH2Tk57oxc`

## Current external DNS — GitHub Pages

Authoritative nameservers observed by Vercel:

- `dns1.registrar-servers.com`
- `dns2.registrar-servers.com`

Current apex A values:

- `185.199.108.153`
- `185.199.109.153`
- `185.199.110.153`
- `185.199.111.153`

Current `www` CNAME:

`takovhs.github.io.`

These records explain why public HTTP still serves the old GitHub Pages
snapshot even though Vercel owns the project aliases.

Vercel reports the domain configuration as:

`misconfigured: true`

## Target DNS — Vercel rank-1 recommendation

For apex `cogniprint.org`:

replace the four GitHub Pages A records with:

- `216.150.1.1`
- `216.150.16.1`

For `www.cogniprint.org`:

replace:

`takovhs.github.io.`

with:

`4dcf805d00ddc36e.vercel-dns-017.com.`

Do not add duplicate A/CNAME records that leave both GitHub Pages and Vercel
active simultaneously.

## Cutover procedure

This change must be performed in the DNS provider account by the domain owner.

Before editing:

1. export/screenshot the existing DNS zone;
2. confirm the records above still match live DNS;
3. keep the rollback values below available;
4. do not modify unrelated MX/TXT/email records.

Change only the website routing records.

After saving:

1. wait for authoritative DNS propagation;
2. re-check Vercel domain config until `misconfigured=false`;
3. fetch `https://cogniprint.org/` with cache bypass;
4. fetch `https://cogniprint.org/roman-adriashkin/`;
5. verify the exact publication markers below.

## Required live publication markers

Homepage:

- `Roman Adriashkin — Independent Researcher · CogniPrint`;
- `descriptive_only`;
- `NOT_AUTHORISED_TO_START`;
- ORCID `0009-0009-6337-1806`;
- `roman@cogniprint.org`.

Researcher page:

- `Independent Researcher`;
- ORCID;
- public research email;
- DOI `10.5281/zenodo.20756421`;
- explicit statement that CogniPrint is a project, not a university or
  institutional affiliation.

Forbidden live markers:

- `Independent Researcher-Engineer`;
- `CogniPrint Research Initiative` as institutional affiliation;
- `privacy-preserving` as an unqualified hashing/privacy guarantee;
- JSON-LD `worksFor` pointing at CogniPrint.

## Rollback

If the Vercel origin fails after DNS propagation, restore:

Apex A:

- `185.199.108.153`
- `185.199.109.153`
- `185.199.110.153`
- `185.199.111.153`

`www` CNAME:

`takovhs.github.io.`

Do not rollback unrelated DNS records.

## Current blocker

The authenticated DNS registrar/provider session is not connected to this
agent. No DNS write has been performed.

This is an owner-authenticated infrastructure blocker, not a scientific gate.
