# split-01: Step 2, askcode/split.py

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06

Prompts typed (verbatim):

1. "Review CS690_Assignment2 repo. take no action. I want to complete the Handout.md file
   adhering to the Rubric.md file. How long to complete ?"
2. "Walk me thru completing the Handout.md file. Adhere to the Report.md file . Prompt me
   for any questions or validation. Update the Ledger.md accordingly."

Session summary: the assistant read the split.py docstring (rules 1 to 6) and
tests/test_split.py, then wrote split_file and split_corpus with the ast module:
it walks tree.body for module-level def/async def and one level into module-level
classes, starts each chunk at the first decorator line, slices the file split on "\n",
and sorts files by their forward-slash relative path.
