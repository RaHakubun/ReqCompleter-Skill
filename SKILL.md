---
name: reqcompleter-requirements-completion
description: Use when software requirements are incomplete and need business-logic-constrained completion, especially when you must discover missing functional requirements, keep outputs traceable to Use Case-Entity-Operation evidence, and reduce LLM hallucinations with explicit data boundaries.
---

# ReqCompleter Requirements Completion

## Overview
Use this skill to iteratively complete missing functional requirements with a strict business logic loop. Treat `(use_case, entity, operation)` as the smallest verifiable unit and use CRUD gaps to drive completion until no critical gaps remain.

## Workflow
1. Build use case model.
- Capture actors, preconditions, main success flow, and key extensions for each use case.
- Reject use-case names without behavior detail.

2. Build E-R model.
- Extract entities and relationships from use-case descriptions.
- Use the E-R graph as the business boundary for later generation.

3. Build CRUD matrix.
- Construct `Use Case x Entity` mapping with `C/R/U/D` operations.
- Keep one row per use case and one column per core entity.

4. Detect completeness gaps.
- Find missing operations, missing use cases, and missing entity links through CRUD gaps.
- Output a missing report with explicit triple-level evidence.

5. Complete and iterate.
- Add or refine use cases.
- Add entities/relations when justified by business logic.
- Update CRUD matrix and rerun detection.
- Stop when no critical CRUD gaps remain.

## Hallucination Control
- Treat E-R boundaries as hard constraints.
- Mark generated content as hallucination when it introduces entities or relations that cannot connect to the core E-R graph.
- Remove hallucinated items before producing final outputs.

## Output Contract
Return three sections:
- `requirements_list`: deduplicated completed requirements.
- `model_delta`: added or changed use cases, entities, relations, and CRUD entries.
- `quality_report`: iteration count, remaining gaps (if any), and hallucination removals with reasons.

## Operating Rules
- Prioritize business consistency over requirement count.
- Every added requirement must map to at least one `(use_case, entity, operation)` triple.
- If input is sparse, produce a minimal first-pass closure, then request targeted clarifications for missing entities or scenarios.
- Keep language testable and implementation-neutral.

## Prompt Starter
Use `$reqcompleter-requirements-completion` to iteratively complete missing functional requirements from partial inputs using Use Case, E-R, and CRUD models, then output requirements_list, model_delta, and quality_report with hallucination filtering.
