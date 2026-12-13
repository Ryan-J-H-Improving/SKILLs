#!/usr/bin/env python3
"""Build, validate, promote, and optionally render one blueprint-bound contract."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from exercise_contract import (
    contract_sha256,
    load_contract,
    render_contract,
    validate_blueprint_binding,
    validate_contract,
)
from lesson_blueprints import validate_active_lesson
from validate_teaching_blueprint import get_point_binding, validate_blueprint
from workspace_common import (
    active_blueprint_path,
    atomic_write_text,
    file_sha256,
    reference_mirror_write_error,
    yaml_scalar_paths,
)


SPEC_SCHEMA_VERSION = 1
TOP_LEVEL_FIELDS = {
    "schema_version",
    "exercise_kind",
    "point_id",
    "exercise_set_id",
    "display",
    "scenario",
    "actions",
    "audits",
}
ACTION_FIELDS = {
    "relation_id",
    "operation",
    "stimulus",
    "prompt",
    "expected_response_shape",
    "source_layer",
    "explanation_summary",
    "worked_example_summary",
    "rubric_criterion",
    "response_type",
    "options",
    "answer_key",
}


def load_spec(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"exercise specification not found: {path}") from None
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid exercise specification at line {error.lineno}: {error.msg}") from None
    if not isinstance(data, dict):
        raise ValueError("exercise specification root must be an object")
    unknown = sorted(set(data) - TOP_LEVEL_FIELDS)
    if unknown:
        raise ValueError("unknown exercise specification fields: " + ", ".join(unknown))
    if data.get("schema_version") != SPEC_SCHEMA_VERSION:
        raise ValueError(f"schema_version must be {SPEC_SCHEMA_VERSION}")
    return data


def build_contract(course_dir: Path, spec: dict[str, Any]) -> tuple[dict[str, Any], Path]:
    mirror_error = reference_mirror_write_error(course_dir)
    if mirror_error:
        raise ValueError("exercise contract build is blocked: " + mirror_error)
    active_errors = validate_active_lesson(course_dir)
    if active_errors:
        raise ValueError("active lesson registry is invalid: " + "; ".join(active_errors))
    blueprint = active_blueprint_path(course_dir)
    blueprint_errors = validate_blueprint(blueprint)
    if blueprint_errors:
        raise ValueError("active lesson blueprint is invalid: " + "; ".join(blueprint_errors))
    point_id = str(spec.get("point_id", "")).strip()
    binding = get_point_binding(blueprint, point_id)
    if binding is None:
        raise ValueError(f"active blueprint has no point with Point ID {point_id!r}")
    metadata = yaml_scalar_paths(course_dir / "course.yml")
    lesson_id = metadata.get("teaching.blueprint.active_lesson_id", "").strip()
    course_id = metadata.get("course.course_instance_id", "").strip() or course_dir.name
    actions = spec.get("actions")
    if not isinstance(actions, list):
        raise ValueError("actions must be an array")
    eligible = dict(binding["eligible_relationships"])
    explanations = dict(binding["explanation_mapping"])
    demonstrations = dict(binding["demonstration_mapping"])
    planned = dict(binding["action_mapping"])
    exercise_kind = str(spec.get("exercise_kind", ""))
    built_actions: list[dict[str, Any]] = []
    for index, item in enumerate(actions, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"action {index} must be an object")
        unknown = sorted(set(item) - ACTION_FIELDS)
        if unknown:
            raise ValueError(
                f"action {index} has unknown fields: " + ", ".join(unknown)
            )
        action_id = f"A{index}"
        relation_id = str(item.get("relation_id", "")).strip()
        if exercise_kind == "learning_post_point" and planned.get(action_id) != relation_id:
            raise ValueError(
                f"{action_id} must use blueprint-planned relation {planned.get(action_id)!r}; found {relation_id!r}"
            )
        if relation_id not in eligible or relation_id not in explanations or relation_id not in demonstrations:
            raise ValueError(f"{action_id} relation {relation_id!r} lacks complete blueprint binding")
        built_actions.append(
            {
                "id": action_id,
                "relation_id": relation_id,
                "operation": item.get("operation", ""),
                "stimulus": item.get("stimulus", ""),
                "prompt": item.get("prompt", ""),
                "tested_relationship": eligible[relation_id],
                "expected_response_shape": item.get("expected_response_shape", ""),
                "source_layer": item.get("source_layer", "course_core"),
                "teaching_evidence": {
                    "status": "demonstrated",
                    "explanation_locator": explanations[relation_id],
                    "explanation_summary": item.get("explanation_summary", ""),
                    "worked_example_locator": demonstrations[relation_id],
                    "worked_example_summary": item.get("worked_example_summary", ""),
                },
                "rubric": {
                    "criterion": item.get("rubric_criterion", ""),
                    "explicit_in_prompt": True,
                    "requires_untaught_inference": False,
                },
            }
        )
        for field in ("response_type", "options", "answer_key"):
            if field in item:
                built_actions[-1][field] = item[field]
    data: dict[str, Any] = {
        "contract_version": 1,
        "status": "draft",
        "exercise_kind": exercise_kind,
        "course_id": course_id,
        "lesson_id": lesson_id,
        "point_id": point_id,
        "exercise_set_id": str(spec.get("exercise_set_id", "")).strip(),
        "source_fingerprint": str(binding["source_fingerprint"]),
        "display": spec.get("display"),
        "scenario": spec.get("scenario", ""),
        "actions": built_actions,
        "audits": spec.get("audits"),
    }
    return data, blueprint


def inspect_delivery(data, lesson_text=None):
    warnings = []
    for action in data["actions"]:
        if lesson_text is not None:
            evidence = action["teaching_evidence"]
            excerpts = [evidence[k].strip() for k in ("explanation_summary", "worked_example_summary")]
            if len(set(excerpts)) != 2 or any(not s or s not in lesson_text for s in excerpts):
                raise ValueError(f"{action['id']}: missing distinct teaching and example excerpts")
        if action.get("response_type") != "single_choice":
            continue
        sizes = sorted((len(o["text"].strip()), o["id"]) for o in action["options"])
        if sizes[-1][0] > sizes[-2][0] and sizes[-1][1] == action["answer_key"]:
            warnings.append(f"{action['id']}: unique longest key; check specificity and distractors")
    return warnings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-dir", required=True, type=Path)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--progress", default="")
    parser.add_argument("--promote", action="store_true")
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--lesson-text", type=Path)
    parser.add_argument("--check-quality", action="store_true", help="Private preflight; no writes")
    args = parser.parse_args()
    if args.check_quality and (args.promote or args.render):
        parser.error("quality review is read-only")
    if args.render and not args.promote:
        parser.error("--render requires --promote")
    course_dir = args.course_dir.resolve()
    try:
        spec = load_spec(args.spec)
        data, blueprint = build_contract(course_dir, spec)
        exercise_set_id = str(data.get("exercise_set_id", "")).strip()
        output = args.output or (
            course_dir / "memory" / "exercise-contracts" / f"{exercise_set_id}.json"
        )
        if not output.is_absolute():
            output = course_dir / output
        output = output.resolve()
        contracts_dir = (course_dir / "memory" / "exercise-contracts").resolve()
        try:
            output.relative_to(contracts_dir)
        except ValueError:
            raise ValueError("output must stay under memory/exercise-contracts") from None
        if output.exists():
            existing = load_contract(output)
            if str(existing.get("status", "")).strip().lower() == "ready":
                raise ValueError(f"promoted exercise contract is immutable: {output}")
            if not args.force:
                raise ValueError(
                    f"draft exercise contract already exists; use --force only to replace that draft: {output}"
                )
        if args.promote:
            data["status"] = "ready"
            data["validated_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
            data["blueprint_sha256"] = file_sha256(blueprint)
        errors = validate_contract(data, require_ready=args.promote)
        if not errors:
            errors.extend(validate_blueprint_binding(data, blueprint, args.progress))
        if errors:
            raise ValueError("; ".join(errors))
        body = args.lesson_text.read_text(encoding="utf-8") if args.lesson_text else None
        warnings = inspect_delivery(data, body)
        if args.check_quality:
            print("\n".join(warnings) or "No unique longest key")
            return 0
        if warnings:
            print("Private review: possible choice length cues; check before delivery.", file=sys.stderr)
        atomic_write_text(output, json.dumps(data, ensure_ascii=False, indent=2))
        digest = contract_sha256(output)
        if args.render:
            print(f"Exercise contract promoted: {output}", file=sys.stderr)
            print(f"SHA256: {digest}", file=sys.stderr)
            print(render_contract(data), end="")
        else:
            state = "promoted" if args.promote else "drafted"
            print(f"Exercise contract {state}: {output}")
            print(f"SHA256: {digest}")
        return 0
    except (OSError, ValueError, PermissionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
