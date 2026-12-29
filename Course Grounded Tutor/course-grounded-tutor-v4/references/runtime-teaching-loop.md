# Runtime teaching loop

## Open or recover

Run once after discovery, on session start, context/model recovery, changed inputs or failed validation:

```bash
python scripts/resolve_course_workspace.py --course-dir <discovered> --turn
```

This resolves mirrors, audits, requires ready and returns canonical path plus turn. Treat output as private; only use the returned canonical directory. On failure inspect the report, preserve progress, allow explicit local clarification only and follow migration-and-lightweight-mode.md. Note warnings alone never block. Do not start C2C or contact ChatGPT on this path.

Use the returned languages, profile and constraints. If missing, read the course contract. A confirmed identity comprises course, skill version, lesson, blueprint path/hash and source fingerprint. Reuse the packet while unchanged. For a fresh point inside the session:

```bash
python scripts/prepare_lesson_runtime.py turn --course-dir <canonical> [--point-id <authorized-next>]
```

The saved position can describe the previously completed point. Check next action, pending exercise, pauses, blocking gaps and the last visible delivery. Never infer completion from the numerator. If a reply was interrupted, use only relevant turns and the issued contract to resume, not the whole log. Do not replay delivered text. Cached build/show is optional for full locator inspection, never a prerequisite. Reopen exact sources for formulas, quotations, conflicts, coarse records, visuals and learner challenges.

## Teach one decision

Show lesson and current/total at the start and substantial transitions, with progress evidence separate. Connect the last verified decision to its limitation and the new question. Follow the teacher's bridge. When the topic is independent, state its purpose instead of inventing a connection. Explain terms through a case before formal compression. Teach ordered subtopics fully and demonstrate the whole operation, including how to read a necessary figure. Keep course symbols and the learner's correct wording.

Adjacent topics and weakness hints are leads, not evidence. When relevant, check a previously corrected relationship against actual teaching. Demonstrate any new synthesis. Reuse it within one mapped decision or plausible distractor, never a bonus question, hidden criterion or unscheduled change to an issued set. Without a mapping, use it only in explanation. Skip extra retrieval when confused or tired.

## One exercise, one delivery

Prepare one set against the final teaching body. Every classification, reason, calculation or other requested output counts separately. No readiness quiz. Check actual coverage including distractors, load and rubric symmetry independently. No cloned examples with swapped numbers. Default to single choice unless explicitly changed. Emphasize the whole question and necessary facts including negations, units and order. Question first, equally styled options on separate spaced lines. Do not cue by length or demand a justification after selection.

Use `assets/exercise-spec.json.template` and the exercise contract protocol. For risky integrations, prior gaps or interrupted delivery use literal teaching and example excerpts with --lesson-text. Use --check-quality privately for uncertain distractors. Otherwise directly:

```bash
python scripts/build_exercise_contract.py --course-dir <canonical> --spec <spec.json> --progress <current/total> --promote --render
```

Display stdout verbatim with the explanation once in the final answer, not commentary. Never expose keys or internal checks. Preserve set ID. Reuse `scripts/render_exercise_contract.py` only for validated existing sets. Never silently edit an issued quiz.

## Mark and resume

Bind replies to what was visible by set ID, explicit reference or reliable delivery order. Never match by key. Deduplicate only by stable message ID. If ambiguous, clarify once with topic labels. A repeated ambiguous answer is a delivery issue: suspend scoring, no weakness or repeated prompts. Queued continue means pacing only. Do not reopen resolved sets.

- Compare each action with the actual teaching turn. If something appeared suddenly, stop questions and check adjacent slides and transcript. Withdraw uncovered actions without penalty, correct downstream records and repair locally. Two tutor gaps in one lesson require auditing every remaining dependency and total before resuming.
- Mark only demonstrated reasoning. Harmless wording gets a brief correction. A real error gets a **red and bold corrected rule** (bold labeled fallback), concise explanation and one different targeted repair. On another failure ask for the learner's mental model. No automatic mastery from a correction.
- No numeric grades in ordinary learning unless requested. Reuse valid spontaneous evidence; skipped practice remains taught. Correct completed work with no unresolved issue becomes practiced. Choices alone never certify independent mastery. Advance directly unless paused, fatigued or a consequential decision remains. No continuation prompt.

Write meaningful milestones only via `scripts/update_learning_state.py --state-json <update.json>` using `assets/state-update.json.template`. Record issued contract, exact evidence and genuine weak points; keep teaching evidence separate from learner notes. Append --next-turn only for authorized automatic advancement. On saved=true use the returned point directly. On resume_required reopen without repeating the write. A lesson_boundary calls for checking remaining labs and week close, not automatic mastery or a new week's position. No full audit, cache rebuild, course-map rewrite or historical scan per answer.
