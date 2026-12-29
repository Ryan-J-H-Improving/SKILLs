# Runtime Teaching Loop

## Purpose

Keep routine knowledge-point turns fast without weakening source, blueprint, exercise, language, notation, or image requirements.

## Load Once Per Teaching Session

At chat start, after context compression, after a model change, or after course sources or the active blueprint change:

1. Resolve the canonical workspace with `resolve_course_workspace.py --require-ready`; this performs one full ready audit.
2. Load locked languages, subject profile and current mode rules once. Use the turn packet for active state and targeted hints. Load detailed weakness records or course-map sections only where relevant.
3. Use the read-only turn command below; no cache build or full log replay required.
4. Keep the returned skill version, active lesson ID, blueprint path, blueprint hash, and source fingerprint as the session runtime identity.

Do not reread the complete skill, all protocol files, the full blueprint, all notes, or all historical contracts before every learner answer while that identity remains unchanged.

Do not start C2C or contact ChatGPT during this fast path. A ready runtime means the expensive source-order analysis has already been persisted. Optional ChatGPT delegation belongs only to the preparation and repair boundaries defined in `chatgpt-delegation-protocol.md`.

## Publish Once And Recover Without Replay

Follow `SKILL.md`'s Turn Delivery And Answer Binding rules. Keep commentary to short status updates; publish the full explanation and validated exercise together once. A prepared explanation may support pre-publication contract checks, but marking must compare the exercise with the explanation actually delivered. Do not interpret contract promotion as proof of learner display.

After compression or interrupted delivery, load current state and only the issued contract plus the immediately relevant prior contract if needed. Establish the last completed learner-visible reply before continuing. Do not restart or repeat a completed explanation, exercise, or answer clarification. If message identity is available, never score one submission twice. Repeated text alone does not establish duplicate delivery.

## Read One Point

Before teaching the next point, run:

```bash
python scripts/prepare_lesson_runtime.py turn --course-dir <canonical-course-dir>
```

Reuse this packet within the turn. Current state describes the last recorded point; request `--point-id <next-id>` only after authorized advancement. Respect stops and blocks. Resume pending sets from their bound contract, never regenerate them. The packet omits builder-injected locators; for detailed inspection use build then show. If state conflicts, resolve and audit before resuming.

Teach from the returned point block and already loaded session context. Reopen the registered source locator only when:

- the runtime or blueprint is stale;
- a formula, quotation, notation, or source conflict needs exact verification;
- the planned visual has not already been extracted and validated;
- the learner challenges source fidelity or exposes a coverage gap;
- the point record is too coarse to support a safe explanation.

The runtime is a validated blueprint projection, not independent factual verification of a PDF or transcript.

For `grouped-v1` plans, follow the unit's ordered Subtopics without inserting exercises between them. Use its one shared exercise only after every targeted relationship has been explained and demonstrated. The runtime carries the lesson's workload plan; new chats do not reset its planned quiz budget.

## Build And Display One Exercise

Start from `assets/exercise-spec.json.template`. Write only the learner-facing scenario, atomic actions, summaries, rubric criteria, and three fresh audit statements. Then run one command:

Use the single-choice fields and presentation rules in `exercise-contract-protocol.md` for new sets. A short-answer contract already issued remains immutable; replace it with a new set ID if the learner asks for choice format. Do not add a second explanation question after a selection.

```bash
python scripts/build_exercise_contract.py --course-dir <canonical-course-dir> --spec <exercise-spec.json> --progress <current/lesson-total> --promote --render
```

The builder copies the exact course ID, lesson ID, source fingerprint, tested relationship text, explanation locator, worked-example locator, and blueprint hash from the active validated blueprint. It validates the assembled contract, writes it atomically, and renders the learner-facing question. Display stdout verbatim. Do not run a duplicate dry-run first during a routine point; use dry-run workflows for migrations, unfamiliar legacy data, validator development, or recovery from a failed validation.

## Transition and retrieval

Open with the last verified decision or familiar case, its remaining limitation, then the new question that resolves it. Use the lecturer's actual transition. If weeks jump, follow conceptual prerequisites rather than treating the previous slide as a prerequisite. For a genuinely separate topic orient the learner to its new purpose instead of inventing a dependency. Explain new terminology through the case before summarizing. Reuse the learner's own correct phrasing when available.

Use bridge and weak-point hints only to find evidence, not to infer a weakness or mastery. Prefer one previously corrected but not yet transferred relationship over random recall. Check its delivered explanation and worked example, then demonstrate any new integration. If it is already part of this point's authorized operation, fold it into one planned decision or plausible distractor. Never add a second request, a bonus question, or a new grading criterion. If it is not mapped, use it in explanation only. Do not rewrite pending sets. Record only demonstrated transfer, not incidental exposure. Skip optional retrieval during fatigue or unresolved confusion.

## Durable Writes

Bundled writers recheck canonical role and the active evidence they own. Use them directly; do not precede every call with a full workspace audit.

- Use `scripts/update_learning_state.py` for state, session, practice, and weak-point evidence. It validates the active manifest entry, active blueprint, and active contract before writing.
- Capture learner notes only from highlighted/selected content or an explicit note request, following `note-taking-protocol.md`. Use `scripts/upsert_study_note.py --selection-file <receipt.json>` for that narrow update, not after every completed point.
- Use `scripts/resolve_course_workspace.py --write-check` before a direct/manual course-owned write that has no bundled writer.
- Rerun the full workspace audit after source, blueprint, canonical-path, schema, or migration changes; after a validation failure; or when context recovery cannot establish the session runtime identity.

Keep the cumulative course map structural. Do not rewrite it merely because the current point advanced. Update it only when lesson order, point order, source links, cross-lesson dependencies, or map content changes. Update the figure register only when a figure's validation or delivery state changes.

Keep required teaching evidence in memory or exact delivered-turn locators; do not create unsolicited learner notes to satisfy exercise evidence. A useful figure in chat does not itself authorize a new note topic. For a selected note entry, however, proactively embed a useful validated figure and necessary clarifications.

At the end of the last assigned lesson for the week, check actual completion and follow `semester-review.md` to refresh the semester digest without a learner request. Never infer closure from position alone.

## Note Surface Size

When the central study-note index exceeds about 64 KB or already contains detailed content for more than three lessons, prefer an existing linked lesson-local note surface for new detailed point blocks. Keep `notes/study-notes.md` as a concise index. Creating a new detailed surface still requires linking it from the index in the same reviewed update.

## Reasoning Effort

This skill cannot force a host model setting. Recommend:

- `high` or `xhigh` for first-time course preparation, blueprint repair, migration, source conflicts, and complex exam marking;
- `medium` or `high` for routine teaching from a ready runtime;
- increase effort only when observed quality improves enough to justify the added latency.

Changing to a heavier local reasoning setting does not invalidate a ready runtime, and changing models does not justify repeating whole-lesson analysis. Read the current point slice first.

## Maintenance Boundary

During a teaching session, never edit this skill's scripts, tests, templates, or protocols and never run its full regression suite. If a validator appears wrong, stop formal progression, preserve the course state, record the exact failure, and report a skill-maintenance issue. Modify the skill only after an explicit user request in a separate maintenance task.
