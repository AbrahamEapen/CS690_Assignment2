# prompt-answer-01: Step 4, askcode/prompt.py and askcode/answer.py

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06

Prompts typed: none new for this step; it continues the walkthrough requested in
prompts/split-01.md.

Session summary: the assistant read both docstrings and tests/test_prompt.py and
tests/test_answer.py, then wrote:
- prompt.py: a constant SYSTEM string with the five labelled parts (Goal, Inputs and
  outputs, Rules, Example, Reply format). The example uses the handout's own
  should_strip_auth question, not one of my ten. The user part is "Code:", the
  format_chunk blocks separated by blank lines (or NO_CODE), "Question:", then the question.
- answer.py: parse_reply, which strips the reply, allows one ``` or ```json fence, and
  requires one JSON object with exactly answer, file and line and the right types.
  Duplicate keys are refused, and every other exception is wrapped in BadReply.
Then it tried edge cases beyond the public tests (duplicate keys, 3.0 as line,
whitespace answer, empty file, text after the fence, a ```python fence).
