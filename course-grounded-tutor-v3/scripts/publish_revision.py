"""Publish one short, topic-ordered semester digest without writing learning state."""
import argparse
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote

from workspace_common import atomic_write_text, yaml_scalar_paths


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def publish(course, body, apply=False):
    course = course.resolve()
    if course.parent.name != "courses" or course.parent.parent.name != ".ai-course-tutor":
        raise ValueError("expected a project-local course")
    metadata = yaml_scalar_paths(course / "course.yml")
    if metadata.get("workspace_role", "canonical") != "canonical" or metadata.get(
        "workspace_migration_status") not in ("complete", "not_required"):
        raise ValueError("requires reconciled canonical workspace")
    root = course.parents[2]
    target = root / (course.name + "-semester-review.md")
    if target.is_symlink():
        raise ValueError("unexpected linked destination")
    body = body.strip().replace("\r\n", "\n")
    if not body.startswith("# ") or len(body) > 6500 or body.count("\n## ") > 14:
        raise ValueError("use one title, <=14 sections and <=6500 characters including links")
    def topics(text):
        return re.findall(r"^<!-- topic:([a-z0-9-]+) -->$", text, re.M)
    ids = topics(body)
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("need distinct stable topic markers")
    for part in re.split(r"(?m)^<!-- topic:[a-z0-9-]+ -->$", body)[1:]:
        if not part.strip().startswith("## ") or "**" not in part or not re.search(r"\]\(<[^>]+>\)", part):
            raise ValueError("each topic requires a heading, emphasis and a local source link")
    for ref in re.findall(r"\]\(<([^>]+)>\)", body):
        rel = Path(unquote(ref.split("#", 1)[0]))
        if rel.is_absolute() or rel.drive or rel.root:
            raise ValueError("only project-relative links")
        path = (root / rel).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f"missing or out-of-project source: {ref}")
    old = target.read_bytes() if target.exists() else None
    if old is not None:
        header, _, prior = old.decode("utf-8").partition("\n")
        if header != f"<!-- semester-review:{digest(prior.strip())} -->":
            raise ValueError("manual edits detected; preserve and reconcile with learner")
        if set(topics(prior)) - set(ids):
            raise ValueError("missing earlier topics; merge in place using stable topic IDs")
        if prior.strip() == body:
            return target
    if apply:
        if (target.read_bytes() if target.exists() else None) != old:
            raise ValueError("concurrent edit; reread the digest")
        atomic_write_text(target, f"<!-- semester-review:{digest(body)} -->\n{body}")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-dir", type=Path, required=True)
    parser.add_argument("--draft", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        print("Published:" if args.apply else "Preview:",
              publish(args.course_dir, args.draft.read_text(encoding="utf-8-sig"), args.apply))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
