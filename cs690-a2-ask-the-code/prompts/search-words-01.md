# search-words-01: Step 3, askcode/search_words.py and the retrieval_words run

Tool: Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06

Prompts typed: none new for this step. It continues the walkthrough requested in
prompts/split-01.md ("Walk me thru completing the Handout.md file ... Prompt me for any
questions or validation. Update the Ledger.md accordingly.").

Session summary: the assistant read the search_words docstring (scoring rules 1 to 6) and
tests/test_search_words.py, wrote the function (question word set minus STOPWORDS,
df over chunk word sets of name + "\n" + text, weight log(N/df), score rounded to 6
places, sorted by (-score, original index), at most k with score > 0), checked the two
weights quoted in HANDOUT Step 3, then ran the free retrieval experiment.
