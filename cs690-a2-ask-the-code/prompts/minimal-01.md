# minimal-01: Step 6, the minimal prompt run

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06.
The run sent the given build_prompt_minimal (askcode/core.py) to openai gpt-5.6-luna on
the same word-search top 3 as the five-part run; the replies are in ai_replies/.

Prompts typed: the "Run all four (Recommended)" choice in prompts/experiments-01.md
covers this run. No prompt was written for it: the minimal prompt is given code.

Session summary: the assistant re-ran parse_reply on every rejected minimal reply to
name the rule each one broke, then compared the replies with the five-part run.
