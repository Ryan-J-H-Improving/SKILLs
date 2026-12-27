#!/usr/bin/env python3
"""Shared workspace schema, hashing, and atomic-write helpers."""

from __future__ import annotations

import hashlib
from functools import lru_cache
import os
import re
import tempfile
from pathlib import Path


WORKSPACE_SCHEMA_VERSION = 2
SKILL_VERSION = "4.0.0"
BLUEPRINT_VERSION = "3.1"
BLUEPRINT_MANIFEST_VERSION = 1
WORKSPACE_ROLE_CANONICAL = "canonical"
WORKSPACE_ROLE_REFERENCE_MIRROR = "reference_mirror"
MIRROR_MODE_POINTER_ONLY = "pointer_only"
MIRROR_MODE_SNAPSHOT = "snapshot"
WORKSPACE_ROLES = {
    WORKSPACE_ROLE_CANONICAL,
    WORKSPACE_ROLE_REFERENCE_MIRROR,
}
COURSE_FIELD_RE = re.compile(r"^(\s*)([A-Za-z0-9_]+):\s*(.*)$")


STATE_START = "<!-- course-grounded-tutor:current-state:start -->"
STATE_END = "<!-- course-grounded-tutor:current-state:end -->"


def state_snapshot(text: str) -> str:
    """History outside the sole current-state block is never current evidence."""
    if text.count(STATE_START) != 1 or text.count(STATE_END) != 1 or text.index(STATE_START) > text.index(STATE_END):
        raise ValueError("Need one managed state; resolve workspace first")
    return text.partition(STATE_START)[2].partition(STATE_END)[0]


def workspace_role(course_dir: Path) -> str:
    course_yml = course_dir / "course.yml"
    if not course_yml.is_file():
        return WORKSPACE_ROLE_CANONICAL
    return yaml_scalar_paths(course_yml).get(
        "workspace_role", WORKSPACE_ROLE_CANONICAL
    )


def find_course_dir(path: Path) -> Path | None:
    """Find the nearest course workspace that owns path."""
    candidate = path if path.is_dir() else path.parent
    for directory in (candidate, *candidate.parents):
        if (directory / "course.yml").is_file():
            return directory
    return None


def active_blueprint_path(course_dir: Path) -> Path:
    """Resolve the active lesson blueprint declared by course.yml."""
    metadata = yaml_scalar_paths(course_dir / "course.yml")
    raw_path = metadata.get(
        "teaching.blueprint.path", "indexes/teaching-blueprint.md"
    ).strip()
    path = Path(raw_path)
    if not path.is_absolute():
        path = course_dir / path
    return path.resolve()


def relative_course_path(course_dir: Path, path: Path) -> str:
    """Return one portable, forward-slash path contained by course_dir."""
    resolved_course = course_dir.resolve()
    resolved_path = path.resolve()
    try:
        return resolved_path.relative_to(resolved_course).as_posix()
    except ValueError as error:
        raise ValueError(f"path is outside the course workspace: {path}") from error


def lesson_id_from_point_id(point_id: str) -> str:
    """Derive the stable lesson prefix from a point identifier."""
    match = re.fullmatch(r"(.+?)-(?:point-)?p?(\d+)", point_id.strip(), re.IGNORECASE)
    if match:
        return match.group(1)
    match = re.fullmatch(r"(.+?)-point-(\d+)", point_id.strip(), re.IGNORECASE)
    return match.group(1) if match else ""


def reference_mirror_write_error(course_dir: Path) -> str:
    course_yml = course_dir / "course.yml"
    if not course_yml.is_file():
        return ""
    metadata = yaml_scalar_paths(course_yml)
    if (
        metadata.get("workspace_role", WORKSPACE_ROLE_CANONICAL)
        != WORKSPACE_ROLE_REFERENCE_MIRROR
    ):
        return ""
    canonical = metadata.get("canonical_course_dir", "").strip()
    destination = canonical or "the canonical course directory recorded in course.yml"
    return (
        "reference mirrors are read-only and cannot create teaching evidence; "
        f"use the canonical workspace at {destination}"
    )


def course_write_error(path: Path) -> str:
    """Return an error when path belongs to a read-only course mirror."""
    course_dir = find_course_dir(path)
    return reference_mirror_write_error(course_dir) if course_dir else ""


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def atomic_write_text(
    path: Path, text: str, *, allow_reference_mirror: bool = False
) -> None:
    if not allow_reference_mirror:
        mirror_error = course_write_error(path)
        if mirror_error:
            raise PermissionError(mirror_error)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = text.rstrip() + "\n"
    descriptor, temporary_name = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    temporary_path = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_path, path)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


def yaml_scalar_paths(path: Path) -> dict[str, str]:
    """Read scalar YAML paths needed by the workspace without a YAML dependency."""
    return _scalar_fields(path.read_bytes()).copy()


@lru_cache(maxsize=16)
def _scalar_fields(raw: bytes) -> dict[str, str]:
    fields: dict[str, str] = {}
    stack: list[tuple[int, str]] = []
    for line in raw.decode("utf-8-sig", errors="replace").splitlines():
        match = COURSE_FIELD_RE.match(line)
        if not match:
            continue
        indent = len(match.group(1).replace("\t", "    "))
        key = match.group(2)
        raw_value = match.group(3).strip()
        while stack and stack[-1][0] >= indent:
            stack.pop()
        dotted = ".".join([item[1] for item in stack] + [key])
        if raw_value:
            fields[dotted] = raw_value.strip('"').strip("'")
        else:
            stack.append((indent, key))
    return fields


def set_yaml_scalar(text: str, dotted_path: str, rendered_value: str) -> str:
    """Replace a scalar or insert its missing mapping path without flattening YAML."""
    target = dotted_path.split(".")
    lines = text.splitlines()
    stack: list[tuple[int, str]] = []
    containers: dict[tuple[str, ...], tuple[int, int]] = {}
    for index, line in enumerate(lines):
        match = COURSE_FIELD_RE.match(line)
        if not match:
            continue
        indent_text, key, raw_value = match.groups()
        indent = len(indent_text.replace("\t", "    "))
        while stack and stack[-1][0] >= indent:
            stack.pop()
        current = [item[1] for item in stack] + [key]
        if current == target:
            lines[index] = f"{indent_text}{key}: {rendered_value}"
            return "\n".join(lines).rstrip() + "\n"
        if not raw_value.strip():
            stack.append((indent, key))
            containers[tuple(current)] = (index, indent)

    if len(target) == 1:
        return f"{target[0]}: {rendered_value}\n" + "\n".join(lines).rstrip() + "\n"

    prefix_length = 0
    parent_index = -1
    parent_indent = -2
    for length in range(len(target) - 1, 0, -1):
        container = containers.get(tuple(target[:length]))
        if container:
            prefix_length = length
            parent_index, parent_indent = container
            break
    if parent_index < 0:
        raise ValueError(f"YAML parent path not found: {'.'.join(target[:-1])}")

    insert_at = len(lines)
    for index in range(parent_index + 1, len(lines)):
        match = COURSE_FIELD_RE.match(lines[index])
        if not match:
            continue
        indent = len(match.group(1).replace("\t", "    "))
        if indent <= parent_indent:
            insert_at = index
            break

    indent = parent_indent + 2
    additions: list[str] = []
    for key in target[prefix_length:-1]:
        additions.append(" " * indent + f"{key}:")
        indent += 2
    additions.append(" " * indent + f"{target[-1]}: {rendered_value}")
    lines[insert_at:insert_at] = additions
    return "\n".join(lines).rstrip() + "\n"
