# Note Emphasis Protocol

## Purpose

Make notes easier to scan and more likely to be read without making them noisy.

## Allowed Emphasis

Use Markdown emphasis consistently:

- `**Must remember:**` for content the user should actively memorize.
- `**Key idea:**` for the central intuition.
- `**Exam trigger:**` for words or conditions that signal a method.
- `**Common trap:**` for frequent mistakes.
- `<u>Personal warning:</u>` for a mistake the user personally made or nearly made.

## Wrong-Answer Emphasis

In marking feedback and selected notes related to a genuine learner error, make the mistaken relationship and its correct interpretation easy to find. Use red plus bold where supported:

```html
<span style="color:#c62828"><strong>[Common trap] Archiving retains data; it does not destroy it.</strong></span>
```

Translate the label and wording to the locked reply/note language. Emphasize the corrected relationship, not an unqualified false statement. Briefly explain what the learner confused and why the correct rule applies. Use this for actual learner errors, not a tutor coverage gap, an ambiguous question, or an invented weakness.

Some Markdown viewers strip inline colors. Keep the bold explicit label inside the HTML and provide a normal Markdown `**[Common trap] correct relationship**` fallback when color/HTML does not render. Do not claim guaranteed red across hosts. Leave formulas in proper math notation, with a red/bold warning caption explaining their error-prone conditions rather than altering course symbols. Do not turn every paragraph or option red.

This emphasis rule does not independently authorize unsolicited note entries: record all genuine errors in learning memory, and include the relevant correction when organizing selected content or an explicit mistake-note request.

Use bold for labels and important short phrases. Use underlining sparingly because it is visually strong and not equally supported by every Markdown renderer.

## Rules

- Emphasize only high-value content.
- Do not bold entire paragraphs.
- Do not mark everything as important.
- Keep formulas complete and in course notation.
- Explicitly say when a point must be memorized for exams.
- Highlight user-specific misunderstandings more strongly than generic warnings.
- In a selection-led entry, bold the selected core idea and its essential conditions, negations and exceptions together; do not leave a meaning-changing limitation visually hidden in supporting prose.
- Keep the learner's underline/selection distinct from the editor's emphasis: selecting a passage does not make every word an exam fact. Label added context **Necessary supplement** and keep formulas in math notation rather than wrapping LaTeX in bold markers.
