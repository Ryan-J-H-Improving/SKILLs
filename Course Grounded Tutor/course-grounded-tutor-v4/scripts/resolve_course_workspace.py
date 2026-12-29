#!/usr/bin/env python3
"""Resolve a discovered course path to its only writable canonical workspace."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from lesson_blueprints import validate_active_lesson
from validate_teaching_blueprint import validate_blueprint
from workspace_common import (
    WORKSPACE_SCHEMA_VERSION,
    WORKSPACE_ROLE_CANONICAL,
    WORKSPACE_ROLE_REFERENCE_MIRROR,
    active_blueprint_path,
    yaml_scalar_paths,
)


def resolve_course(course_dir: Path) -> tuple[Path, str, list[str]]:
    warnings: list[str] = []
    current = course_dir.resolve()
    seen: set[Path] = set()
    for _ in range(3):
        if current in seen:
            raise ValueError("workspace role path contains a cycle")
        seen.add(current)
        course_yml = current / "course.yml"
        if not course_yml.is_file():
            raise ValueError(f"course.yml is missing at {current}")
        metadata = yaml_scalar_paths(course_yml)
        role = metadata.get("workspace_role", WORKSPACE_ROLE_CANONICAL)
        if role == WORKSPACE_ROLE_CANONICAL:
            return current, role, warnings
        if role != WORKSPACE_ROLE_REFERENCE_MIRROR:
            raise ValueError(f"unsupported workspace_role {role!r}")
        canonical = metadata.get("canonical_course_dir", "").strip()
        if not canonical:
            raise ValueError("reference mirror does not record canonical_course_dir")
        warnings.append(f"resolved reference mirror {current} to {canonical}")
        current = Path(canonical).resolve()
    raise ValueError("workspace role path exceeds the supported mirror depth")


def fast_write_check(course_dir: Path) -> list[str]:
    """Check active teaching invariants without scanning notes or historical contracts."""
    errors: list[str] = []
    metadata = yaml_scalar_paths(course_dir / "course.yml")
    if metadata.get("workspace_role", WORKSPACE_ROLE_CANONICAL) != WORKSPACE_ROLE_CANONICAL:
        errors.append("resolved workspace is not canonical")
    if metadata.get("workspace_schema_version", "") != str(WORKSPACE_SCHEMA_VERSION):
        errors.append(
            f"workspace schema must be {WORKSPACE_SCHEMA_VERSION}"
        )
    if metadata.get("workspace_migration_status", "") not in {
        "complete",
        "not_required",
    }:
        errors.append("legacy workspace reconciliation is incomplete")
    registry_errors = validate_active_lesson(course_dir)
    if registry_errors:
        errors.append("lesson blueprint registry is invalid: " + "; ".join(registry_errors))
    blueprint = active_blueprint_path(course_dir)
    errors.extend(validate_blueprint(blueprint))
    if metadata.get("teaching.blueprint.status", "") != "ready":
        errors.append("course.yml does not record a promoted blueprint; teaching.blueprint.status must be ready")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-dir", required=True, type=Path)
    parser.add_argument("--require-ready", action="store_true")
    parser.add_argument(
        "--write-check",
        action="store_true",
        help="check only canonical, schema, migration, active manifest, and active blueprint invariants",
    )
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--turn", action="store_true", help="require ready and include the active teaching packet in JSON")
    args = parser.parse_args()
    if args.turn and args.write_check:
        parser.error("--turn requires a full audit")
    try:
        canonical, role, warnings = resolve_course(args.course_dir)
    except ValueError as error:
        parser.error(str(error))
    if args.write_check:
        errors = fast_write_check(canonical)
        report = {
            "status": "ready" if not errors else "invalid",
            "allowed_mode": "formal_teaching" if not errors else "limited_clarification_only",
        }
        if errors:
            parser.error("canonical workspace failed write check: " + "; ".join(errors))
    else:
        from audit_course_workspace import audit_course
        report = audit_course(canonical)
        if (args.turn or args.require_ready) and report["status"] != "ready":
            parser.error(
                f"canonical workspace is not ready: {report['status']} at {canonical}"
            )
    result = {
        "requested_course_dir": str(args.course_dir.resolve()),
        "canonical_course_dir": str(canonical),
        "workspace_role": role,
        "status": report["status"],
        "allowed_mode": report["allowed_mode"],
        "warnings": warnings,
    }
    if args.turn:
        from prepare_lesson_runtime import turn_packet
        try:
            result["turn"] = turn_packet(canonical)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
    if args.json or args.turn:
        print(json.dumps(result, ensure_ascii=False, indent=None if args.turn else 2))
    else:
        print(f"Canonical course directory: {canonical}")
        print(f"Status: {report['status']}")
        for warning in warnings:
            print(f"WARNING: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
