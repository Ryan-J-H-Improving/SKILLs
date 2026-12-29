#!/usr/bin/env python3
"""Atomically upsert one managed knowledge-point block in an existing note surface."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from workspace_common import atomic_write_text, reference_mirror_write_error


POINT_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def project_root(course_dir: Path) -> Path:
    try:
        return course_dir.parents[2].resolve()
    except IndexError as error:
        raise ValueError("course directory is not inside .ai-course-tutor/courses") from error


def managed_markers(point_id: str) -> tuple[str, str]:
    return (
        f"<!-- course-grounded-tutor:study-point:{point_id}:start -->",
        f"<!-- course-grounded-tutor:study-point:{point_id}:end -->",
    )


def validate_selection(path: Path, point_id: str) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    required = {"schema_version", "kind", "locator", "selected_text", "point_id"}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("selection receipt must contain exactly: " + ", ".join(sorted(required)))
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("selection receipt schema_version must be 1")
    if data["kind"] not in ("user_highlight", "explicit_note_request"):
        raise ValueError("note capture requires a user_highlight or explicit_note_request")
    if data["point_id"] != point_id:
        raise ValueError("selection point_id does not match the requested note block")
    for field in ("locator", "selected_text"):
        value = data[field]
        if not isinstance(value, str) or not value.strip() or re.fullmatch(r"\s*<[^>]+>\s*", value):
            raise ValueError(f"selection {field} must record the actual learner selection or request")


def upsert_note(text: str, point_id: str, content: str, receipt_id: str = "") -> str:
    start, end = managed_markers(point_id)
    if "course-grounded-tutor:study-point:" in content:
        raise ValueError("content file must not contain managed study-point markers")
    if text.count(start) != text.count(end) or text.count(start) > 1 or text.find(start) > text.find(end):
        raise ValueError("ambiguous note markers; review the original before writing")
    if "course-grounded-tutor:capture:" in content:
        raise ValueError("reserved capture marker")
    marker = f"<!-- course-grounded-tutor:capture:{receipt_id} -->"
    entry = (marker + "\n" if receipt_id else "") + content.strip()
    block = f"{start}\n{entry}\n{end}"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    existing = pattern.search(text)
    if existing:
        if entry in existing.group() and (receipt_id or content.strip() in existing.group().splitlines()):
            return text
        if receipt_id and marker in existing.group():
            raise ValueError("selection already captured with other content; review changes")
        offset = existing.end() - len(end)
        return text[:offset] + "\n" + entry + "\n" + text[offset:]
    mistake_heading = re.search(r"(?mi)^##\s+(?:Mistake Review|错题整理|错题回顾)\s*$", text)
    if mistake_heading:
        prefix = text[:mistake_heading.start()].rstrip()
        suffix = text[mistake_heading.start():].lstrip()
        return f"{prefix}\n\n{block}\n\n{suffix}".rstrip() + "\n"
    return f"{text.rstrip()}\n\n{block}\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-dir", required=True, type=Path)
    parser.add_argument("--note", required=True, type=Path)
    parser.add_argument("--point-id", required=True)
    parser.add_argument("--content-file", required=True, type=Path)
    parser.add_argument("--selection-file", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    course_dir = args.course_dir.resolve()
    try:
        mirror_error = reference_mirror_write_error(course_dir)
        if mirror_error:
            raise ValueError("study-note update is blocked: " + mirror_error)
        if not POINT_ID_RE.fullmatch(args.point_id):
            raise ValueError("point-id must be a stable blueprint identifier")
        if args.selection_file is None:
            raise ValueError("note capture requires --selection-file recording the learner's highlight or explicit note request")
        selection = args.selection_file
        if not selection.is_absolute():
            selection = course_dir / selection
        selection = selection.resolve()
        try:
            selection.relative_to(project_root(course_dir))
        except ValueError:
            raise ValueError("selection receipt must stay inside the course project") from None
        validate_selection(selection, args.point_id)
        note = args.note
        if not note.is_absolute():
            note = course_dir / note
        note = note.resolve()
        try:
            note.relative_to(project_root(course_dir))
        except ValueError:
            raise ValueError("note must stay inside the course project") from None
        if not note.is_file():
            raise ValueError(
                "note surface does not exist; create and link new note surfaces through reviewed note maintenance"
            )
        content = args.content_file.read_text(encoding="utf-8")
        if not content.strip():
            raise ValueError("content file is empty")
        receipt_id = hashlib.sha256(json.dumps(json.loads(selection.read_text(encoding="utf-8")), sort_keys=True).encode()).hexdigest()
        original = note.read_bytes()
        updated = upsert_note(original.decode("utf-8"), args.point_id, content, receipt_id)
        if args.dry_run:
            print(f"Study-note upsert dry-run passed: {note}")
        else:
            if note.read_bytes() != original:
                raise ValueError("note changed during capture; reread it")
            if updated != original.decode("utf-8"):
                atomic_write_text(note, updated)
            print(f"Study-note point updated: {note}")
        return 0
    except (OSError, ValueError, PermissionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
