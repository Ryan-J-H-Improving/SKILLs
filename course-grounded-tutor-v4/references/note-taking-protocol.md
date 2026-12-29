# Note-Taking Protocol

## Contents

- [User-Selected Capture](#user-selected-capture)
- [Four Note Types](#four-note-types)
- [Course Map](#course-map)
- [Study Notes](#study-notes)
- [Exam Review Notes](#exam-review-notes)
- [Personalized Mistake Handling](#personalized-mistake-handling)
- [Note Language](#note-language)
- [Formula Stability](#formula-stability)
- [Figure Register And Delivery](#figure-register-and-delivery)
- [Warning Lifecycle](#warning-lifecycle)
- [Read-Only Note Audit](#read-only-note-audit)
- [Update Policy](#update-policy)

## User-Selected Capture

For the separate automatic midterm/final digest see `semester-review.md`. The rules below govern personal notes, not that digest.

The learner chooses what belongs in their notes. Capture only text they highlighted, underlined, selected, quoted for saving, or explicitly asked to record. Treat an explicit note request as a selection of its stated scope, not permission to summarize the entire course. Finishing a point, correcting an error, finding an exam topic, or using a good teaching image does not independently authorize a note entry.

Accept visible chat selections, annotated PDFs, screenshots of markings, or pasted excerpts. Use the selected range and its source/turn/page locator. If the host does not expose a selection, ask for the excerpt or marked screenshot once; never claim to have read invisible highlights. If an annotation is unreadable or its boundary matters, ask rather than guess. Preserve already visible selections across context recovery.

For each selected entry:

1. Verify its meaning against the surrounding course material. Group related selections and remove duplication without losing qualifications or the learner's correct wording.
2. Write a concise, readable entry in the locked note language. Distinguish the selected core from **Necessary supplement**; add only prerequisites, a short example, corrected misunderstanding, formula context, or a useful visual needed to understand that core. Do not expand it into an unrequested lesson summary.
3. Preserve complete selected formulas and relevant symbol meanings, units, assumptions and operations in course notation. Add unselected parts of a formula only when required to make the selected expression correct and intelligible, not a whole-course formula inventory.
4. Bold the core conclusion and every condition, negation or exception needed to interpret it correctly. Use **Must remember** only for genuinely identified memory targets. Keep other supporting prose readable without bolding every paragraph.
5. If a source crop or generated figure materially improves understanding or recall of this selected content, add it without requiring a separate image request. Pass all three independent figure checks, embed it directly with its source/type and a short caption, and register its delivery. Do not add decorative images or unrelated topics.
6. Save the selection provenance under `memory/note-selections/` using `assets/note-selection.json.template`. Use `scripts/upsert_study_note.py --selection-file <receipt.json>` for a point-note update; submit only the new selection; its receipt hash identifies the capture. Preserve old entries and user edits. A receipt records the learner's actual selection/request, not an invented authorization.

If the selected wording is incorrect, make the correction explicit and distinguish the learner's old statement from the correct course explanation. Mark a related genuine wrong-answer point in red and bold as specified in `note-emphasis-protocol.md`; never leave the false statement as the emphasized takeaway.

Progress, source registration, course-map navigation, teaching evidence and genuine misconception memory continue automatically in `memory/` and indexes. They are not learner-note capture. Keep new explanation/worked-example evidence in `memory/teaching-evidence.md` (or exact delivered-turn locators), so exercise gates do not force automatic study notes. Existing note evidence remains valid; do not rewrite old blueprints solely to change locators. Missing highlights never block teaching or imply lack of mastery.

## Four Note Types

Retain these user-visible surfaces; populate study/exam notes only from selections or explicit requests:

```text
notes/course-map.md
notes/study-notes.md
notes/exam-review-notes.md
notes/figure-notes.md
```

Maintain AI continuity separately in `memory/`.

## Course Map

`course-map.md` is the cumulative learner-facing navigation layer. It answers "which lecture covered this concept?" and helps future chats retrieve relevant sources quickly. Derive lesson presence and order from `indexes/blueprints/manifest.json`, and derive each lesson's point total from its registered blueprint; do not merge all point totals into one active denominator.

`notes/course-map.md` is the only canonical learner-facing map. A weekly or alternate map is permitted only as a derived view and must state `Derived from: notes/course-map.md`; it must not define a competing point order, status, or total.

Each entry should include:

- Concept name
- Registered source IDs
- Lecture or week
- Position within the lecture, such as `2/10`
- Slide pages
- Transcript range when known
- Related concepts
- Relevant formulas or symbols
- Note anchors
- Exam relevance

For each lecture or lesson, mirror the blueprint's ordered knowledge-point list so progress can be displayed numerically. The list must include the validated total and current point number. A mismatch blocks further teaching until repaired.

## Study Notes

Study notes are personalized course notes, not a generic summary.

Use this top-level structure:

1. Contents
2. Knowledge Points
3. Mistake Review

A temporary `Restart Status` or `Migration Status` section may appear during reconciliation. Other top-level sections should be folded under the three canonical sections or moved to the dedicated concept-map, exam-review, or progress surface.

`notes/study-notes.md` is the canonical study-note index. It may hold the detailed notes directly or link one or more local Markdown files as learner-facing detailed-note surfaces. When detailed weekly notes are used:

- link every active detailed note from the `Contents` section in `notes/study-notes.md` in the same update that creates it;
- keep linked note files inside the course project;
- treat the central file plus its explicitly linked Markdown files as one learner-facing note set for figure delivery, formula inventory, warning lifecycle, and freshness checks;
- do not duplicate a detailed weekly note back into the central index merely to satisfy the audit;
- do not count an unlinked or external Markdown file as delivered learner notes.

Rules:

- Write in `note_language`.
- Be concise and selection-led; an omitted unselected topic is not a note defect or permission to fill it automatically. Teaching itself must still cover the planned course content.
- Explain the learner's selected core sufficiently, adding only necessary context.
- Record selected or necessary supporting formulas with course notation.
- Explain every symbol and every non-obvious operation or transformation in each formula.
- Include user-specific clarifications for prior misunderstandings.
- Proactively insert useful images when they materially improve review; do not wait for the user to request them. Every image must first pass the three-pass validation in `figure-selection-rules.md`.
- Crop PPT/PDF screenshots to effective content only. Do not include unrelated slide text, decorations, or neighboring examples unless they are needed to understand the image.
- A `Useful Figure` section must contain an embedded image link. Do not make the user return to the original PPT/PDF just to see the figure.
- Do not write source-only placeholders such as "Course figure: PDF p. 10" as the full content of a useful-figure note.
- Prefer updating existing entries over appending duplicates.
- Preserve useful course figures or AI teaching aids only when they help the user.
- Use `scripts/upsert_study_note.py --selection-file <receipt.json>` only for selection-backed updates to an existing note surface. It appends one capture to the managed point block atomically and preserves the rest of the file.
- When the central index exceeds about 64 KB or contains detailed material for more than three lessons, prefer an existing linked lesson-local note surface for new detail. Keep the central file concise; size alone is a maintenance signal, not a teaching blocker.

Use this shape:

```md
#### Useful Figure

![<short descriptive alt text>](../extracted/figures/<validated-crop>.png)

- Caption: <why this figure helps>
- Type: Course figure
- Source: <slides or PDF page>
- Source ID: <registered source ID>
- Validation: passed relevance, fidelity, and usability checks
```

If extraction is temporarily impossible, use a temporary pending block instead of pretending the note is complete:

```md
#### Useful Figure

Image pending: <reason extraction could not be completed>.
Source candidate: <slides or PDF page>.
Next action: extract the key figure only, validate it, then replace this block with an embedded image.
```

## Exam Review Notes

Exam review notes are for fast recall and exam performance.

Use this top-level structure:

1. Contents
2. High-Frequency Topics
3. Formula Sheet
4. Question Patterns
5. Mistake Review

Rules:

- Keep topic explanations compact.
- Keep formulas, symbol explanations, and operation meanings complete.
- Record trigger words and conditions for selecting methods.
- Record expected answer structures and marking points.
- Emphasize the user's recurring exam-style errors.
- Do not automatically copy formulas or exam topics during learning or review. Populate this surface when the learner selects material for revision notes or explicitly requests a revision/formula sheet, within that selected scope. Keep included formulas complete; label exam frequency unknown unless school assessment evidence supports it.
- Do not populate High-Frequency Topics, Question Patterns, marking points, or school-style claims from ordinary lecture presence alone.

## Personalized Mistake Handling

When selected content concerns a misconception, or the learner explicitly asks to save its correction, include:

- The user's previous incorrect thinking
- Why it is wrong
- The correct course-based explanation
- A short future warning or trigger pattern

Record genuine misconceptions automatically in learning memory, but do not automatically copy every mistake into user notes. Correct an existing note's factual error narrowly and transparently; that maintenance does not authorize adding unrelated mistakes.

## Note Language

Default notes to `reply_language`. Change note language only on explicit user request. A temporary user message in another language does not change note language.

## Formula Stability

Use LaTeX-style display math for important formulas:

```text
\[
SE(\bar{X}) = \frac{\sigma}{\sqrt{n}}
\]
```

Then explain symbols:

```text
- `SE(\bar{X})`: standard error of the sample mean
- `\sigma`: population standard deviation
- `n`: sample size
```

If the course uses a different symbol, use the course symbol, not the generic symbol.

## Figure Register And Delivery

`notes/figure-notes.md` is the validation and delivery register; it is not a second copy of study notes and must not be generated by deleting every figure absent from `study-notes.md`.

Every registered figure must record exactly one delivery status:

- `embedded`: a working image link is present at the related concept in `notes/study-notes.md` or in a local detailed-note surface explicitly linked from its `Contents` section.
- `pending_insertion`: validation passed, but insertion is unfinished; record the target note anchor and next action.
- `reference_only`: the figure is valid but deliberately omitted because it is redundant or low-value for the learner-facing notes; record the reason.
- `archived`: the figure was superseded or removed; record the replacement or reason.

An image embedded in study notes must have a matching figure-register entry. A register entry marked `embedded` without a study-note image is inconsistent. A `Saved file` line without an embedded register preview is incomplete and should be repaired when the figure is next touched.

## Warning Lifecycle

Do not delete a personal warning merely because a point later becomes `mastered`; relapse protection can remain useful. Give each personal warning one status:

- `active`: the misconception is unresolved or recently repeated.
- `monitor`: corrected, but still worth checking during spaced review.
- `resolved`: repeated independent evidence shows the old mental model no longer recurs; retain a concise historical note or archive it during note maintenance.

Change warning status only from learner evidence. Tutor confidence, point position, or a legacy `mastered` label is insufficient.

## Read-Only Note Audit

`scripts/audit_course_workspace.py` reports note health without rewriting learner notes. It checks:

- required and unexpected central study-note top-level sections;
- missing or out-of-project detailed-note links declared by the central index;
- empty exam-note and formula counts as descriptive information, not demands to auto-fill unselected content;
- images across the central index and linked detailed-note surfaces that are absent from the figure register;
- registered figures with unknown, pending, or contradictory delivery state;
- broken Markdown image links and register entries without previews;
- timestamps as descriptive information, without treating learning activity since the last selection as a note backlog;
- personal warnings without lifecycle status;
- course-map companion files without a declared canonical source.

Note warnings do not by themselves block formal teaching. Show a compact health signal at session start when warnings exist, repair low-risk metadata at the next safe boundary, and use a separately reviewed migration for large content moves.

## Update Policy

Create or expand note content only from a learner selection or an explicit save/organize request. A standalone comment such as "that was helpful" is feedback, not a new capture request; a marked passage supplied for this workflow is already sufficient and needs no repeated confirmation. Combine multiple pending selections when requested, and remember unsaved selections without interrupting each teaching turn.

Necessary images, emphasis, source citations and explanatory supplements are included within the authorized entry; no extra authorization is required for each helpful addition. Existing-note maintenance may repair a broken link, factual error, figure state or warning status without expanding the content scope. Never delete old notes or rebuild them automatically after this policy change.

When uncertain whether to overwrite, merge, or create a separate entry, ask the user with clear options.
