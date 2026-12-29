# Exercise Contract Protocol

## Purpose

Prevent a question from requiring a term, operation, answer structure, inference, or marking criterion that was only mentioned, displayed, planned, or added after the learner answered.

```text
mentioned != explained != demonstrated != eligible for assessment
```

The validated teaching blueprint controls the lesson plan. A validated exercise contract controls the exact question shown to the learner and the exact rubric used to mark it.

## Hard Eligibility Rule

Every atomic answer action must reference one stable relationship ID from the current blueprint and must have both:

1. an explanation locator showing the relationship was explicitly taught; and
2. a worked-example locator showing the same cognitive operation was demonstrated in a different context.

The contract's `point_id` must equal the blueprint's stable Point ID, not a mutable value such as `2/10`. Its source fingerprint must match the validated blueprint, and a normal post-point contract must preserve the blueprint's explicit `A# -> R#` mapping. The contract's `tested_relationship`, explanation locator, and worked-example locator must also match that relationship's canonical blueprint mappings; renaming unrelated material to an existing R ID is invalid.

Prior points may be reused when they satisfy both conditions. Merely naming a framework, placing it in a table, displaying a figure, or recording `taught` at point level is insufficient.

For an integrated exercise, knowing the component frameworks is not enough. If the exercise requires a new synthesis structure, response format, multi-framework decision sequence, or accountable recommendation, demonstrate that complete structure before testing it.

## Contract Location And Lifecycle

Store contracts under:

```text
memory/exercise-contracts/<exercise-set-id>.json
```

Prefer the reduced input shape in `assets/exercise-spec.json.template` with `scripts/build_exercise_contract.py`; the builder injects exact blueprint-controlled IDs, relationship text, locators, fingerprint, and hash. `assets/exercise-contract.json.template` remains the full stored-contract schema. A contract is immutable after the question is displayed. A repair or replacement question receives a new exercise-set ID and a new contract.

Use these exercise kinds:

- `learning_post_point`: 1-5 atomic actions under the adaptive workload plan.
- `learning_targeted_repair`: 1-3 atomic actions covering only unresolved relationships.
- `exam_review`: 3-15 atomic actions; preserve the school paper's complexity while maintaining evidence and rubric symmetry.
- `cold_diagnostic`: 1-15 atomic actions, only when explicitly requested and clearly labeled unscored unless the user requests scoring.

## Single-Choice Delivery

Use the locked reply language for all learner text, including display title and response instructions. Fence inline code with backticks. The builder stores display.locale for stable labels; never change issued contracts to relocalize. New exercises default to `response_type: single_choice`. Each action supplies `options` as 3-5 objects with consecutive `id` values A, B, C, ... and distinct, nonempty single-line `text`, plus one private `answer_key` naming exactly one option. Prefer four options. Keep `operation` faithful to the taught cognitive task; a choice can test calculation or interpretation without requiring an extra written justification. `expected_response_shape` is one option ID. The single rubric criterion judges the selected option; never silently require a written reason.

The renderer displays the question first, then the complete local premise, then one option per separated line. It emphasizes the entire question, shared context, local premise, and every option equally so required details are not visually demoted. Keep stored option text free of manual bold, HTML, answer ticks, or correctness annotations; the renderer applies uniform emphasis. The private key, evidence, and rubric are never rendered.

Before promotion, compare EACH action (including distractors, implied prerequisites and criterion) to the FINAL learner-visible explanation and a different worked case, not just the blueprint. Locate the precise teaching sentences; repair missing reasoning before issuing. For high-risk synthesis, prior gaps or interrupted delivery, pass `--lesson-text <exact teaching body without quiz>` to the builder with distinct literal excerpts as explanation_summary and worked_example_summary. This checks presence, not meaning. At scoring, withdraw any item missing from actual delivery. Never expose review output to learners.

Use plausible taught misconceptions as distractors. Review `--check-quality` before freezing a questionable draft; match specificity, qualifications and syntax rather than padding options. Check that exactly one answer is defensible under the stated conditions, distractors use taught terms, and emphasis/length/wording does not cue the key. Vary correct-option positions without a predictable pattern. Use a new scenario or decision, not a copied example or a trivial definition match. For a long school-style scenario, preserve its context and reasoning load; changing the response format must not simplify its substance. Promoted historical contracts remain immutable and retain their original short-answer format when no `response_type` is present. Use a new set ID when replacing a pending exercise.

Record choice evidence as choice-based application or recognition. Correct choices across all planned relationships can support `practiced`, but never assert unaided derivation, free-response construction, or full `mastered` from option selection alone. If the learner requests a real exam-format simulation, honor that explicit format choice and state any difference from choice-based practice.

## Atomic Action Rule

An atomic action has one operation, one target relationship, one expected response slot, and one rubric criterion.

Count separately:

- a selection and its justification;
- each requested classification;
- each calculation and each requested interpretation;
- each blank, correction, explanation, design choice, indicator, owner, timing decision, or outcome;
- every stakeholder or framework when the prompt requires separate outputs.

The scenario contains facts only. Do not hide requests in the scenario, sub-bullets, parentheses, or marking notes.

Bad:

```text
Choose a method, justify it, calculate the result, and explain the limitation.
```

Valid four-action form:

```text
A1 select the method
A2 state the decisive reason
A3 calculate the result
A4 explain one taught limitation
```

## Question-Rubric Symmetry

For every action:

- the prompt must explicitly request what the rubric will judge;
- the rubric has one criterion only;
- no criterion may depend on an untaught term, response convention, inference, or preferred wording;
- harmless wording that preserves course meaning must not become an extra criterion;
- the marker may not add completeness, ownership, evidence, indicator, format, or precision requirements after seeing the answer unless the prompt explicitly requested and teaching demonstrated them.

## Three Fresh Audits

Before validation, perform three independent checks from fresh perspectives. Do not reuse the question-generation rationale as audit evidence.

1. **Teaching-evidence audit:** before publishing, inspect the exact explanation and worked example that will accompany this exercise for every relation ID; publish them together once. Before marking, verify the explanation was actually delivered. Durable notes or a prepared draft cannot replace missing learner-visible teaching.
2. **Atomicity-and-load audit:** ignore intended difficulty and count every requested output. Split nested or compound actions and enforce the selected exercise-kind limit.
3. **Question-rubric-symmetry audit:** compare each rendered prompt with its sole marking criterion and reject hidden requirements.

Record a concise, specific evidence statement for each audit. `Looks good` or `covered above` is not evidence.

## Required Execution

Before displaying a question:

1. Prepare the complete explanation and worked example for the same final reply, or use an explanation already delivered. Do not publish the full explanation as commentary and repeat it in the final reply.
2. Create the reduced exercise specification, complete all three fresh audits, and do not show it yet.
3. For a routine point, build, promote, and render it in one atomic workflow:

   ```bash
   python scripts/build_exercise_contract.py --course-dir <canonical-course-dir> --spec <exercise-spec.json> --progress <current/lesson-total> --promote --render
   ```

   Display stdout verbatim. The builder writes status and hashes only after the assembled content passes validation. Do not run an identical dry-run first during ordinary teaching.

4. For repair, migration, or validation debugging of a full stored contract, the lower-level workflow remains available:

   ```bash
   python scripts/validate_exercise_contract.py --contract <contract.json> --blueprint <active-lesson-blueprint.md> --progress <current/lesson-total> --promote --report text
   python scripts/render_exercise_contract.py --contract <contract.json> --blueprint <active-lesson-blueprint.md> --progress <current/lesson-total>
   ```

5. Do not add another question, subpart, explanation request, or scoring condition around the rendered output.
6. Keep the rendered exercise-set ID visible. Bind learner answers by the delivery and clarification rules in `runtime-teaching-loop.md`; promotion alone is not display evidence. Pass the same promoted contract path to `update_learning_state.py`. The updater blocks pending, scored, or advancing exercise states when the contract is missing, invalid, stale against the blueprint hash, or inconsistent with the point, source fingerprint, or exercise-set ID.

## Failure Handling

If an action lacks valid evidence or the learner identifies an untaught dependency:

1. Withdraw that action as `Not counted - tutor coverage gap`.
2. Do not reinterpret prior mention, a table, or the question itself as teaching evidence.
3. Mark the blueprint stale if its eligibility or demonstration mapping was wrong.
4. Teach and demonstrate the missing relationship.
5. Create a new targeted-repair contract and question.
6. Remove any learner weakness, score, or progress that depended on the invalid action.

Never edit the old contract to make the historical question appear valid.
