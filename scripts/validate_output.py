#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


def _load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"file not found: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: {exc}")


def _is_non_empty_string(value):
    return isinstance(value, str) and value.strip() != ""


def _validate(data):
    errors = []

    required_top_keys = ["requirements_list", "model_delta", "quality_report"]
    for key in required_top_keys:
        if key not in data:
            errors.append(f"missing top-level key: {key}")

    requirements = data.get("requirements_list")
    if not isinstance(requirements, list):
        errors.append("requirements_list must be a list")
    else:
        if len(requirements) == 0:
            errors.append("requirements_list must not be empty")
        for index, item in enumerate(requirements):
            if not _is_non_empty_string(item):
                errors.append(f"requirements_list[{index}] must be a non-empty string")

    model_delta = data.get("model_delta")
    if not isinstance(model_delta, dict):
        errors.append("model_delta must be an object")
    else:
        for key in ["use_cases", "entities", "relations", "crud_entries"]:
            if key not in model_delta:
                errors.append(f"model_delta missing key: {key}")
            elif not isinstance(model_delta[key], list):
                errors.append(f"model_delta.{key} must be a list")

        for index, entry in enumerate(model_delta.get("crud_entries", [])):
            if not isinstance(entry, dict):
                errors.append(f"model_delta.crud_entries[{index}] must be an object")
                continue
            for field in ["use_case", "entity", "operation"]:
                if not _is_non_empty_string(entry.get(field)):
                    errors.append(
                        f"model_delta.crud_entries[{index}].{field} "
                        "must be a non-empty string"
                    )
            if entry.get("operation") not in {"C", "R", "U", "D"}:
                errors.append(
                    f"model_delta.crud_entries[{index}].operation must be one of C/R/U/D"
                )

    quality_report = data.get("quality_report")
    if not isinstance(quality_report, dict):
        errors.append("quality_report must be an object")
    else:
        iteration_count = quality_report.get("iteration_count")
        if not isinstance(iteration_count, int) or iteration_count < 1:
            errors.append("quality_report.iteration_count must be an integer >= 1")

        remaining_gaps = quality_report.get("remaining_gaps")
        if not isinstance(remaining_gaps, list):
            errors.append("quality_report.remaining_gaps must be a list")
        else:
            for index, item in enumerate(remaining_gaps):
                if not isinstance(item, str):
                    errors.append(
                        f"quality_report.remaining_gaps[{index}] must be a string"
                    )

        removals = quality_report.get("hallucination_removals")
        if not isinstance(removals, list):
            errors.append("quality_report.hallucination_removals must be a list")
        else:
            for index, item in enumerate(removals):
                if not isinstance(item, dict):
                    errors.append(
                        f"quality_report.hallucination_removals[{index}] "
                        "must be an object"
                    )
                    continue
                if not _is_non_empty_string(item.get("item")):
                    errors.append(
                        "quality_report.hallucination_removals"
                        f"[{index}].item must be a non-empty string"
                    )
                if not _is_non_empty_string(item.get("reason")):
                    errors.append(
                        "quality_report.hallucination_removals"
                        f"[{index}].reason must be a non-empty string"
                    )

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Validate reqcompleter output JSON contract."
    )
    parser.add_argument("json_file", help="Path to the output JSON file.")
    parser.add_argument(
        "--schema",
        default="schemas/reqcompleter-output.schema.json",
        help="Path to schema file (existence check only).",
    )
    args = parser.parse_args()

    json_path = Path(args.json_file)
    schema_path = Path(args.schema)

    if not schema_path.exists():
        print(f"[ERROR] schema file not found: {schema_path}")
        return 2

    try:
        data = _load_json(json_path)
    except ValueError as exc:
        print(f"[ERROR] {exc}")
        return 2

    if not isinstance(data, dict):
        print("[ERROR] top-level JSON must be an object")
        return 2

    errors = _validate(data)
    if errors:
        print("[FAIL] Output does not satisfy reqcompleter contract:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("[PASS] Output satisfies reqcompleter contract.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
