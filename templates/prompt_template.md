Use `$reqcompleter-requirements-completion` to complete missing functional
requirements from the partial input below.

Follow this loop:

1. Build use case model.
2. Build E-R model.
3. Build CRUD matrix.
4. Detect completeness gaps with triple-level evidence.
5. Iterate until no critical CRUD gaps remain.

Constraints:

- Every new requirement must map to `(use_case, entity, operation)`.
- Treat E-R boundaries as hard constraints.
- Remove hallucinated entities/relations.
- Keep requirements implementation-neutral and testable.

Return exactly these sections:

- `requirements_list`
- `model_delta`
- `quality_report`

Partial input:

```
<paste your domain context, known actors, known entities, known use cases, and gaps>
```
