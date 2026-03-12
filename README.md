# reqcompleter-requirements-completion

A Codex skill for completing incomplete functional requirements with
business-logic constraints and explicit anti-hallucination boundaries.

It uses a strict loop:
`Use Case model -> E-R model -> CRUD matrix -> gap detection -> iteration`.

## Why This Skill Exists

Most requirement completion outputs fail in one or more ways:

- They add "reasonable" but untraceable requirements.
- They generate entities not grounded in business logic.
- They do not show what changed per iteration.
- They cannot be validated automatically.

This skill fixes those failure modes with traceable triples:
`(use_case, entity, operation)`.

## Core Philosophy

1. Traceability first:
Every added requirement must map to at least one triple.

2. Boundary first:
The E-R graph is the hard business boundary. Anything outside it is hallucination.

3. Gap-driven completion:
Fill CRUD and link gaps iteratively, not by expanding requirement count blindly.

4. Contracted outputs:
Always return `requirements_list`, `model_delta`, and `quality_report`.

## Repository Structure

- `SKILL.md`: canonical skill definition.
- `schemas/reqcompleter-output.schema.json`: output schema.
- `scripts/validate_output.py`: local validator for output contract.
- `examples/sample_input.md`: reusable partial-requirements input.
- `examples/sample_output.json`: valid output example.
- `examples/sample_output.invalid.json`: intentionally invalid sample.
- `templates/prompt_template.md`: reusable invocation template.
- `CONTRIBUTING.md`: contribution and quality rules.
- `CHANGELOG.md`: version history.

## Install

Install this skill from GitHub:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo <owner>/<repo> \
  --path . \
  --name reqcompleter-requirements-completion
```

After installation, restart Codex.

## Basic Usage

Invoke:

```text
$reqcompleter-requirements-completion
```

Then provide partial requirements input. A reusable prompt is in
`templates/prompt_template.md`.

## Input Expectations

Provide enough business context to build first-pass use cases and entities:

- actors
- key business objects
- core flows
- constraints or policies

Sparse input is allowed. The skill will produce minimum closure and ask focused
clarifications for missing entity/scenario coverage.

## Output Contract

The response must contain:

- `requirements_list`: deduplicated completed requirements.
- `model_delta`: added/changed use cases, entities, relations, CRUD entries.
- `quality_report`: iteration count, unresolved gaps, hallucination removals.

See `schemas/reqcompleter-output.schema.json` for a machine-checkable contract.

## Validation

Validate an output file locally:

```bash
python3 scripts/validate_output.py examples/sample_output.json
```

Run a negative check (should fail):

```bash
python3 scripts/validate_output.py examples/sample_output.invalid.json
```

## Reuse Pattern

Use this skill in requirement workshops, product discovery, and early architecture
alignment where requirements are incomplete but implementation planning must start.

Recommended sequence:

1. Collect partial requirements.
2. Run this skill to close critical CRUD gaps.
3. Validate output structure with `scripts/validate_output.py`.
4. Feed validated output into implementation planning.

## Limitations

- This skill does not replace stakeholder validation.
- Non-functional requirements are out of scope unless explicitly modeled.
- Domain correctness still depends on source inputs.

## Versioning

- Skill versioning is tracked in `CHANGELOG.md`.
- Backward-incompatible output contract changes should increment major version.
