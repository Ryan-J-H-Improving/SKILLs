# Optional ChatGPT Delegation Protocol

## Purpose

Use a compatible `codex-with-chatgpt` bridge to move a bounded, high-cost source-analysis or independent-review pass out of the routine Codex teaching loop. This is an optimization and second perspective, not a new teaching authority. Codex retains source verification, validation, learner interaction, file writes, and final responsibility.

Delegation does not automatically reduce total model usage. It reduces repeated Codex work only when one expensive analysis is persisted into a validated course artifact and reused. Calling ChatGPT for every knowledge point duplicates context and is prohibited.

## Eligibility Gate

Delegate only when all of the following are true:

1. A compatible C2C skill or bridge is available.
2. The connector is bound to the exact project root that owns the canonical course workspace.
3. No current validated artifact already answers the same task for the same source fingerprint and blueprint identity.
4. The task is one of the high-cost cases below.

Eligible high-cost cases:

- first-pass whole-course or whole-lesson synthesis across several slides, transcripts, assessments, or readings;
- creation or structural repair of a lesson blueprint when ordering, prerequisites, terminology, formulas, visuals, or source conflicts require substantial comparison;
- mapping several past papers or school assessment sets into exam topics and school-style patterns;
- auditing every remaining point after repeated tutor coverage failures;
- an independent final review before activating a consequential resegmentation, migration, or source-conflict decision.

Never delegate:

- loading or teaching one point from a ready lesson runtime;
- ordinary clarification, formula walkthrough, or visual explanation;
- exercise specification, rendering, answer marking, or one-round remediation;
- learning-state, note, figure-register, or progress writes;
- a task already represented by a current validated course map, blueprint, assessment-pattern record, or reviewed migration artifact.

## Workspace And Privacy Gate

Derive the project root from the canonical course directory, normally the directory that contains `.ai-course-tutor/`. Do not bind C2C to the distributable skill folder, a parent containing unrelated courses, a reference mirror, or whichever workspace is already connected.

Before first setup, disclose that an OAuth-protected read-only connector will expose allowed files under that project root to ChatGPT. Read-only access can still disclose course materials and learning memory. Follow the installed C2C lifecycle for connection choice, setup, pairing, and verification. Do not silently create a public connection while the learner is waiting for a routine point.

Before every delegated task, verify through `workspace_info` that the connector reports the expected project root and workspace name. A connector for another repository or course is a hard mismatch. If setup is missing, broken, or declined, continue locally with the appropriate reasoning effort; do not block an otherwise ready lesson.

For an existing authorized binding, check the bridge only when entering an eligible high-cost task. If it is stopped, use the C2C repair lifecycle to resume it. Temporary tunnel addresses can change after restart: compare the live URL with the URL actually shown in ChatGPT's connector settings and saved connection record. A green local `doctor` report alone is not an end-to-end check. Verify a remote `workspace_info` call and one harmless allowed read through the selected connector before declaring repair complete. Store the verified connector identity and conversation binding locally, outside the distributable skill. On failed verification, disclose that this task ran locally; do not silently imply delegation took place or repeat setup on every point.

## One-Pass Handoff

Use the C2C PLAN and review state machine, but label the goal as teaching analysis. Keep the control message below 1 KB and never paste files, transcripts, PDFs, diffs, or logs into the conversation. ChatGPT must read allowed material through the bound connector.

The INIT goal must identify:

- task kind;
- course and lesson IDs;
- current source fingerprint;
- current blueprint hash when one exists;
- the artifact Codex intends to create or repair;
- the exact questions that need a second analytical perspective.

Ask ChatGPT to return a compact plan containing:

- source locators used;
- proposed dependency order and narrative bridges;
- terminology, notation, formula, visual, and assessment risks;
- conflicts or uncertainties that require Codex verification;
- concrete artifact-level recommendations, without learner-facing filler.

Codex then reopens the cited source locators, applies only supported recommendations, builds or repairs the local artifact, and runs the normal course validators. Do not redo the complete cross-source analysis merely to produce a second prose summary.

After local validation, send one compact EXECUTED message and ask ChatGPT to inspect the resulting artifact through the connector. One review pass is the default. Repeat only for a substantive source, ordering, or validation defect. Codex decides whether DONE is justified.

## Cache And Invalidation

The validated artifact is the cache:

- cumulative sequencing belongs in `notes/course-map.md`;
- lesson execution belongs in the promoted lesson blueprint and manifest;
- exam-style evidence belongs in the school-assessment and exam-review records;
- migration or repair decisions belong in their reviewed manifests and backups.

Do not delegate the same task again while course ID, lesson ID, source fingerprint, blueprint hash, and task purpose are unchanged. A new chat, context compression, model change, or learner message language is not cache invalidation.

Delegate again only when relevant sources change, the blueprint becomes stale, repeated tutor failures expose a real structural gap, or a materially different exam corpus is added.

## Failure And Fallback

- Wrong workspace: stop the delegation and use or configure the correct project connector.
- Missing setup: offer one-time setup outside the routine teaching turn; continue locally if declined.
- ChatGPT timeout: inspect the same saved conversation; do not resend INIT or create duplicates.
- Unsupported or weak plan: ask once for the missing source-grounded detail, then fall back to Codex.
- Source disagreement: Codex resolves it under course source priority and records the conflict.
- C2C unavailable: preserve the normal skill behavior. Optional delegation never weakens a gate and never blocks a ready fast path.
