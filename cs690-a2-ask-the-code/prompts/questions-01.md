# questions-01: Step 1, questions/questions.json

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06

Prompts typed (verbatim), plus the choices made in the assistant's question dialogs:

1. Dialog choice for Step 1: "Draft all ten together" (propose candidates from the
   requests code; I pick, edit and approve before the freeze).
2. Dialog choice on the first draft: "I want edits first".
3. "Let me review and approve questions"
4. "Review and approved questions"

Session summary: the assistant printed the source of each candidate function with line
numbers, drafted ten questions (nine answerable, one, q10, that the code cannot answer)
with expected file, function and answer, and wrote them to questions.json for review in
the editor. I reviewed the file and approved it; it was committed as "Freeze my questions".
