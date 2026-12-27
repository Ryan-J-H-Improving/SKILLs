# SKILLs
A platform-aware AI tutoring skill for students who want teaching grounded in their actual course materials instead of generic explanations.

Personal Codex skills distilled from real study, work, and life experience.

This repository collects Codex skills I created from practical problems I have personally encountered. Each skill is meant to capture a reusable workflow, not just a one-time prompt.

## Skills

| Skill | Description |
| --- | --- |
| [course-grounded-tutor-v3](./course-grounded-tutor-v3) | **Recommended: V4.0.0.** Automatic weekly consolidation into one exam digest, learner-highlighted notes with necessary context, validated images and clear error emphasis, plus grouped practice, validated runtimes and canonical workspace enforcement. |
| [course-grounded-tutor-v2](./course-grounded-tutor-v2) | Previous V2 workflow, retained for version history and comparison. |
| [course-grounded-tutor](./course-grounded-tutor) | Original V1 workflow, retained as the first stable release. |

## Current Release

`course-grounded-tutor-v3` is the maintained installation path (kept stable for upgrades). V4.0.0 organizes user-highlighted or explicitly requested material into personalized notes and maintains a separate cumulative exam digest at week close. It retains grouped practice and workload checks, validated local runtimes, and optional ChatGPT delegation limited to expensive preparation or review.

## Purpose

The goal of this repository is to turn real experiences into reusable AI workflows.

These skills are built around problems such as:

- studying real courses with large amounts of material
- keeping AI explanations grounded in official course sources
- preserving teacher-specific notation, terminology, and emphasis
- maintaining stable reply and note languages across chats
- tracking weak points, mistakes, and mastery over time
- turning learning sessions into concise study and exam-review notes

## Repository Structure

Each skill lives in its own folder:

```text
skill-name/
  SKILL.md        # Main Codex skill instructions
  README.md      # Human-readable overview
  agents/         # Optional agent configuration
  assets/         # Optional templates or reusable files
  references/     # Detailed protocols and supporting rules
  scripts/        # Optional helper scripts
```

## Usage

Clone or download this repository, then copy the versioned skill folder you want to use into your agent's skill directory.

For example, to install the recommended V3 release in Codex:

```text
~/.codex/skills/course-grounded-tutor-v3
```

On Windows, this is usually:

```text
%USERPROFILE%\.codex\skills\course-grounded-tutor-v3
```

Then start a new Codex chat and invoke it with:

```text
Use $course-grounded-tutor-v3 to teach from these lecture slides and transcript.
```

Other agents can use the same `SKILL.md` and supporting files when they support Agent Skills-style instructions and local Python execution. `agents/openai.yaml` is an optional Codex adapter.

## License

This repository is licensed under the [MIT License](./LICENSE).
