# Course Grounded Tutor V4.1.0

**English** · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Español](./README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../../LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-black)](#installation)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)

A course-grounded AI tutoring workflow for lecture slides, teacher transcripts, school questions, exam papers, datasets, personalized notes, and learning memory.

## Start in one message

Install the **whole** `course-grounded-tutor-v4` folder ([instructions](#installation)), then attach your slides and a matching transcript:

> Use $course-grounded-tutor-v4. Teach in English, keep my notes in Japanese and continue in English even when I ask in Chinese.

Reading a translated guide changes no course settings. New exercise labels follow the locked reply language for English, Simplified or Traditional Chinese, Japanese, Korean and Spanish. Titles and answer instructions are authored by the teaching agent. Previously issued sets keep their stored presentation. Use inline code for expressions like `x ** 2`.

## V4: Smaller teaching loop, same course files

Open with one command. After a correct answer, save evidence and return the authorized next unit in one call. Preparation, exam review, recovery and notes load their own instructions only when needed.

- **Compatible:** use the new V4 folder name and keep the existing course schema, V3.1 blueprints and issued contracts. No reset or automatic migration. Rebuild optional cached inspection files after a version change.
- **Validation:** reuse parsed blueprints by exact content in bounded process-local caches. Always check point positions, contract data and registered hashes. History outside the single managed block cannot supply current evidence.
- **Recovery:** a saved update is not a request to retry the write. On `resume_required`, resolve again. A lesson boundary is a cue to check weekly completion, never proof of it.

<details>
<summary>Earlier releases</summary>

## What's New In V3.12.0

Weekly close now updates a single dependency-ordered midterm/final digest per course. Personal weekly notes remain selection-led.

The automatic digest is separate from personal highlights. Its publisher checks topic continuity, local links, size and manual changes. The teaching agent must actually run the weekly-close procedure; it is not a scheduled service.

## What's New In V3.11.0

Connect adjacent decisions and reuse earlier misconceptions inside the existing action budget, without extra quizzes.

## What's New In V3.10.0

Load a compact turn packet from validated blueprints and managed state without rebuilding unchanged runtimes.

## What's New In V3.9.0

Adaptive learning sets, optional exact teaching excerpts and answer-cue diagnostics.

## What's New In V3.8.1

Validate point positions and scoring evidence. Preserve earlier highlights on incremental capture.

## What's New In V3.8.0

- **Your highlights become your notes:** select or underline what matters while learning; the agent organizes that scope instead of automatically summarizing every lesson.
- **Just enough context:** add necessary explanations, complete included formulas, and useful cropped/generated images that pass all three checks. Preserve earlier notes.
- **Visible essentials and corrections:** bold key conditions and conclusions; genuine wrong-answer corrections use red/bold captions where supported, with a clear bold-label fallback.
- **Selection-backed writes:** point-note updates require a recorded user selection or explicit note request. Teaching memory remains automatic and separate; an empty revision notebook or no recent highlights is not a backlog.

## What's New In V3.7.0

- **Grouped practice:** related small concepts are taught in ordered subtopics and share one meaningful exercise after the complete unit.
- **Lesson-wide workload checks:** new blueprint promotions record their real set/action totals. The default budget is 10 sets and 30 atomic actions; extended workload requires a recorded explicit learner request.
- **No content shortcut:** source details, formulas, visuals, and teaching bridges stay intact. Untested supporting details are not certified as independently practiced.
- **Compatible recovery:** existing ready blueprints remain readable; deliberate replanning preserves stable identities, historical evidence, and issued-question provenance.

## What's New In V3.6.0

- **Readable single-choice practice:** questions precede separately spaced options; the full question and local factual premise are emphasized, including conditions and negations.
- **Private answer keys:** choice fields are validated and preserved through contract building, while the renderer withholds keys, rubrics, and teaching evidence.
- **Evidence stays honest:** successful selections support practiced relationships without claiming unaided derivation or free-response mastery. Existing contracts keep their format.
- **Connection checks:** verify the remote tool call and workspace binding after restarting a temporary bridge; local health alone does not prove ChatGPT is connected.

## What's New In V3.5.1

Full teaching is delivered once, each rendered exercise shows its immutable set ID, and ambiguous queued answers no longer trigger repeated clarification or false learner-error records. Context recovery resumes current state without replaying completed replies.

## What's New In V3.5.0

- **Optional heavy-analysis delegation:** a compatible `codex-with-chatgpt` bridge may analyze first-pass multi-source lesson structure, blueprint repairs, complex exam corpora, or repeated tutor failures.
- **No per-point delegation:** routine explanations, exercises, marking, remediation, state writes, and note updates remain direct and use the prepared lesson runtime.
- **Artifact caching:** the promoted course map, lesson blueprint, exam-pattern record, or migration artifact is reused until its source fingerprint or blueprint identity changes.
- **Exact workspace binding:** ChatGPT may inspect only the connector for the course project that owns the canonical workspace; a connector for another repository is rejected.
- **Graceful fallback:** missing or declined C2C setup never blocks a ready lesson and never weakens source, blueprint, exercise, or mastery gates.

## What's New In V3.4.0

- **Prepared lesson runtime:** validate the active lesson once per session, then load only the current point's blueprint slice.
- **One-step contract path:** a reduced exercise specification is expanded with exact blueprint text and locators, validated, atomically promoted, and rendered in one command.
- **Layered checks:** full workspace audits run at session and change boundaries; guarded writers validate the active evidence they own without rescanning every note and historical contract.
- **Narrow note updates:** one managed point block can be replaced without manually rereading and rewriting a large study-note file.
- **Teaching/maintenance separation:** a live lesson may report a validator defect but must not edit the skill or run its regression suite.
- **Reasoning guidance:** use medium or high effort for routine validated teaching and reserve high or xhigh for preparation, migration, source conflicts, and complex exam marking.

## What's New In V3.3.1

- **No mixed progress models:** lesson blueprints reject old cumulative references such as `Point 39/54` or claims that a global denominator controls progress.
- **Stable dependency references:** cumulative-blueprint migration rewrites old Point numbers to stable IDs such as `week-05-p01` before lesson files are activated.
- **Visible lesson-local notes:** existing state and learner notes can use `Week 5 - 2/16` consistently without hidden `40/54` instructions steering the agent back to cumulative progress.

## What's New In V3.3.0

- **Pre-write canonical resolution:** resolve the current course path again before every durable write; a chat-start audit is no longer treated as permanent authorization.
- **Dirty-mirror detection:** snapshot mirrors fail audit when local state/blueprints change or course-owned files appear after sync; pointer-only mirrors reject any teaching payload.
- **Lesson-scoped blueprints:** every active blueprint contains exactly one lesson, while the manifest and course map preserve cross-lesson continuity.
- **Local progress totals:** display `Week 5 - 2/16`, not a cumulative `40/54` that obscures the current lesson.
- **Safe scope migration:** a sidecar workflow backs up the old blueprint, splits cumulative plans, preserves historical anchors, and rebinds active contracts.

## What's New In V3.2.3

- Uses `extracted/figures/` as the default location for new central-note figures while permitting note-local `assets/` or `figures/` for linked weekly notes.
- Preserves existing validated image paths instead of moving files merely to normalize directory names.
- Defines mirror blueprint and learning-state hashes as tracked-file snapshots; a hash may change only after that exact file is copied and verified.

## What's New In V3.2.2

- Reports `canonical_workspace_inside_skill_distribution` as a non-blocking structural warning.
- Keeps relocation separate from ordinary note maintenance and requires isolated migration with fingerprint comparison.
- Prevents cross-project note links from being used as a shortcut around a misplaced canonical workspace.

## What's New In V3.2.1

- Audits the central study-note index and its explicitly linked local Markdown note surfaces as one learner-facing set.
- Resolves figure delivery, formula inventory, personal-warning lifecycle, and freshness across that complete set.
- Reports broken or out-of-project detailed-note links without scanning unrelated Markdown files.

## What's New In V3.2.0

- **Note-health audit:** workspace audits report template-only exam notes, formula-inventory gaps, study-note structure drift, note lag, and warning-lifecycle gaps without blocking teaching.
- **Bidirectional figure delivery:** audits compare study-note images with the figure register, detect broken links, and distinguish embedded, pending, reference-only, and archived figures.
- **Course-map authority:** `notes/course-map.md` is explicitly canonical; weekly companion maps must declare that they are derived views.
- **Evidence-safe exam inventory:** ordinary learning may add course formulas and must-remember items to exam notes, but must label exam frequency unknown until school assessment evidence exists.

V3.1.3 closed the remaining cross-workspace creation gap in the V3.1.2 single-writer design and added a Windows-safe full teaching-cycle regression.

## What's New In V3.1.3

- **Scoped initialization:** creating a new canonical requires known external workspace roots or an explicit confirmation that no canonical is known.
- **Cross-root duplicate detection:** one audit command can inspect several workspace roots and invalidates every duplicate canonical course ID.
- **Full-cycle regression:** tests now cover blueprint promotion, contract promotion, learner rendering, state write, and automatic advancement in one sequence.
- **Windows-safe state replacement:** Windows paths in contracts and evidence are inserted as literal text rather than regular-expression replacement syntax.

## What's New In V3.1.2

- **One canonical writer:** each course instance has one `canonical` workspace allowed to store teaching evidence.
- **Read-only mirrors:** a `reference_mirror` routes discovery to its absolute canonical path and cannot promote blueprints, promote exercise contracts, or update learning state.
- **Drift visibility:** mirror metadata records the canonical blueprint and learning-state hashes observed at the last sync; audit warnings reveal later drift without making the mirror teachable.
- **Safe joint audits:** mirrors are reported separately from `ready` courses and do not make a healthy workspace audit fail.

## What's New In V3.1.1

- **No self-declared readiness:** formal teaching, including ordinary non-advancing explanations, reopens and validates the actual blueprint.
- **Draft promotion:** blueprint and exercise-contract validators promote valid drafts atomically and can return text or JSON reports.
- **Safe legacy migration:** a sidecar V3.1 draft is repaired and promoted before activation; the old blueprint receives a timestamped backup.
- **Workspace audit states:** `ready`, `reference_mirror`, `migration_required`, and `invalid` distinguish formal teaching, read-only routing, migration, and contradictions.
- **Strict state JSON:** unknown fields and mixed input modes are rejected; dry-run and printable schema modes are available.
- **Nested YAML correctness:** course indexing reads full YAML paths, so repeated keys such as `status` and `version` no longer collide.
- **Publish safety:** a distributable check rejects private course workspaces, caches, course-material files, personal paths, and broken routed references.

## What's New In V3.1

- **Immutable exercise contracts:** the exact learner-facing question and its rubric are validated before display.
- **Atomic action counting:** every classification, reason, calculation, explanation, owner, timing choice, indicator, and outcome counts separately. Nested demands cannot masquerade as one question.
- **Teaching-evidence binding:** every answer action is authorized by a stable blueprint Point ID and points to an explicit explanation and a worked demonstration of the same reasoning operation.
- **Question-rubric symmetry:** the marker cannot add requirements that were absent from the question or never demonstrated.
- **Deterministic rendering:** validated contract data is rendered by a script and shown verbatim, preventing last-moment prompt drift.
- **Hard state enforcement:** `coverage-gate passed` is rejected without a valid contract matching the point, source fingerprint, and exercise-set ID.

</details>

## Why Course-Grounded Tutoring

AI tutoring often fails even when the right materials were uploaded:

- The transcript is registered but the explanation still follows compressed slide headings.
- A formula appears before its objects and operations have meaning.
- Easy recognition questions are treated as proof of full understanding.
- The tutor asks a warm-up check and then another practice set for the same content.
- Correct answers are followed by repeated “continue?” prompts.
- Lesson totals, notes, and mastery records drift after a topic is split.
- A stronger model repairs mistakes, but the next chat or lower reasoning setting repeats them.

V3 turns these failure modes into explicit gates backed by a durable, validated plan.

## What's New In V3

- **Whole-course roadmap plus lesson blueprints:** analyzes all supplied lessons for coherent order, then keeps each lesson's executable point plan separate.
- **Transcript evidence gate:** stores the lecturer's transition and explanation sequence for every point, not only a transcript citation.
- **Formula construction gate:** requires objects, fixed/varying roles, relationships, operations, transformations, units, and normalization before the complete formula is used.
- **One exercise set per point:** removes the guided-check plus independent-practice duplication.
- **Meaningful difficulty:** exercises must use taught content but cannot simply copy the worked example with different numbers.
- **Automatic advancement:** after a valid answer with no unresolved issue, the tutor begins the next point without asking permission again.
- **Evidence-level mastery:** “continue”, “okay”, and one shallow recognition answer cannot promote an entire point.
- **Index consistency gate:** blueprint, source register, course map, progress denominator, and learning state must agree.
- **Failure escalation:** repeated tutor coverage gaps trigger a complete audit of the remaining lesson instead of endless local patching.
- **Model continuity:** new chats and different models load the same validated plan and exact unresolved relationships.

V3 retains V2's stable language contracts, course notation, proactive validated figures, personalized notes, concept maps, visible numeric progress, exam review, and school assessment-pattern memory.

## Core Workflow

```mermaid
flowchart TD
  A["Upload slides, transcript, questions, or exams"] --> B["Identify course and register sources"]
  B --> C["Lock reply language, note language, notation, and teaching profile"]
  C --> D["Analyze the full available scope into the course map"]
  D --> E["Build one registered blueprint per lesson"]
  E --> F{"Three blueprint audits pass?"}
  F -- No --> D
  F -- Yes --> G["Teach one coherent knowledge point"]
  G --> H["Construct formulas and show validated visuals"]
  H --> I["Build atomic exercise contract"]
  I --> V{"Contract validation passes?"}
  V -- No --> G
  V -- Yes --> R["Render and display verbatim"]
  R --> J{"Valid complete evidence?"}
  J -- Yes --> K["Update state and automatically teach next point"]
  J -- Learner error --> L["Concise repair and one different targeted item"]
  J -- Tutor gap --> M["Withdraw item, repair blueprint and state"]
  L --> J
  M --> G
```

## Four Hard Gates

| Gate | What must be true |
| --- | --- |
| Transcript evidence | A usable passage locator, teacher transition, explanation order, and emphasis are recorded, or the absence of a transcript is explicit. |
| Formula construction | Every required object, symbol, relation, operator, transformation, fixed/varying role, unit, and normalization step is taught and demonstrated. |
| Exercise contract and mastery | Every atomic action has explanation and demonstration evidence, one explicit prompt, and one matching criterion; the answer then supplies the claimed relationship evidence. |
| Index consistency | The blueprint, source set, point order, course map, progress denominator, and current state agree. |

Detailed teaching or progress advancement stops when a relevant gate fails.

## Teaching Behavior

Each learning-mode knowledge point follows one stable cycle:

1. Numeric progress and objective.
2. Transcript-grounded connection to the previous point.
3. Definitions, relationships, and course notation.
4. Proactive validated visual when the reasoning is visual.
5. Formula construction and a complete worked example when required.
6. One validated exercise contract, one to five planned learning actions, rendered verbatim.
7. Diagnostic marking and automatic advancement after a valid answer.

The tutor does not add a second readiness quiz, repeat the worked example as homework, or ask whether to continue after successful completion.

## Stable Language And Notation

- The first user message sets the default reply language.
- If the first message contains only course material, the material language becomes the default.
- Reply language changes only after an explicit request.
- Note language defaults to the reply language and also changes only explicitly.
- Temporary questions in another language do not change either contract.
- Formulas and symbols follow current course materials, with every symbol and operation explained professionally.

## Workspace

The skill keeps course data in the project workspace, outside the distributable skill folder:

```text
.ai-course-tutor/
  index.md
  courses/
    <course-instance-id>/
      course.yml
      sources/
        slides/
        transcripts/
        exams/
        tutorials/
        assignments/
        readings/
        data/
      extracted/
        pages/
        figures/
      indexes/
        source-register.md
        blueprints/
          manifest.json
          <lesson-id>.md
      memory/
        exercise-contracts/
        learning-state.md
        session-log.md
        weak-points.md
        practice-history.md
      notes/
        course-map.md
        concept-map.md
        study-notes.md
        exam-review-notes.md
        figure-notes.md
      exam-review/
        exam-topic-map.md
        school-question-patterns.md
```

`indexes/blueprints/manifest.json` registers lesson plans and the active lesson. `memory/learning-state.md` stores current execution. `notes/course-map.md` remains the cumulative learner-facing concept locator.

Each course instance must have exactly one writable `canonical` workspace. A duplicate kept for discovery is a pointer-only `reference_mirror`; its index points to `canonical_course_dir`, and it contains no notes, contracts, figures, assignments, or progress. Run a full resolver/audit at session start and after structural changes. Bundled writers recheck canonical role and active evidence; direct/manual writes use the lightweight write check.

## Blueprint Preflight

Before the first detailed explanation, V3.5:

1. Inspects all currently supplied slides, matching transcript passages, assessments, and existing learning evidence.
2. Segments transcripts into usable semantic passages even when timestamps or line numbers are coarse.
3. Designs the course-wide dependency order in the course map and restores lecturer transitions.
4. Creates one lesson blueprint at a time, with terminology, formula operations, visuals, worked examples, exercise coverage, and likely load risks for every point.
5. Runs separate source-fidelity, dependency-order, and novice-assessment audits.
6. Validates the completed file with the bundled script.
7. Builds a compact, hash-bound runtime so later turns read one point rather than the whole lesson plan.

When only part of the course is available, the course map marks future material unavailable. A new week receives a new blueprint file; it is never appended to the preceding week's active blueprint.

## Exercises And Marking

- Default: three meaningful answer actions after each coherent point.
- Use four or five only when the point has several distinct examinable operations.
- Every requested output is an atomic action; top-level numbering does not hide subparts.
- Every action must bind to one eligible blueprint relationship, explanation locator, worked-example locator, and rubric criterion.
- Integrated questions require a complete worked demonstration of the integration structure, not only prior teaching of component frameworks.
- The final question is rendered from an immutable JSON contract and displayed without additions. The routine builder copies exact relationship text and evidence locators from the blueprint, avoiding fragile manual retyping.
- Questions may be scaffolded, but they must require reasoning rather than copying.
- No new concept may be hidden inside a question or marking criterion.
- Learning-mode feedback is diagnostic and normally unscored.
- Exam-review marking is strict and source-matched.
- A genuine error receives one concise repair and one different targeted item.
- A tutor coverage gap is withdrawn and never recorded as a learner weakness.

## Figures And Notes

- Visually dependent teaching triggers a course figure or clearly labeled AI teaching aid without waiting for the user to ask.
- Every image must pass three independent checks for educational relevance, source/content fidelity, and visual usability.
- Source screenshots are cropped to effective content.
- Useful figures supporting selected notes are embedded directly; a “see slide” pointer is incomplete. Images still require three independent validation passes.
- Study notes cover learner-highlighted or explicitly requested content, with necessary context, emphasized conditions, complete included formulas, and red/bold genuine-error corrections. The teaching plan, not the selected notebook, retains full course coverage.
- Personalized warnings preserve the user's corrected mental model, not tutor-created errors.
- Terminology-heavy topics receive concise relationship maps after teaching.

## Exam Review And School Style

Past papers, sample exams, mock exams, marking rubrics, and exam-style requests activate exam-review behavior. The tutor maps topics, wording, scenarios, operations, answer structure, marks, and traps before review.

Ordinary tutorials and workshop sheets are recorded as provisional school-style evidence. They do not interrupt normal learning with style-selection prompts. During midterm or final review, the user may choose original AI questions, school-style imitation, or a mixed set when evidence is sufficient.

## Installation

Install or link the folder using your agent platform's skill mechanism, or load `SKILL.md` as project instructions. `agents/openai.yaml` is an optional OpenAI/Codex interface adapter; other platforms can ignore it.

The deterministic gates require an agent that can read and write local files and run Python 3.10 or newer. Without command execution, the prose workflow still provides guidance, but draft promotion, workspace auditing, contract validation, and state enforcement are not guaranteed.

For cross-platform compatibility, the frontmatter intentionally stays minimal: `name`, `description`, `license`, and `metadata`. Environment requirements remain in this README and the skill body because current agent-platform validators do not consistently accept the wider optional frontmatter defined by the shared specification.

Example explicit invocation on platforms that support `$skill-name`:

```text
Use $course-grounded-tutor-v4 to teach from these course materials.
```

Install the optional PDF figure dependency:

```bash
pip install -r requirements.txt
```

The skill asks permission before installing a missing tool that materially improves extraction, OCR, visualization, or note processing.

## Scripts

Initialize a course workspace:

```bash
python scripts/init_course_workspace.py \
  --course-id example-course-2026-s1 \
  --known-workspace /path/to/another/.ai-course-tutor
```

When no external workspace or registry exists, use `--confirm-no-known-canonical` only after checking the available course indexes. `--force` never bypasses an existing canonical conflict.

Validate a completed teaching blueprint and its progress denominator:

```bash
python scripts/validate_teaching_blueprint.py \
  --blueprint .ai-course-tutor/courses/example-course-2026-s1/indexes/blueprints/week-03.md \
  --progress 2/10 --promote --activate --report text
```

Resolve, fully audit and retrieve the current teaching packet at session start:

```bash
python scripts/resolve_course_workspace.py \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --turn
```

Only when the current packet is no longer sufficient:

```bash
# Normal turn after resolving the canonical workspace:
python scripts/prepare_lesson_runtime.py turn --course-dir "<canonical-course-dir>"

# Optional full cached inspection:
python scripts/prepare_lesson_runtime.py build \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1

python scripts/prepare_lesson_runtime.py show \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --point-id week-03-p02
```

After validating correct answers, add `--next-turn` to a normal `update_learning_state.py --state-json <file>` invocation with automatic advance enabled. It does not mark the next point as taught.

Before a direct/manual course-owned write that has no guarded writer:

```bash
python scripts/resolve_course_workspace.py \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --write-check
```

Request a detailed standalone audit report when troubleshooting or reviewing maintenance signals:

```bash
python scripts/audit_course_workspace.py \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1
```

Audit several workspace roots before creating a duplicate or when course discovery finds more than one location:

```bash
python scripts/audit_course_workspace.py \
  --workspace /project-a/.ai-course-tutor \
  --workspace /project-b/.ai-course-tutor
```

Build, promote, and render a routine exercise in one command:

```bash
python scripts/build_exercise_contract.py \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --spec exercise-spec.json \
  --progress 2/10 --promote --render
```

Start from `assets/exercise-spec.json.template`. The lower-level validate/render pair remains available for repair, migration, and validator debugging:

```bash
python scripts/validate_exercise_contract.py \
  --contract .ai-course-tutor/courses/example-course-2026-s1/memory/exercise-contracts/week03-point02.json \
  --blueprint .ai-course-tutor/courses/example-course-2026-s1/indexes/blueprints/week-03.md \
  --progress 2/10 --promote --report text

python scripts/render_exercise_contract.py \
  --contract .ai-course-tutor/courses/example-course-2026-s1/memory/exercise-contracts/week03-point02.json \
  --blueprint .ai-course-tutor/courses/example-course-2026-s1/indexes/blueprints/week-03.md \
  --progress 2/10
```

Update state through the recommended exclusive JSON interface:

```bash
python scripts/update_learning_state.py --print-schema
python scripts/update_learning_state.py \
  --state-json state-update.json --dry-run
python scripts/update_learning_state.py \
  --state-json state-update.json
```

Use `assets/state-update.json.template` as the starting shape. The existing CLI flag interface remains available for compatibility.

Organize a visible selection or explicit request using `assets/note-selection.json.template`, saved under `memory/note-selections/`. Then update one existing learner-note surface without manually rewriting the rest:

```bash
python scripts/upsert_study_note.py \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --note notes/study-notes.md \
  --point-id week-03-p02 \
  --content-file point-note.md \
  --selection-file memory/note-selections/point-selection.json
```

## Performance Profile

The fast path changes orchestration, not teaching requirements. A routine point should normally require one point-slice read, one contract build/promote/render call, and one guarded state update. Reopen sources when exact formula, notation, quotation, visual, conflict, learner challenge, or coverage-gap verification is needed.

The skill cannot force a model setting. Use `medium` or `high` reasoning for routine teaching from a ready runtime. Reserve `high` or `xhigh` for first-time course analysis, blueprint construction or repair, migration, source conflicts, and complex exam marking.

Check the folder before publishing:

```bash
python scripts/check_distributable.py --skill-dir .
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## V2 And V3 Migration

V3.1.1 preserves existing course materials, personalized notes, and valid learner evidence. It does not treat a legacy workspace as ready until the workspace schema, blueprint, and current state agree.

```bash
python scripts/migrate_blueprint_v3_to_v31.py create-draft \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --lesson-id week-03

python scripts/validate_teaching_blueprint.py \
  --blueprint .ai-course-tutor/courses/example-course-2026-s1/indexes/teaching-blueprint.v31-draft.md \
  --promote --report text

python scripts/migrate_blueprint_v3_to_v31.py activate \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1
```

While migration is incomplete, the tutor may answer an explicitly requested local clarification but cannot continue formal teaching, issue exercises, score answers, record mastery, or advance progress.

Register or split a V3.1 blueprint into schema-2 lesson files:

```bash
python scripts/migrate_lesson_blueprints.py plan --course-dir <course-dir>
python scripts/migrate_lesson_blueprints.py create-draft --course-dir <course-dir>
python scripts/migrate_lesson_blueprints.py activate --course-dir <course-dir> --dry-run
python scripts/migrate_lesson_blueprints.py activate --course-dir <course-dir>
```

Legacy `sources.md`, handwritten learning state, and old course metadata use a separate conservative migration chain:

```bash
python scripts/migrate_legacy_workspace.py plan \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1

python scripts/migrate_legacy_workspace.py create-draft \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --safe-point-id week-03-p02 \
  --current-lesson week-03

python scripts/migrate_legacy_workspace.py validate-draft \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1

python scripts/migrate_legacy_workspace.py activate \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1 \
  --dry-run

python scripts/migrate_legacy_workspace.py activate \
  --course-dir .ai-course-tutor/courses/example-course-2026-s1
```

The source index and legacy managed snapshot are preserved verbatim, active originals receive timestamped backups, and activation is blocked if any original changed after draft creation. The selected recovery point always starts as `not_started`; historical `practiced` or `mastered` text remains visible history but is not converted into V3.1 evidence.

Legacy `introduced` and `guided` states are incomplete. A legacy `practiced` state is retained only when its recorded exercise evidence satisfies the V3.1 gates. This prevents old shallow checks or self-declared coverage from carrying false mastery into the new workflow.

## Privacy

The repository contains only the reusable skill. Course PDFs, transcripts, notes, datasets, extracted figures, and learning history belong in the project-local `.ai-course-tutor` workspace and should not be committed with the skill.

## Limitations

- The blueprint can cover only materials currently supplied.
- Script validation proves structural consistency, stable bindings, and file/hash agreement. It does not independently prove that the agent interpreted a PDF, transcript, figure, or lecturer statement correctly; source-fidelity audits must reopen the cited material.
- Video and audio are most reliable after transcription and selected-frame extraction.
- Figure quality depends on source quality and available local tools.
- The workflow improves consistency but does not replace course staff or official marking guidance.

## License

MIT License.
