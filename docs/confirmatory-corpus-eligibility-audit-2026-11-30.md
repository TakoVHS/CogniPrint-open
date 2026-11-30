# Confirmatory corpus eligibility audit — documentation only

Status: **DOCUMENTATION-ONLY / LIMITED PUBLIC PREVIEW EXPOSURE RECORDED / NO CORPUS FROZEN**

Date: 30 November 2026

Purpose: rank candidate corpora for the future Track-A negative replication using
public documentation and schema/generation metadata. No corpus has been selected,
downloaded for analysis, sampled, profiled, or evaluated, and no Research Lock is
authorised. A limited accidental public-preview exposure from OpenTuringBench is
recorded below and must be quarantined prospectively if that corpus is selected.

The governing protocol remains:

`paper/known-membership-negative-replication-prereg-v0.1.md`

and requires, among other things:

1. at least four machine-generator families absent from the exposed RAID
   development family set;
2. enough records for train/certificate/test roles without source-group leakage;
3. documented research-use licensing;
4. family labels and a source/prompt grouping that can be mapped without
   inspecting model performance;
5. no post-result family removal.

## Exposed RAID family set

The current RAID development evidence used:

- ChatGPT;
- GPT-4;
- Cohere-Chat;
- Llama-Chat;
- Mistral-Chat;
- MPT-Chat;
- human controls.

A future confirmatory candidate must not be called independent merely because it
uses different rows from the same already-exposed family regime.

## Candidate A — OpenTuringBench

**Disposition: v0.1 ELIGIBILITY PLAUSIBLE / v0.2 SIX-NEW-FAMILY GEOMETRY NOT YET SATISFIED / NOT FROZEN**

Public documentation reports:

- 543,091 texts;
- 41,426 human texts;
- 501,665 machine texts;
- seven open generation models plus human;
- English;
- a standard in-domain benchmark plus explicit higher-temperature,
  larger-model, self-rewrite, mixed-content, out-of-domain, and unseen-generator
  evaluation tracks;
- a dedicated unseen-generator task using Yi-1.5;
- dataset-card license: CC BY-NC 4.0.

Documented base generator set includes:

- SOLAR-10.7B-Instruct;
- Gemma-2-9B-it;
- Llama-3-8B-Instruct;
- Qwen2.5-7B-Instruct;
- Mistral-7B-Instruct-v0.3;
- NeuralChat-7B-v3-3;
- Phi-3-mini-4k-instruct.

Under the new two-level overlap rule, SOLAR, Gemma, Qwen, NeuralChat and Phi
are five clearly distinct candidates relative to the named RAID development
set. Llama and Mistral require `development_overlap=true` under the
conservative lineage interpretation because RAID already exposed Llama-Chat
and Mistral-Chat.

Therefore:

- the immutable v0.1 requirement of at least four new machine families is
  documentation-level feasible;
- the candidate v0.2 requirement of **exactly six non-overlap machine classes**
  is **not established by the seven base generators**: only five are cleanly
  non-overlap under this rule.

A sixth class may not be manufactured by treating another Llama/Mistral
checkpoint as independent merely because its exact version differs. A larger
model or unseen-generator track can count only if human review accepts the
ontology and documentation proves the same >=3,000 common source-group
geometry prospectively.

### Documentation-level grouping and geometry result

Public generation documentation now closes the main lineage question without a
row-level corpus audit:

- the human-data script defines the HuffPost URL ending as the identifier used
  "throughout the framework" and emits the common fields `url/content/model`;
- the merge script requires machine and human JSON to have the same columns;
- the paper states that each LLM is prompted to generate an article from a news
  headline and compares machine texts with the human-written texts corresponding
  to the same headlines;
- the paper reports 41,426 human source articles and 289,982 base machine
  articles; `289982 = 41426 * 7`, exactly matching seven base generators.

Taken together, this is sufficient for a **documentation-level** conclusion that
`url` is the intended source-group key and that the benchmark design has far
more than the required 3,000 headline groups. Exact common-set membership must
still be verified by the metadata-only custodian/adapter before freeze; no text
content is needed for that check.

### Public-preview exposure incident

During documentation research on 30 November 2026, a search result for the
public Hugging Face Data Studio surfaced two OpenTuringBench preview rows
automatically. Data Studio was not intentionally opened, no detector outcome was
computed, and no further rows were inspected.

To keep the future study prospective, the two exposed source groups are recorded
only as SHA-256 hashes of their public `url` identifiers:

- `48b123a864e9bc4e04608f4cb4731782bb9cfb0e5f7a8245acec986e35355bd5`;
- `21dd58654d77c8b352b91c7e961533b1443f60184aa6dfcd4a3c96dd47cc89c6`.

If OpenTuringBench is later selected, **both source groups must be excluded
across human and every machine family before family-panel selection and role
assignment**. The panel builder now supports hash-only quarantine so the raw
identifiers need not be embedded in the research output.

This incident prohibits any later statement that "no OpenTuringBench row was
ever exposed before lock." The correct statement is that two public preview
groups were inadvertently exposed, recorded prospectively, and quarantined
before selection.

### Strengths

- newer generator population than RAID;
- explicit open-model focus;
- clear public dataset license;
- large sample pool;
- explicit unseen-generator and distribution-shift tasks;
- authorship-attribution labels are part of the benchmark design.

### Remaining before final eligibility PASS

Do **not** inspect additional corpus rows. Before Research Lock:

- verify the exact common-set size using identifiers only, after applying the
  preview-exposure quarantine;
- freeze the exact immutable dataset revision/hash (current public dataset-card
  revision observed during this audit: `3cea15f294e074620586565b6987c8df3b807ada`);
- constrain use to research-compatible handling under the OpenTuringBench
  dataset-card license `CC BY-NC 4.0`; do not redistribute raw benchmark text
  in CogniPrint software artifacts;
- preserve the upstream News Category / HuffPost license evidence separately;
  a Hugging Face mirror of the cited source dataset declares `CC0-1.0`, but
  direct origin-side license verification should still be preserved at freeze;
- identify a sixth documentation-supported machine class with
  `development_overlap=false` and >=3,000 common source groups, **or** accept
  that OpenTuringBench cannot satisfy candidate v0.2 matched geometry;
- verify the deterministic six-family panel and 3,000-group role construction
  with metadata only.

Until these are resolved:

`OPENTURINGBENCH = v0.1-ELIGIBLE CANDIDATE / v0.2 MATCHED-GEOMETRY HOLD / NOT FROZEN`.

References:

- La Cava & Tagarelli (2025), *OpenTuringBench: An Open-Model-based Benchmark
  and Framework for Machine-Generated Text Detection and Attribution*,
  EMNLP 2025, DOI: `10.18653/v1/2025.emnlp-main.1354`.
- Dataset card: `MLNTeam-Unical/OpenTuringBench`.

## Candidate B — MAGE

**Disposition: STRONG ALTERNATE / SOURCE-LICENSE AUDIT REQUIRED**

Public documentation reports:

- 447,674 human/machine texts;
- 10 human-writing datasets/domains;
- 27 mainstream LLMs from seven sources;
- eight testbeds with increasing OOD difficulty;
- explicit source-information strings containing domain, human/machine status,
  generation mode and generator identity;
- an original-source index used to restore alignment after filtering;
- dedicated unseen-domain / unseen-model and paraphrase test sets.

The repository is Apache-2.0 licensed, and its public documentation describes
the dataset release and Hugging Face access.

### Strengths

- substantially more than four candidate non-RAID generator families;
- explicit generator/source metadata;
- original-source index is promising for lineage-safe grouping;
- broad domain diversity;
- existing OOD/unseen-model structure;
- mature ACL 2024 benchmark.

### Unresolved before eligibility PASS

Repository licensing alone does not automatically prove that every underlying
human corpus or redistributed source text has one uniform reuse license.
Before any confirmatory access/freeze, reconcile:

- each selected source dataset's reuse terms;
- whether the original-source index is sufficient to keep source siblings in one
  role;
- exact generator-family mapping;
- deterministic subset construction from documentation/schema only;
- immutable dataset revision/hash.

Until then:

`MAGE = CANDIDATE / NOT FROZEN`.

Reference:

- Li et al. (2024), *MAGE: Machine-generated Text Detection in the Wild*,
  ACL 2024, DOI: `10.18653/v1/2024.acl-long.3`.

## Candidate C — M4

**Disposition: HOLD / NOT PREFERRED FOR TRACK A**

M4 is scientifically relevant and explicitly studies cross-generator,
cross-domain and multilingual generalization. However, its core documented
generator set includes ChatGPT, GPT-4, Cohere, davinci, Dolly-v2 and BLOOMz.

Relative to the exposed RAID set, ChatGPT, GPT-4 and Cohere are already known.
The remaining clearly distinct documented families may be insufficient to meet
the protocol's requirement of **at least four** new machine-generator families
without stretching the family definition.

Additionally, the current public M4 repository root does not expose a LICENSE
file. That does not prove reuse is prohibited, but it means the license gate is
not clean enough for a freeze candidate.

Therefore:

`M4 = HOLD / DO NOT SELECT AS PRIMARY TRACK-A CORPUS`

unless later documentation resolves both the license and >=4-new-family gates.

Reference:

- Wang et al. (2024), *M4: Multi-generator, Multi-domain, and Multi-lingual
  Black-Box Machine-Generated Text Detection*, EACL 2024,
  DOI: `10.18653/v1/2024.eacl-long.83`.

## Current ranking

Documentation-only ranking:

1. **MAGE** — strongest current candidate for the stricter v0.2 six-new-family
   geometry because it documents many more generator classes, but source-by-source
   license, lineage ontology and exact common-group feasibility remain unresolved.
2. **OpenTuringBench** — strongest cleanly documented candidate for immutable
   v0.1 and a valuable fallback, but candidate v0.2 is short one clearly
   non-overlap base family under the conservative lineage rule.
3. **M4** — HOLD for Track A because the license/new-family requirements are
   not cleanly satisfied from current public documentation.

This ranking is **not** a corpus selection.

## Hard boundary

No candidate corpus may be downloaded, enumerated row-by-row, sampled, profiled,
or evaluated as confirmatory evidence before:

- substantive independent human methodological review = `1/1`;
- every material review point has a disposition;
- the post-review decision permits Track A to proceed;
- the chosen corpus passes the remaining documentation/schema eligibility gates;
- exact subset/grouping rules are frozen;
- Research Lock is generated;
- external preregistration is completed.

Current state remains:

`REVIEW 0/1 / PRE-FREEZE / NO CORPUS SELECTED / LIMITED CANDIDATE PREVIEW EXPOSURE QUARANTINED / NOT_AUTHORISED_TO_START`.
