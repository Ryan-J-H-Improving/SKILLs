#!/usr/bin/env python3
"""Build or read a compact, hash-bound runtime view of one active lesson."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

from lesson_blueprints import validate_manifest
from resolve_course_workspace import fast_write_check
from validate_teaching_blueprint import (
    POINT_RE,
    parse_fields,
    point_field_records,
    validate_blueprint,
)
from workspace_common import (
    SKILL_VERSION,
    state_snapshot,
    active_blueprint_path,
    atomic_write_text,
    file_sha256,
    reference_mirror_write_error,
    relative_course_path,
    yaml_scalar_paths,
)


RUNTIME_SCHEMA_VERSION = 1


def runtime_path(course_dir: Path, lesson_id: str) -> Path:
    return course_dir / "indexes" / "runtime" / f"{lesson_id}.json"


def point_blocks(text: str) -> list[str]:
    matches = list(POINT_RE.finditer(text))
    blocks: list[str] = []
    for index, match in enumerate(matches):
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else text.find("## Three-Pass Validation", match.end())
        )
        if end < 0:
            end = len(text)
        blocks.append(text[match.start():end].strip())
    return blocks


def build_runtime(course_dir: Path) -> tuple[Path, dict[str, object]]:
    mirror_error = reference_mirror_write_error(course_dir)
    if mirror_error:
        raise ValueError("runtime preparation is blocked: " + mirror_error)
    manifest_errors = validate_manifest(course_dir)
    if manifest_errors:
        raise ValueError("lesson blueprint registry is invalid: " + "; ".join(manifest_errors))
    blueprint = active_blueprint_path(course_dir)
    blueprint_errors = validate_blueprint(blueprint)
    if blueprint_errors:
        raise ValueError("active lesson blueprint is invalid: " + "; ".join(blueprint_errors))

    metadata = yaml_scalar_paths(course_dir / "course.yml")
    lesson_id = metadata.get("teaching.blueprint.active_lesson_id", "").strip()
    if not lesson_id:
        raise ValueError("active lesson ID is missing from course.yml")
    text = blueprint.read_text(encoding="utf-8", errors="replace")
    global_fields = parse_fields(text.split("## Knowledge-Point Plan", 1)[0])
    records = point_field_records(text)
    blocks = point_blocks(text)
    points: list[dict[str, object]] = []
    for record, block in zip(records, blocks):
        number, total, title, fields = record
        points.append(
            {
                "number": number,
                "total": total,
                "title": title,
                "point_id": fields.get("Point ID", ""),
                "fields": fields,
                "blueprint_block": block,
            }
        )
    payload: dict[str, object] = {
        "runtime_schema_version": RUNTIME_SCHEMA_VERSION,
        "created_with_skill_version": SKILL_VERSION,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "course_id": metadata.get("course.course_instance_id", "") or course_dir.name,
        "lesson_id": lesson_id,
        "blueprint_path": relative_course_path(course_dir, blueprint),
        "blueprint_sha256": file_sha256(blueprint),
        "source_fingerprint": global_fields.get("Source fingerprint", ""),
        "point_count": len(points),
        "workload_plan": {name: global_fields.get(name, "") for name in (
            "Pacing policy", "Planned exercise sets", "Planned answer actions", "Grouping rationale", "Session plan"
        )},
        "points": points,
    }
    destination = runtime_path(course_dir, lesson_id)
    atomic_write_text(destination, json.dumps(payload, ensure_ascii=False, indent=2))
    return destination, payload


def load_runtime(course_dir: Path) -> tuple[Path, dict[str, object]]:
    mirror_error = reference_mirror_write_error(course_dir)
    if mirror_error:
        raise ValueError("formal lesson runtime use is blocked: " + mirror_error)
    metadata = yaml_scalar_paths(course_dir / "course.yml")
    lesson_id = metadata.get("teaching.blueprint.active_lesson_id", "").strip()
    path = runtime_path(course_dir, lesson_id)
    if not path.is_file():
        raise ValueError(f"lesson runtime is missing: {path}; run build first")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid lesson runtime JSON: {error}") from None
    if not isinstance(data, dict):
        raise ValueError("lesson runtime must contain one JSON object")
    if data.get("runtime_schema_version") != RUNTIME_SCHEMA_VERSION:
        raise ValueError("lesson runtime schema is stale; rebuild it")
    if data.get("created_with_skill_version") != SKILL_VERSION:
        raise ValueError("lesson runtime was created by a different skill version; rebuild it")
    blueprint = active_blueprint_path(course_dir)
    if str(data.get("blueprint_path", "")) != relative_course_path(course_dir, blueprint):
        raise ValueError("active lesson blueprint path changed; rebuild the runtime")
    if not blueprint.is_file() or data.get("blueprint_sha256") != file_sha256(blueprint):
        raise ValueError("active lesson blueprint hash changed; rebuild the runtime")
    return path, data


def turn_packet(course_dir: Path, requested: str = "", *, advance: bool = False) -> dict:
    """Read only. Take the authoritative slice directly, never trust a cached copy."""
    error = reference_mirror_write_error(course_dir)
    if error:
        raise ValueError(error)
    blueprint = active_blueprint_path(course_dir)
    errors = fast_write_check(course_dir)
    if errors:
        raise ValueError("; ".join(errors))
    metadata = yaml_scalar_paths(course_dir / "course.yml")
    body = blueprint.read_text(encoding="utf-8")
    records = list(point_field_records(body))
    state = (course_dir / "memory/learning-state.md").read_text(encoding="utf-8")
    snapshot = state_snapshot(state)
    fields = dict(re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", snapshot, re.M))
    digest = file_sha256(blueprint)
    if fields.get("Blueprint SHA256") != digest:
        raise ValueError("State and lesson disagree; resolve workspace first")
    current = fields.get("Point ID")
    ids = [r[3]["Point ID"] for r in records]
    # Some pre-start snapshots stored a completed count, not a cursor.
    prestart = (current == ids[0] and fields.get("Point status") == "not_started"
                and fields.get("Lesson progress") == f"0/{len(ids)}"
                and fields.get("Automatic advance") != "yes")
    if current not in ids or (not prestart and fields.get("Lesson progress") != f"{ids.index(current)+1}/{len(ids)}"):
        raise ValueError("Reconcile managed position with the lesson")
    if advance:
        if requested or fields.get("Automatic advance") != "yes" or fields.get("Exercise status") != "passed":
            raise ValueError("Next turn requires validated automatic advance")
        if current == ids[-1]:
            return {"lesson_boundary": True, "check_week_close": True, "last_point_id": current}
        requested = ids[ids.index(current) + 1]
    point_id = requested or current
    if point_id != current and (fields.get("Automatic advance") != "yes"
            or fields.get("Exercise status") != "passed"
            or ids[ids.index(current)+1:ids.index(current)+2] != [point_id]):
        raise ValueError("Only the current or authorized next point can be loaded")
    number, total, title, point = records[ids.index(point_id)]
    weak = course_dir / "memory/weak-points.md"
    sections = re.split(r"(?m)^### ", weak.read_text(encoding="utf-8")) if weak.is_file() else []
    dependency = point.get("Previous dependency", "")
    previous = records[ids.index(point_id)-1] if ids.index(point_id) else None
    prior_ids = set(re.findall(r"\b[a-zA-Z0-9_.-]+-p(?:oint-)?\d+\b", dependency))
    related = [s.strip()[:350] for s in sections[1:] if point_id in s or title.casefold() in s.casefold()
               or any(pid in s for pid in prior_ids)]
    return {
        "version": SKILL_VERSION, "blueprint_sha256": digest,
        "lesson_id": metadata.get("teaching.blueprint.active_lesson_id"),
        "reply_language": metadata.get("contracts.reply_language.value"),
        "note_language": metadata.get("contracts.note_language.value"),
        "profile": metadata.get("teaching.teaching_profile"),
        "source_fingerprint": metadata.get("teaching.blueprint.source_fingerprint"),
        "progress": f"{number}/{total}", "title": title,
        "state": {k: fields.get(k) for k in (
            "Current mode", "Point ID", "Point status", "Exercise status", "Exercise contract",
            "Exercise contract SHA256", "Blocking gaps", "Next action", "Learner load signal",
            "Automatic advance", "Remaining-lesson audit")},
        "weak_point_hints": related[-3:],
        "bridge": {
            "adjacent_topic_not_proof_of_learning": previous[2] if previous else None,
            "prerequisite_ids_to_check": sorted(prior_ids),
            "previous_question": previous[3].get("Course question") if previous else None,
        },
        "point": {k: v for k, v in point.items() if k not in ("Explanation mapping", "Demonstration mapping")},
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    packet = subparsers.add_parser("turn")
    packet.add_argument("--course-dir", required=True, type=Path)
    packet.add_argument("--point-id", default="")
    build_parser = subparsers.add_parser("build")
    build_parser.add_argument("--course-dir", required=True, type=Path)
    show_parser = subparsers.add_parser("show")
    show_parser.add_argument("--course-dir", required=True, type=Path)
    show_parser.add_argument("--point-id", required=True)
    show_parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()
    course_dir = args.course_dir.resolve()
    try:
        if args.command == "turn":
            print(json.dumps(turn_packet(course_dir, args.point_id), ensure_ascii=False))
            return 0
        if args.command == "build":
            path, data = build_runtime(course_dir)
            print(f"Lesson runtime prepared: {path}")
            print(f"Blueprint SHA256: {data['blueprint_sha256']}")
            print(f"Points: {data['point_count']}")
            return 0

        _, data = load_runtime(course_dir)
        points = data.get("points", [])
        point = next(
            (
                item
                for item in points
                if isinstance(item, dict) and item.get("point_id") == args.point_id
            ),
            None,
        )
        if point is None:
            raise ValueError(f"runtime has no point with Point ID {args.point_id!r}")
        if args.format == "json":
            print(json.dumps(point, ensure_ascii=False, indent=2))
        else:
            print(str(point["blueprint_block"]).rstrip())
        return 0
    except (OSError, ValueError, PermissionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
