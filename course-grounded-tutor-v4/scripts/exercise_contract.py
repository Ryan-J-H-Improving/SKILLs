#!/usr/bin/env python3
"""Validate and render deterministic tutoring exercise contracts."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


CONTRACT_VERSION = 1
READY_STATUS = "ready"
ACTION_ID_RE = re.compile(r"^A([1-9][0-9]*)$")
RELATION_ID_RE = re.compile(r"^R([1-9][0-9]*)$")
STABLE_POINT_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
MULTILINE_REQUEST_RE = re.compile(r"(?m)^\s*(?:[-*]|\d+[.)])\s+")
EXPLICIT_MULTI_REQUEST_RE = re.compile(
    r"(?:\b(?:and then|as well as)\b|并且|并分别|以及分别|；|;)",
    re.IGNORECASE,
)
SECOND_REQUEST_RE = re.compile(
    r"(?:\bwhy\b|\bgive (?:a|one|the) reason\b|\bjustify\b|"
    r"为什么|说明理由|解释理由|并说明|并解释|并给出)",
    re.IGNORECASE,
)
CHOICE_FIELDS = {"options", "answer_key"}

ACTION_LIMITS = {
    "learning_post_point": (1, 5),
    "learning_targeted_repair": (1, 3),
    "exam_review": (3, 15),
    "cold_diagnostic": (1, 15),
}

REQUIRED_AUDITS = {
    "teaching_evidence",
    "atomicity_and_load",
    "question_rubric_symmetry",
}

ALLOWED_OPERATIONS = {
    "apply",
    "calculate",
    "classify",
    "compare",
    "construct",
    "correct",
    "design",
    "explain",
    "identify",
    "interpret",
    "justify",
    "select",
    "trace",
}


# Only fixed UI strings are translated. Never translate a learner's code or course notation.
EXERCISE_LABELS = {
    "en": ("Exercise set", "Atomic answer actions"),
    "zh": ("练习编号", "作答项数"),
    "zh-hant": ("練習編號", "作答項數"),
    "ja": ("問題セット", "解答項目数"),
    "ko": ("연습 세트", "답변 항목 수"),
    "es": ("Serie de ejercicios", "Respuestas requeridas"),
}


def display_locale(value: str) -> str:
    code = value.strip().casefold().replace("_", "-")
    if code.startswith(("zh-hant", "zh-tw", "zh-hk", "zh-mo")) or code in {"繁體中文", "traditional chinese"}:
        return "zh-hant"
    primary = code.partition("-")[0]
    if primary in EXERCISE_LABELS:
        return primary
    return {"中文": "zh", "简体中文": "zh", "chinese": "zh", "simplified chinese": "zh",
            "日本語": "ja", "japanese": "ja", "한국어": "ko", "korean": "ko",
            "español": "es", "spanish": "es"}.get(code, "en")


def load_contract(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"exercise contract not found: {path}") from None
    except json.JSONDecodeError as error:
        raise ValueError(
            f"invalid exercise contract JSON at line {error.lineno}: {error.msg}"
        ) from None
    if not isinstance(data, dict):
        raise ValueError("exercise contract root must be an object")
    return data


def contract_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _canonical(value: Any) -> str:
    return " ".join(str(value).split()).casefold()


def _audit_result(value: Any) -> str:
    if isinstance(value, dict):
        return str(value.get("result", "")).strip().lower()
    return str(value).strip().lower()


def _choice_errors(action: dict[str, Any], prefix: str) -> list[str]:
    response_type = action.get("response_type", "short_answer")
    if not isinstance(response_type, str) or response_type not in {"short_answer", "single_choice"}:
        return [f"{prefix} response_type must be short_answer or single_choice"]
    if response_type == "short_answer":
        return [f"{prefix} choice fields require response_type single_choice"] if CHOICE_FIELDS & action.keys() else []
    errors: list[str] = []
    options = action.get("options")
    if not isinstance(options, list) or not 3 <= len(options) <= 5:
        return [f"{prefix} single_choice requires 3-5 options"]
    texts: set[str] = set()
    ids: list[str] = []
    for index, option in enumerate(options):
        label = chr(ord("A") + index)
        if not isinstance(option, dict) or set(option) != {"id", "text"}:
            errors.append(f"{prefix} option {label} requires only id and text")
            continue
        if option["id"] != label:
            errors.append(f"{prefix} option IDs must be consecutive A, B, C, ...")
        ids.append(str(option["id"]))
        value = option["text"]
        if not _nonempty(value) or "\n" in str(value) or "\r" in str(value):
            errors.append(f"{prefix} option {label} must be nonempty single-line text")
            continue
        text = str(value)
        visible = re.sub(r"`[^`]+`", "", text)
        if any(mark in visible for mark in ("**", "__")) or re.search(r"</?[A-Za-z][^>]*>", text):
            errors.append(f"{prefix} option {label} may not contain emphasis or HTML cues")
        normalized = _canonical(text)
        if normalized in texts:
            errors.append(f"{prefix} options must have distinct text")
        texts.add(normalized)
    key = action.get("answer_key")
    if not isinstance(key, str) or key not in ids:
        errors.append(f"{prefix} answer_key must name exactly one existing option")
    return errors


def validate_contract(
    data: dict[str, Any], require_ready: bool = True
) -> list[str]:
    errors: list[str] = []

    if data.get("contract_version") != CONTRACT_VERSION:
        errors.append(f"contract_version must be {CONTRACT_VERSION}")
    status = str(data.get("status", "")).lower()
    if require_ready and status != READY_STATUS:
        errors.append("status must be ready")
    if not require_ready and status not in {"draft", READY_STATUS}:
        errors.append("status must be draft or ready before promotion")

    kind = str(data.get("exercise_kind", ""))
    if kind not in ACTION_LIMITS:
        errors.append(
            "exercise_kind must be one of: " + ", ".join(sorted(ACTION_LIMITS))
        )

    for field in [
        "course_id",
        "lesson_id",
        "point_id",
        "exercise_set_id",
        "source_fingerprint",
    ]:
        if not _nonempty(data.get(field)):
            errors.append(f"{field} is required")

    point_id = str(data.get("point_id", "")).strip()
    if point_id and not STABLE_POINT_ID_RE.fullmatch(point_id):
        errors.append(
            "point_id must be a stable blueprint identifier, not a progress fraction like 2/10"
        )

    display = data.get("display")
    if not isinstance(display, dict):
        errors.append("display must be an object")
    else:
        if not _nonempty(display.get("title")):
            errors.append("display.title is required")
        if not _nonempty(display.get("answer_instruction")):
            errors.append("display.answer_instruction is required")

    scenario = data.get("scenario", "")
    if scenario is not None and not isinstance(scenario, str):
        errors.append("scenario must be a string")
    elif isinstance(scenario, str):
        if "?" in scenario or "？" in scenario:
            errors.append("scenario may contain facts only, not answer requests")
        if MULTILINE_REQUEST_RE.search(scenario):
            errors.append("scenario may not hide numbered or bulleted answer requests")

    actions = data.get("actions")
    if not isinstance(actions, list):
        errors.append("actions must be an array")
        actions = []

    if kind in ACTION_LIMITS:
        minimum, maximum = ACTION_LIMITS[kind]
        if not minimum <= len(actions) <= maximum:
            errors.append(
                f"{kind} requires {minimum}-{maximum} atomic actions; found {len(actions)}"
            )

    seen_ids: set[str] = set()
    for index, action in enumerate(actions, start=1):
        prefix = f"action {index}"
        if not isinstance(action, dict):
            errors.append(f"{prefix} must be an object")
            continue

        errors.extend(_choice_errors(action, prefix))

        action_id = str(action.get("id", ""))
        expected_id = f"A{index}"
        if not ACTION_ID_RE.fullmatch(action_id):
            errors.append(f"{prefix} id must use A1, A2, ...")
        elif action_id != expected_id:
            errors.append(f"{prefix} id must be {expected_id}")
        if action_id in seen_ids:
            errors.append(f"duplicate action id: {action_id}")
        seen_ids.add(action_id)

        relation_id = str(action.get("relation_id", ""))
        if not RELATION_ID_RE.fullmatch(relation_id):
            errors.append(f"{prefix} relation_id must use R1, R2, ...")

        operation = str(action.get("operation", "")).strip().lower()
        if operation not in ALLOWED_OPERATIONS:
            errors.append(
                f"{prefix} operation must be one of: "
                + ", ".join(sorted(ALLOWED_OPERATIONS))
            )

        prompt = action.get("prompt")
        if not _nonempty(prompt):
            errors.append(f"{prefix} prompt is required")
        else:
            prompt_text = str(prompt).strip()
            if "\n" in prompt_text or "\r" in prompt_text:
                errors.append(f"{prefix} prompt must be one line and one answer request")
            if sum(prompt_text.count(mark) for mark in ["?", "？"]) > 1:
                errors.append(f"{prefix} prompt contains multiple questions")
            if EXPLICIT_MULTI_REQUEST_RE.search(prompt_text):
                errors.append(f"{prefix} prompt appears to combine multiple requests")
            if operation not in {"explain", "justify"} and SECOND_REQUEST_RE.search(
                prompt_text
            ):
                errors.append(
                    f"{prefix} prompt adds a reason/explanation to another action; split it"
                )

        stimulus = action.get("stimulus", "")
        if stimulus is not None and not isinstance(stimulus, str):
            errors.append(f"{prefix} stimulus must be a string")
        elif isinstance(stimulus, str) and ("?" in stimulus or "？" in stimulus):
            errors.append(f"{prefix} stimulus may contain facts only")

        if not _nonempty(action.get("tested_relationship")):
            errors.append(f"{prefix} tested_relationship is required")
        if not _nonempty(action.get("expected_response_shape")):
            errors.append(f"{prefix} expected_response_shape is required")
        if not _nonempty(action.get("source_layer")):
            errors.append(f"{prefix} source_layer is required")

        evidence = action.get("teaching_evidence")
        if not isinstance(evidence, dict):
            errors.append(f"{prefix} teaching_evidence must be an object")
        else:
            if str(evidence.get("status", "")).lower() != "demonstrated":
                errors.append(f"{prefix} teaching evidence status must be demonstrated")
            for field in [
                "explanation_locator",
                "explanation_summary",
                "worked_example_locator",
                "worked_example_summary",
            ]:
                if not _nonempty(evidence.get(field)):
                    errors.append(f"{prefix} teaching_evidence.{field} is required")

        rubric = action.get("rubric")
        if not isinstance(rubric, dict):
            errors.append(f"{prefix} rubric must be an object")
        else:
            if not _nonempty(rubric.get("criterion")):
                errors.append(f"{prefix} rubric.criterion is required")
            if rubric.get("explicit_in_prompt") is not True:
                errors.append(f"{prefix} rubric must be explicit in the prompt")
            if rubric.get("requires_untaught_inference") is not False:
                errors.append(
                    f"{prefix} rubric requires_untaught_inference must be false"
                )

    audits = data.get("audits")
    if not isinstance(audits, dict):
        errors.append("audits must be an object")
    else:
        missing_audits = REQUIRED_AUDITS - audits.keys()
        if missing_audits:
            errors.append("missing audits: " + ", ".join(sorted(missing_audits)))
        for name in REQUIRED_AUDITS & audits.keys():
            value = audits[name]
            if _audit_result(value) != "pass":
                errors.append(f"audit {name} must be pass")
            if isinstance(value, dict) and not _nonempty(value.get("evidence")):
                errors.append(f"audit {name} requires independent evidence")

    return errors


def validate_contract_file(
    path: Path, require_ready: bool = True
) -> tuple[dict[str, Any], list[str]]:
    try:
        data = load_contract(path)
    except ValueError as error:
        return {}, [str(error)]
    return data, validate_contract(data, require_ready=require_ready)


def validate_blueprint_binding(
    data: dict[str, Any], blueprint_path: Path, progress: str = ""
) -> list[str]:
    """Verify that an internally valid contract is authorized by the blueprint."""
    if not blueprint_path.is_file():
        return [f"blueprint: blueprint not found: {blueprint_path}"]
    return validate_binding_bytes(data, blueprint_path.read_bytes(), progress)


def validate_binding_bytes(data: dict[str, Any], raw: bytes, progress: str = "") -> list[str]:
    """Bind content, position and digest to the same immutable read."""
    from validate_teaching_blueprint import point_binding, validate_bytes

    blueprint_errors = validate_bytes(raw, progress)
    if blueprint_errors:
        return [f"blueprint: {error}" for error in blueprint_errors]

    point_id = str(data.get("point_id", "")).strip()
    binding = point_binding(raw, point_id)
    if binding is None:
        return [f"blueprint has no point with Point ID {point_id!r}"]

    errors: list[str] = []
    declared_blueprint_hash = str(data.get("blueprint_sha256", "")).strip()
    if declared_blueprint_hash:
        actual_blueprint_hash = hashlib.sha256(raw).hexdigest()
        if declared_blueprint_hash != actual_blueprint_hash:
            errors.append(
                "blueprint SHA256 differs from the contract's promoted blueprint"
            )
    blueprint_fingerprint = str(binding["source_fingerprint"]).strip()
    contract_fingerprint = str(data.get("source_fingerprint", "")).strip()
    if blueprint_fingerprint != contract_fingerprint:
        errors.append(
            "source fingerprint differs between blueprint and contract: "
            f"{blueprint_fingerprint!r} != {contract_fingerprint!r}"
        )

    if progress and progress.strip() != binding["progress"]:
        errors.append(f"Point ID {point_id} requires progress {binding['progress']}")
    eligible = dict(binding["eligible_relationships"])
    explanation_mapping = dict(binding["explanation_mapping"])
    demonstration_mapping = dict(binding["demonstration_mapping"])
    planned = dict(binding["action_mapping"])
    if binding.get("pacing_policy") == "grouped-v1" and data.get("exercise_kind") == "learning_post_point":
        supplied = {str(action.get("id", "")) for action in data.get("actions", []) if isinstance(action, dict)}
        if supplied != set(planned):
            errors.append("post-point action IDs must exactly match the blueprint plan; do not omit planned coverage or add hidden load")
    for action in data.get("actions", []):
        if not isinstance(action, dict):
            continue
        action_id = str(action.get("id", ""))
        relation_id = str(action.get("relation_id", ""))
        if relation_id not in eligible:
            errors.append(
                f"{action_id} uses {relation_id}, which is not eligible in blueprint point {point_id}"
            )
        if relation_id not in demonstration_mapping:
            errors.append(
                f"{action_id} uses {relation_id}, which lacks blueprint demonstration evidence"
            )
        canonical_relationship = eligible.get(relation_id, "")
        if canonical_relationship and _canonical(action.get("tested_relationship", "")) != _canonical(
            canonical_relationship
        ):
            errors.append(
                f"{action_id} tested_relationship does not match blueprint {relation_id} meaning"
            )
        evidence = action.get("teaching_evidence")
        if isinstance(evidence, dict):
            explanation_locator = explanation_mapping.get(relation_id, "")
            if explanation_locator and _canonical(
                evidence.get("explanation_locator", "")
            ) != _canonical(explanation_locator):
                errors.append(
                    f"{action_id} explanation locator does not match blueprint {relation_id} mapping"
                )
            demonstration_locator = demonstration_mapping.get(relation_id, "")
            if demonstration_locator and _canonical(
                evidence.get("worked_example_locator", "")
            ) != _canonical(demonstration_locator):
                errors.append(
                    f"{action_id} worked-example locator does not match blueprint {relation_id} mapping"
                )
        if data.get("exercise_kind") == "learning_post_point":
            planned_relation = planned.get(action_id)
            if planned_relation != relation_id:
                errors.append(
                    f"{action_id} -> {relation_id} does not match blueprint plan "
                    f"{action_id} -> {planned_relation or '<missing>'}"
                )
    return errors


def print_exercise(data: dict[str, Any]) -> None:
    """Use UTF-8 for redirected output even on hosts with a legacy code page."""
    import sys
    if not sys.stdout.isatty() and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(render_contract(data), end="")


def render_contract(data: dict[str, Any]) -> str:
    errors = validate_contract(data)
    if errors:
        raise ValueError("cannot render invalid exercise contract: " + "; ".join(errors))

    display = data["display"]
    actions = data["actions"]
    set_label, count_label = EXERCISE_LABELS[display_locale(str(display.get("locale", "en")))]
    lines = [str(display["title"]).strip(), "", f"{set_label}: {data['exercise_set_id']}", ""]
    scenario = str(data.get("scenario", "")).strip()
    if scenario:
        has_choices = any(action.get("response_type") == "single_choice" for action in actions)
        lines.extend([_bold(scenario) if has_choices else scenario, ""])
    lines.append(f"{count_label}: {len(actions)}")
    lines.append("")
    for index, action in enumerate(actions, start=1):
        stimulus = str(action.get("stimulus", "")).strip()
        if action.get("response_type") == "single_choice":
            lines.extend([f"### {index}. {_bold(str(action['prompt']).strip())}", ""])
            if stimulus:
                lines.extend([_bold(stimulus), ""])
            for option in action["options"]:
                lines.extend([f"- **{option['id']}. {option['text'].strip()}**", ""])
            continue
        if stimulus:
            lines.extend([f"{index}. {stimulus}", ""])
            lines.append(f"   {str(action['prompt']).strip()}")
        else:
            lines.append(f"{index}. {str(action['prompt']).strip()}")
        lines.append("")
    lines.append(str(display["answer_instruction"]).strip())
    return "\n".join(lines).rstrip() + "\n"


def _bold(text: str) -> str:
    # The whole factual premise stays visible, including qualifiers and negations.
    parts = (p.strip() for p in text.split("\n\n"))
    return "\n\n".join(p if p.startswith("**") and p.endswith("**") else f"**{p}**"
                        for p in parts if p)
