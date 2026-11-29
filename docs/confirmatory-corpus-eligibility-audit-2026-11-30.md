# Confirmatory corpus eligibility audit — documentation only

Status: **DOCUMENTATION-ONLY / NO CONFIRMATORY DATA ACCESSED / NO CORPUS FROZEN**

Date: 30 November 2026

Purpose: rank candidate corpora for the future Track-A negative replication using
public documentation only. This document does not download dataset rows, inspect
confirmatory labels/text, choose a final corpus, or authorize Research Lock.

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

**Disposition: STRONG CANDIDATE / ELIGIBILITY NOT YET COMPLETE**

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

At least SOLAR, Gemma, Qwen, NeuralChat and Phi are clearly outside the named
RAID development family set, so the documentation-level four-new-family
criterion appears feasible without relying on Llama/Mistral as "new" families.

### Strengths

- newer generator population than RAID;
- explicit open-model focus;
- clear public dataset license;
- large sample pool;
- explicit unseen-generator and distribution-shift tasks;
- authorship-attribution labels are part of the benchmark design.

### Unresolved before eligibility PASS

Do **not** access confirmatory rows yet. Before Research Lock, verify from schema
and generation documentation only:

- the exact source/article/prompt grouping key needed to prevent sibling leakage;
- whether that grouping key is available for every selected base family;
- whether use of CC BY-NC 4.0 is compatible with the intended research artifact
  distribution and future software/commercial separation;
- the exact immutable dataset revision/hash;
- whether the selected Track-A subset can be constructed deterministically
  without looking at performance.

Until these are resolved:

`OPENTURINGBENCH = CANDIDATE / NOT FROZEN`.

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

1. **OpenTuringBench** — strongest current candidate for a clean new-family
   replication, pending lineage/grouping and non-commercial-license audit.
2. **MAGE** — strongest alternate, pending source-by-source license and lineage
   audit.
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

`REVIEW 0/1 / PRE-FREEZE / NO CONFIRMATORY DATA / NOT_AUTHORISED_TO_START`.
