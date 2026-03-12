# Contributing

## Scope

This repository maintains one Codex skill:
`reqcompleter-requirements-completion`.

Contributions should preserve the skill's core constraints:

- triple-level traceability: `(use_case, entity, operation)`
- E-R boundary as anti-hallucination constraint
- CRUD-gap-driven iteration
- output contract stability

## Change Rules

1. Keep `SKILL.md` implementation-neutral and testable.
2. Every workflow change must update `README.md`.
3. Output format changes must update:
   - `schemas/reqcompleter-output.schema.json`
   - `examples/sample_output.json`
   - `scripts/validate_output.py`
4. Do not add domain-specific assumptions to generic templates.

## Validation Before PR

Run:

```bash
python3 scripts/validate_output.py examples/sample_output.json
python3 scripts/validate_output.py examples/sample_output.invalid.json
```

Expected:

- first command exits `0`
- second command exits non-zero with validation errors

## Commit Style

Use focused commit messages, for example:

- `docs: clarify output contract and usage`
- `feat: add validator for reqcompleter output`
- `chore: align sample output with schema`
