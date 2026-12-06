# experiments-01: Step 5, three five-part runs and marking

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06.
The runs themselves sent the five-part prompt in askcode/prompt.py (commit f1c4bfd) to
openai gpt-5.6-luna; every reply is saved in ai_replies/.

Prompts typed and dialog choices (verbatim):

1. Dialog choice: "Run all four (Recommended)" after the assistant showed the dry-run
   estimates (about $0.06 input in total).
2. Marking dialog choices: top3_words_five_part q08 "yes (Recommended)";
   whole_five_part q05 "yes (Recommended)"; gold_five_part q05 "no (Recommended)".

Session summary: the assistant printed every reply next to my expected_answer and
proposed a mark for each row; the clear-cut rows followed the handout rule (valid_json =
no is no; for q10, yes only if the reply says not found), and I decided the three
borderline rows above. The assistant wrote the marks with the same csv settings as
run_eval and checked that only the correct column changed and that the marks survive a rerun.
