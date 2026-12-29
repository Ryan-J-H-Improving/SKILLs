# SKILLs

**English** · [简体中文](./Course%20Grounded%20Tutor/course-grounded-tutor-v4/README.zh-CN.md) · [日本語](./Course%20Grounded%20Tutor/course-grounded-tutor-v4/README.ja.md) · [한국어](./Course%20Grounded%20Tutor/course-grounded-tutor-v4/README.ko.md) · [Español](./Course%20Grounded%20Tutor/course-grounded-tutor-v4/README.es.md)

**[Course Grounded Tutor](./Course%20Grounded%20Tutor/course-grounded-tutor-v4)** builds short lessons from your slides and transcripts, then tests only the reasoning you have seen. Change the guide language above without changing your teaching or note language.

## Skills

| Skill | Description |
| --- | --- |
| [course-grounded-tutor-v4](./Course%20Grounded%20Tutor/course-grounded-tutor-v4) | **Recommended: V4.1.0.** Automatic weekly consolidation into one exam digest, learner-highlighted notes with necessary context, validated images and clear error emphasis, plus grouped practice, validated runtimes and canonical workspace enforcement. |
| [course-grounded-tutor-v3](./Course%20Grounded%20Tutor/course-grounded-tutor-v3) | V3.12.0, the final V3 release. |
| [course-grounded-tutor-v2](./Course%20Grounded%20Tutor/course-grounded-tutor-v2) | Previous V2 workflow, retained for version history and comparison. |
| [course-grounded-tutor](./Course%20Grounded%20Tutor/course-grounded-tutor) | Original V1 workflow, retained as the first stable release. |

## Current Release

`course-grounded-tutor-v4` is the maintained installation path. If you installed V4 under the former `course-grounded-tutor-v3` name, install the V4 folder separately and disable the old entry. Keep your project’s `.ai-course-tutor` directory intact. V4.1.0 organizes user-highlighted or explicitly requested material into personalized notes and maintains a separate cumulative exam digest at week close. It retains grouped practice and workload checks, validated local runtimes, and optional ChatGPT delegation limited to expensive preparation or review.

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

Each skill has a folder containing its installable versions:

```text
Course Grounded Tutor/course-grounded-tutor-v4/
  SKILL.md        # Main Codex skill instructions
  README.md      # Human-readable overview
  agents/         # Optional agent configuration
  assets/         # Optional templates or reusable files
  references/     # Detailed protocols and supporting rules
  scripts/        # Optional helper scripts
```

## Usage

Clone or download this repository, then open the skill folder and copy only the versioned subfolder you want to use into your agent's skill directory.

For example, to install the current release in Codex:

```text
~/.codex/skills/course-grounded-tutor-v4
```

On Windows, this is usually:

```text
%USERPROFILE%\.codex\skills\course-grounded-tutor-v4
```

Then start a new Codex chat and invoke it with:

```text
Use $course-grounded-tutor-v4 to teach from these lecture slides and transcript.
```

Other agents can use the same `SKILL.md` and supporting files when they support Agent Skills-style instructions and local Python execution. `agents/openai.yaml` is an optional Codex adapter.

## License

This repository is licensed under the [MIT License](./LICENSE).
