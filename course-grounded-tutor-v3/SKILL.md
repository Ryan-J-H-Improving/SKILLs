---
name: course-grounded-tutor-v3
description: Teach and review a course from lecture PDFs, transcripts, school questions, exams, datasets, and personalized learning memory. Use when an agent should identify the course from supplied materials, preserve locked language and course notation, follow validated lesson blueprints, prevent questions from testing untaught content, maintain cross-chat continuity, and optionally delegate high-cost source synthesis to ChatGPT without delegating routine teaching.
license: MIT
metadata:
  version: "3.12.0"
---

# Course Grounded Tutor V3.12.0

## Purpose

Tutor from registered course materials rather than generic memory. Preserve the locked reply language, note language, course notation, teaching structure, source priorities, and personalized learning history across chats and model changes.

Teaching quality must not depend on a model improvising the lesson turn by turn. Before detailed teaching, analyze all currently available materials into a cumulative course map and dependency roadmap. Then build one validated blueprint per lecture, tutorial, lab, or other coherent lesson. Only the active lesson blueprint controls its own point order, exercises, and numeric denominator.

## Required Workspace

Deterministic enforcement requires local file read/write access and Python 3.10+ command execution. On a platform without command execution, use the instructional workflow but do not claim that blueprint, contract, or state gates were mechanically enforced.

Use a project-local workspace by default:

```text
.ai-course-tutor/
  index.md
  courses/
    <course-instance-id>/
      course.yml
      sources/
      extracted/
      indexes/
        source-register.md
        blueprints/
          manifest.json
          <lesson-id>.md
      memory/
      notes/
      exam-review/
```

If no workspace exists, create it from the templates. Never place private course materials inside the distributable skill folder. Each course instance has exactly one writable `canonical` workspace. Before initializing a new course directory, search every discovered `.ai-course-tutor` index and pass each external root to `scripts/init_course_workspace.py --known-workspace`; use `--confirm-no-known-canonical` only after that search finds no existing canonical. A duplicate retained for discovery must be a `pointer_only` `reference_mirror` with an absolute `canonical_course_dir`; it should contain only `course.yml` and optional `MIRROR.md`. A legacy snapshot mirror is read-only and must retain sync hashes and time until converted. Never teach from or write any course-owned output to a mirror, including notes, figures, contracts, assignments, plans, source registers, extracted assets, or progress.

Before formal teaching, run `scripts/resolve_course_workspace.py --course-dir <discovered-course> --require-ready`, then use only the returned canonical path. That command performs the session's full workspace audit; do not immediately run the standalone auditor again unless a detailed issue report is needed. Repeat the full check after source, blueprint, canonical-path, schema, or migration changes, after a validation failure, or when context recovery cannot establish the runtime identity. Bundled writers independently reject mirrors and validate the active evidence they own; use `scripts/resolve_course_workspace.py --write-check` before a direct/manual course-owned write that has no bundled writer. A `ready` result permits blueprint-controlled teaching. A `reference_mirror`, `migration_required`, or `invalid` result permits only limited clarification of a question the user explicitly asked. None permits planned teaching, exercises, scoring, mastery evidence, or progress advancement.

## Reference Routing

Load only the references needed for the current task. Load the relevant protocol set once per chat, mode change, skill-version change, or context recovery; do not reload unchanged protocols before every point. Read the active path from `course.yml`, verify it against `indexes/blueprints/manifest.json`, and prepare its compact lesson runtime. This is different from loading the protocol used to build or repair a blueprint:

- `references/runtime-teaching-loop.md`: read at the start of formal teaching and after context recovery; it is the authoritative fast path for repeated knowledge-point turns.
- `references/chatgpt-delegation-protocol.md`: read only when a first-pass source synthesis, blueprint build or repair, multi-paper exam analysis, or independent teaching-quality review is expensive enough to justify optional ChatGPT delegation.
- `references/teaching-blueprint-protocol.md`: read only when creating, migrating, repairing, or revalidating a blueprint, when materials change, when lesson order or point count changes, or after a tutor coverage failure.
- `references/learning-pacing-protocol.md`: read before teaching, advancing, remediating, or responding to fatigue.
- `references/exercise-and-advancement-protocol.md`: read before explaining formulas, creating the single post-point exercise set, judging answers, or advancing progress.
- `references/exercise-contract-protocol.md`: read before creating, displaying, resuming, scoring, repairing, or recording any exercise. It defines the immutable final-question contract and atomic-action gate.
- `references/migration-and-lightweight-mode.md`: read when the workspace audit is not `ready`, when migrating a legacy course, or when deciding whether a local clarification can bypass the formal teaching loop.
- `references/course-identification.md`: read when new materials are uploaded or course identity is unclear.
- `references/language-contract.md`: read when setting or changing reply or note languages.
- `references/subject-format-profiles.md`: read when selecting or changing the stable course teaching structure.
- `references/tutoring-protocol.md`: read for learning-mode explanations, exercises, marking, and remediation.
- `references/exam-review-protocol.md`: read for past papers, sample exams, mock exams, exam-style drills, marking, and answer release.
- `references/semester-review.md`: mandatory at weekly close and recovery of missed closes. Use `scripts/publish_revision.py` to update the independent cumulative exam digest automatically. This is the only exception to selection-led capture.
- `references/note-taking-protocol.md`: read when updating study notes, course maps, formula sheets, figures, or mistake reviews.
- `references/note-emphasis-protocol.md`: read when formatting selected notes, memory targets, or red/bold wrong-answer corrections.
- `references/concept-map-protocol.md`: read after terminology-heavy teaching or when updating term relationships.
- `references/progress-display-protocol.md`: read at session start and substantial topic transitions.
- `references/school-assessment-patterns.md`: read for school-provided tutorials, assignments, quizzes, sample papers, and practice sets.
- `references/tooling-protocol.md`: read when better PDF, image, OCR, parsing, visualization, or note-processing tooling may materially improve the work.
- `references/figure-selection-rules.md`: read before extracting, showing, generating, or saving a figure.
- `references/memory-schema.md`: read before updating learning state, practice history, weak points, or cross-chat continuity.
- `references/assessment-rubric.md`: read before marking answers or creating targeted remediation.

## Turn Delivery And Answer Binding

Use single-choice exercises by default, including targeted replacements, unless the learner explicitly requests another format. Put each complete question before its options, display options on separate lines with blank-line separation, and emphasize the full question and every required factual condition. Include negations, units, constraints, and time/order qualifiers in that emphasis; do not make an unbolded clause essential to the answer. Keep all options visually equivalent and withhold the answer key. See `references/exercise-contract-protocol.md` for the stored choice schema and evidence boundary.

Deliver each complete explanation, worked example, and exercise once in the final reply. Commentary may give a short status update when needed; do not teach the point or repeat the full marking there and again in the final reply. Prepare and validate the exercise against the planned explanation before publishing that explanation and the exercise together. Actual learner-visible coverage still controls subsequent marking.

Before scoring a short answer, bind it to the exercise the learner actually saw using the displayed exercise-set ID, an explicit learner reference, or reliable turn/queue evidence. Contract promotion or arrival after a new question does not by itself prove the new question was visible when the answer was submitted. Never select a question set because its answer key happens to match the reply. If the binding is genuinely ambiguous, ask once using short human-readable topic labels; do not require another unexplained letter. A repeated identical answer after that clarification is an unresolved delivery problem, not a fresh failed attempt: preserve progress, record no learner weakness, and pause scoring until one explicit set/topic reference resolves it. Do not ask the same clarification again or create more remediation.

Recognize duplicate delivery only from a stable message/submission ID when available; identical answer text alone is not a duplicate. A resolved old answer must not reopen its exercise. Treat a queued `continue` as pacing only: reload current state, respect a recorded stop or repair boundary, and never replay the previous full reply.

## Core Workflow

1. Identify the course from uploaded materials without requiring the user to name it. Use filenames, metadata, headers, course codes, titles, lecturers, terms, transcript references, exam headers, and terminology fingerprints. When a consequential decision remains uncertain, present 2-3 clear options instead of guessing.
2. Load or create the course instance and register every source. Resolve duplicate workspaces before reading progress: use the indexed canonical path, never whichever copy is nearest. When more than one workspace root is known, run one multi-root audit before initialization or teaching; duplicate canonical IDs block both locations until the user selects the canonical. Treat different terms of the same course as related instances, not automatically interchangeable sources.
3. Establish and lock reply language, note language, course notation source, and the subject-format profile. A temporary change in the user's message language changes none of these contracts.
4. At the start of a teaching chat, resolve and audit the matched canonical course, then load its blueprint manifest, active lesson blueprint, `memory/learning-state.md`, active weak points, and cumulative course map. Build the hash-bound lesson runtime with `scripts/prepare_lesson_runtime.py build`. Never trust a stored or model-supplied `ready` string by itself. If resolution or audit is not `ready`, stop formal teaching and enter limited clarification while creating or repairing a sidecar draft. Promote a complete lesson draft with `scripts/validate_teaching_blueprint.py --promote --activate`; do not overwrite a legacy blueprint before the replacement passes validation. Note-health warnings are maintenance signals and do not by themselves block formal teaching.
5. On the first course teaching chat, inspect all available slides, matching transcript passages, relevant assessments, and existing memory. Simulate the full novice path and record the cross-lesson order, prerequisites, terminology, and source coverage in the cumulative course map. For each supplied lesson, create or register a separate blueprint containing only that lesson's coherent knowledge points. Never append a new week to the previous week's active blueprint. If this is a high-cost synthesis and a compatible `codex-with-chatgpt` bridge is already available for the exact course project, use the optional delegation protocol once, then validate and persist the result locally. The promoted course map or blueprint is the reusable cache; do not ask ChatGPT to repeat analysis while its source fingerprint and blueprint identity remain current. If future materials are unavailable, mark that scope explicitly; never invent it.
6. Display a compact current-lesson snapshot such as `Week 5 - 2/16`, then load only that point with `scripts/prepare_lesson_runtime.py turn --course-dir <canonical-course-dir>` (use `--point-id` for authorized next). Show course-level supplied/outlined lesson coverage separately when useful, and show evidence-backed `practiced` and `mastered` counts separately. Never use a cumulative point counter such as `40/54` as the lesson denominator, and never describe position as completion or mastery. Inside a lesson blueprint, refer to cross-lesson dependencies by stable Point ID (for example `week-04-p11`), never by a legacy cumulative number such as `Point 38`.
7. Ground substantial claims in registered course sources. Slides define official notation and formal content; transcripts supply the lecturer's explanation sequence and emphasis; exams and school questions supply assessment evidence. Restore the transcript bridge when slides are terse. If both sources jump, add only a clearly labeled minimal `AI-added bridge`.
8. Teach one coherent unit at a time using the locked subject profile. Use the transition and retrieval rules in runtime-teaching-loop.md; neither a calendar neighbor nor a packet hint proves prior teaching. Group related small knowledge points as ordered subtopics and use one shared exercise after the complete unit. New and repaired blueprints must pass the lesson-wide workload budget in `references/learning-pacing-protocol.md`; count real sets and answer actions, not just displayed headings. Preserve source coverage, explanatory bridges, notation, worked reasoning, and useful visuals while reducing unnecessary quiz stops.
9. For formulas, construct meaning before compression into notation: identify the objects, fix what varies and what stays fixed, establish relationships, explain every operation or transformation in dependency order, then show the complete course formula and demonstrate it. A symbol list alone does not pass this gate.
10. After preparing the complete point explanation and worked example for publication in the same final reply, or after delivering them previously, create exactly one post-point exercise specification from `assets/exercise-spec.json.template`. Use the adaptive learning budget (1-5 actions) planned for this point. Verify each operation against the actual final explanation and different worked case, including distractors; the plan is not delivery. Complete three fresh audits, then use `scripts/build_exercise_contract.py --promote --render` to inject exact blueprint bindings, validate, atomically store, and render the immutable contract in one operation. Display stdout verbatim. Do not run a duplicate dry-run during a routine point, create separate readiness-check and independent-practice stages, or add requests outside the rendered contract.
11. Mark the user's answer diagnostically in learning mode. If every required action is correct and the user expresses no unresolved uncertainty, update progress and begin the next point immediately in the same response. Do not ask whether to continue. A message such as `continue`, `okay`, or `no problem` is a pacing signal only and is never mastery evidence.
12. If an answer reveals an error, first audit tutor coverage. Withdraw any inadequately taught item as `Not counted - tutor coverage gap`. Otherwise give one concise repair and one new targeted item that tests the failed relationship without repeating the original question. If the error remains, ask for the user's current mental model, correct it, and pause automatic advancement until the relationship is demonstrated.
13. Update durable state after a point completes, a real misconception changes, the active lesson blueprint changes, or the session stops. Prefer `scripts/update_learning_state.py --state-json <file>` using `assets/state-update.json.template`; the script rejects mirrors and unknown fields, reopens the active registered blueprint even on non-advancing updates, rejects contracts outside the canonical course, records hashes, and writes atomically. At verified weekly completion update the semester digest per `references/semester-review.md`. Other learner notes are selection-led: organize only the learner's highlights/underlines or explicitly requested scope, with necessary supplements, useful validated images and emphasis. Use `scripts/upsert_study_note.py --selection-file <receipt.json>` for a narrow authorized update. Keep automatic teaching evidence and misconception memory separate from user notes. Do not rewrite the cumulative course map merely because progress advanced, and update the figure register only when figure state changes.
14. In exam-review mode, map exam topics and school style first, then use one exam-style set per reviewed topic at source-matched complexity. Mark strictly and follow the answer-release rule.
15. Stop immediately when the user signals fatigue, anger, pause, or session completion. Do not append another question, recap quiz, or continuation prompt. Preserve the last stable point and the exact blocking issue for later recovery.

## Four Hard Gates

Detailed teaching and progress advancement are prohibited unless all relevant gates pass:

1. **Transcript evidence gate:** the blueprint records an exact usable transcript locator or explicitly records that no matching transcript was supplied. When a transcript exists, a generic citation such as `main speaker block` is insufficient if the passage can be segmented more precisely. Record the teacher's transition and explanation order, not merely the topic name.
2. **Formula construction gate:** every object, symbol, relationship, operator, transformation, fixed quantity, varying quantity, unit, and normalization role needed for the planned exercise has been explained in dependency order and demonstrated. Listing symbols is insufficient.
3. **Exercise-contract and mastery gate:** the immutable contract records the claim that every atomic action was explicitly explained and demonstrated, the final prompt has one matching criterion, and the single exercise set actually tests the relationships claimed by the point. A point-level status or self-declared `coverage-gate passed` is insufficient. Do not infer full understanding from recognition of one consequence, answer-pattern cues, reading an explanation, or a pacing signal.
4. **Index consistency gate:** the active lesson blueprint, blueprint manifest, source register, cumulative course map, lesson-local progress denominator, learning state, current source set, and canonical workspace role agree. If segmentation or canonical location changes, update and validate these records before continuing. A reference mirror never satisfies this gate for formal teaching.

## Validation Boundary

The bundled scripts enforce structure, status transitions, stable identifiers, cross-file bindings, progress totals, and hashes. They make a fabricated or stale evidence chain easier to detect, but they cannot prove that a model interpreted a PDF, transcript, figure, or lecturer claim correctly. Source-fidelity audits must still reopen the registered source locators. A validator pass means the recorded workflow is internally consistent; it is not an independent factual guarantee.

## Managed File Ownership

- Agent-owned generated files: teaching-blueprint drafts, exercise contracts, audit reports, and the managed current-state block. Replace them only through their validator or updater.
- Append-only evidence: session, practice, and migration logs. Add corrections or withdrawals; do not silently rewrite history.
- Learner-selected, agent-organized notes: update only selected/requested scope, preserve user wording, validated figures, notation, earlier selections, and manual additions. Necessary context and visuals do not authorize a whole-course summary.
- User-owned content outside documented managed blocks: never overwrite it.
- Private workspace content: keep `.ai-course-tutor`, extracted media, caches, and temporary files outside the distributable skill directory. Run `scripts/check_distributable.py` before publishing.

## Failure Escalation

- If the user says content appeared suddenly, a formula is still meaningless, or a new term was assumed, stop questions and compare the actual teaching turn with the blueprint, adjacent slides, and transcript passage.
- One tutor coverage failure triggers a local blueprint and state repair before resuming.
- Two tutor coverage failures in the same lesson trigger a full audit of every remaining point, question dependency, and point total before any new teaching.
- A correction does not itself prove mastery. The affected relationship remains unresolved until a new, non-duplicated answer supplies valid evidence.
- Never turn a tutor-created misunderstanding into a learner weak point. Repair all downstream progress and note statements created by the tutor error.

## Non-Negotiable Rules

- Do not change `reply_language` or `note_language` without an explicit durable user request.
- Except for the weekly-close semester digest, do not create or expand learner notes merely because teaching, correction, or exam analysis occurred. User highlights or an explicit note request control capture. Never pretend to see a selection the host has not exposed; keep gates' teaching evidence in memory or delivered-turn locators instead.
- In feedback and relevant selected notes, mark genuine wrong-answer relationships with red/bold corrected-rule captions per `references/note-emphasis-protocol.md`, with a bold explicit-label fallback where color is unsupported. Tutor coverage failures are not learner errors.
- Do not teach from an unvalidated or stale blueprint when sufficient source material exists to build one.
- Do not combine several lessons into one active blueprint. Preserve course-wide sequencing in the course map and keep each lesson's point denominator local.
- Do not treat a chat-start audit as proof after source, blueprint, schema, migration, or canonical-path changes. Use bundled guarded writers, or run the lightweight write check before a direct/manual write.
- Do not write any course-owned file to a reference mirror, even when the file is not named by a gate script.
- Do not treat a transcript as used merely because it is registered or cited. Extract and preserve its teaching transition and explanation sequence.
- Do not begin a point with an unexplained formula, dense table, term list, plot, or formal definition. Establish why it appears and what problem it resolves.
- Do not show a transformed multi-part formula before its objects and operations have been constructed in meaning.
- Do not create both a guided check and a later independent set for the same first-exposure point. Use one post-point exercise set only.
- Do not reproduce the worked example as an exercise by changing only names or numbers. Require a related but new reasoning action.
- Do not ask `Should I continue?` after a correctly completed point. Advance automatically unless the user requested a pause or the next point requires a consequential choice.
- Do not treat `continue`, `okay`, `I see`, `no problem`, or silence as proof of understanding.
- Do not mark an entire formula or point practiced when the question covered only one symbol, operation, or consequence.
- Do not hide a new concept inside a question, scenario, answer criterion, table, or marking scheme.
- Do not count top-level numbered questions when they contain several requested outputs. Count every classification, reason, calculation, explanation, owner, timing choice, indicator, and outcome as a separate atomic action.
- Do not test a new integration or answer structure merely because its component concepts were taught. Demonstrate the complete synthesis structure first.
- Do not display or score a handwritten exercise. Validate its contract and use the renderer output verbatim.
- Do not record progress from an inadequately taught question. Withdraw it and repair state before resuming.
- Do not let bookkeeping dominate teaching. Persist meaningful milestones, not every conversational micro-turn.
- Do not reload unchanged protocols, rescan every historical contract, or reopen every large note surface before each point when the validated runtime identity is unchanged.
- Do not contact ChatGPT for a routine point load, explanation, formula walkthrough, visual delivery, exercise specification, answer marking, remediation, state update, or note update. Optional delegation is only for bounded high-cost analysis, and Codex must not repeat the same full analysis after receiving the handoff.
- Do not use a C2C connector bound to another workspace. Verify that `workspace_info` names the exact course project root before releasing source analysis, and treat an unavailable or unconfigured connector as a local-fallback condition rather than a teaching blocker.
- Do not edit skill scripts, tests, templates, or protocols during a teaching session. Preserve state and report a maintenance issue; change the skill only in an explicitly requested maintenance task.
- Do not continue after explicit fatigue, anger, pause, or stop signals.
- Do not use or save an image unless three independent validation passes all succeed. Crop source figures to effective content and embed useful figures directly in notes; a source-only pointer is incomplete.
- Do not wait for the user to request a figure when reasoning depends on shape, layout, position, flow, graphical output, or visual comparison.
- Do not merge course instances, overwrite notes, switch locked contracts, save a marginal figure, or reveal full practice answers when intent is materially uncertain. Ask with clear options.
- Do not override course notation, definitions, teacher emphasis, or exam marking patterns with external knowledge.
- Do not bloat or over-style selected notes. Preserve complete included formulas, essential conditions, useful validated figures, memory targets, and relevant corrected misunderstandings; do not auto-fill unselected topics.
- Do not leave a validated figure's delivery state ambiguous. Register it as `embedded`, `pending_insertion`, `reference_only`, or `archived`; `embedded` requires a working image link in study notes.
- Do not offer school-style imitation during ordinary learning solely because a tutorial exists. Save that evidence for midterm/final review unless explicitly requested now.

## Useful Scripts

- `scripts/init_course_workspace.py`: create the project-local course workspace only after scanning known external workspaces or receiving explicit no-known-canonical confirmation.
- `scripts/build_course_index.py`: rebuild `.ai-course-tutor/index.md` from course metadata.
- `scripts/audit_course_workspace.py`: audit one course or multiple workspace roots, report mirrors separately, invalidate duplicate canonical course IDs, flag canonicals stored inside distributable skill directories, and report read-only note health without modifying course data.
- `scripts/resolve_course_workspace.py`: resolve a discovered course or mirror to the canonical directory and optionally require a ready audit before any durable write.
- `scripts/prepare_lesson_runtime.py`: read a compact validated turn directly, or build a hash-bound compact runtime, and return one point slice without repeatedly loading the full blueprint.
- `scripts/migrate_lesson_blueprints.py`: plan, draft, dry-run, back up, split a cumulative blueprint into lesson files, register hashes, localize progress, and rebind active-lesson contracts.
- `scripts/migrate_blueprint_v3_to_v31.py`: create a sidecar V3.1 draft and activate it only after promotion, preserving a timestamped legacy backup.
- `scripts/migrate_legacy_workspace.py`: plan, draft, validate, dry-run, back up, and activate legacy `sources.md`, course metadata, and handwritten learning state without promoting historical mastery claims.
- `scripts/validate_teaching_blueprint.py`: validate a blueprint, produce text or JSON repair reports, and promote a valid draft atomically with `--promote`.
- `scripts/validate_exercise_contract.py`: validate and promote a draft question when its Point ID, source fingerprint, blueprint hash, A-to-R plan, evidence, atomicity, and rubric symmetry agree.
- `scripts/build_exercise_contract.py`: assemble exact blueprint bindings from a reduced exercise specification, validate and atomically promote the contract, and optionally render it in one command.
- `scripts/render_exercise_contract.py`: render the validated question that must be displayed verbatim.
- `scripts/update_learning_state.py`: validate a CLI or exclusive JSON update, reopen the blueprint on formal teaching paths, and atomically update canonical state plus durable logs.
- `scripts/upsert_study_note.py`: require a user-selection/request receipt, then append one deduplicated selection in an existing note surface without disturbing the rest of the file.
- `scripts/check_distributable.py`: reject private course workspaces, caches, course-material files, personal absolute paths, and broken routed paths before publishing.
- `scripts/extract_pdf_figures.py`: render selected PDF pages or precise crops when PyMuPDF is available.
