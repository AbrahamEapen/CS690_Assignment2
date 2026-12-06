# Provenance Ledger

Write one entry per reviewable change or experiment, when the work is done. Use exactly
the schema in HANDOUT.md. Put the prompts you typed into AI tools in `prompts/` and name
the file in the entry's `prompts` field.

## Worked example (not graded; leave it here and add your entries under "My entries")

This shows the level of detail expected. The commit SHAs, dates and numbers are made up.

```
## Entry 2
artifact:  askcode/split.py at commit 3f2a9c1
tool:      GitHub Copilot Chat in VS Code, model Claude Haiku 4.5, 2026-09-22
prompts:   asked for an ast loop that returns methods with class-qualified names;
           prompts/split-01.md
review:    read every line; rejected its use of ast.walk, which also returned nested
           functions and broke rule 1; rewrote the loop over tree.body and class bodies
           myself; kept its decorator handling after checking it against rule 3
checks:    pytest tests/test_split.py: 8 passed
evidence:  HANDOUT Step 2, split.py docstring rules 1 to 6
risk:      I did not test a file with Windows line endings

## Entry 5
artifact:  results/top3_words_five_part.csv at commit 8d41e07
tool:      askcode run_eval, anthropic claude-haiku-4-5-20251001, 2026-09-23
prompts:   the five-part prompt in askcode/prompt.py at commit 8d41e07;
           prompts/five-part-v1.md
review:    read all ten replies and marked the correct column against questions.json
checks:    python -m askcode.run_eval --search words --context top3 --prompt five_part:
           valid JSON 10 of 10, right place 6 of 10
evidence:  HANDOUT Step 5
risk:      one run only; a fresh run may answer differently
dataset:   questions/questions.json at commit 51c0e2a; corpus requests v2.32.3
result:    correct 6 of 10, 24,113 input tokens; results/top3_words_five_part.csv
changed:   two misses were retrieval failures, so I looked at why word search missed
           them before touching the prompt
```

## My entries

## Entry 1
artifact:  .env settings (not committed) and the .venv environment; provider openai, model
           gpt-5.6-luna (default, AI_MODEL left blank); prices $0.10 per million input tokens
           and $0.50 per million output tokens, from https://openai.com/api/pricing/ on
           2026-12-06 (cached input $0.01 per million is listed there but not used by run_eval)
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   switched from Anthropic to OpenAI; gave the prices I looked up; prompts/setup-01.md
review:    I looked the prices up myself on OpenAI's pricing page and pasted my key into .env
           myself; checked that .env is git-ignored (git check-ignore) before any commit;
           set AI_PROVIDER=openai so an Anthropic key added later cannot switch provider
checks:    python -m askcode.check_setup: All checks passed (Python 3.12.3, corpus 18 files
           and 5,642 lines, AI call 13 tokens in and 4 out, embedding model 384 numbers)
evidence:  HANDOUT Step 0, README Setup steps 1 to 5
risk:      prices can change after 2026-12-06; costs in results use these two numbers

## Entry 2
artifact:  askcode/split.py at commit bcf3fef
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   asked for a walkthrough of the handout; the assistant wrote split_file and
           split_corpus with ast; prompts/split-01.md
review:    the assistant checked the code against docstring rules 1 to 6: only tree.body
           and the bodies of module-level classes are walked (no ast.walk, so nested
           functions, nested classes and defs inside if/try blocks are skipped);
           start_line takes the earliest decorator line; text is sliced from
           source.split("\n"), not splitlines; files sorted by forward-slash relative path.
           I read every line of split_file and split_corpus against rules 1 to 6, and
           questioned two design choices: walking tree.body instead of ast.walk (rule 1:
           ast.walk would also return nested functions) and split("\n") instead of
           splitlines (rule 4: keeps line numbers in step with ast). I kept both
checks:    pytest tests/test_split.py: 8 passed (230 chunks; should_strip_auth is
           sessions.py lines 127 to 157)
evidence:  HANDOUT Step 2, split.py docstring rules 1 to 6, RUBRIC A1 and A6
risk:      not tested on a file with Windows line endings or a syntax error; async def
           inside a class is handled by the same branch but has no public test

## Entry 3
artifact:  questions/questions.json at commit cbb60a1
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   asked to draft ten questions together, then reviewed and approved them;
           prompts/questions-01.md
review:    the assistant printed each candidate function with line numbers and drafted
           questions and expected answers from that source; I reviewed the draft in
           questions.json in my editor and approved all ten before the freeze commit.
           Kept q10 (PyPI downloads) as the question the code cannot answer; q05, q06
           and q08 are worded without the function's own words to test meaning search
checks:    pytest tests/test_questions.py: 4 passed; committed before any results
           ("Freeze my questions")
evidence:  HANDOUT Step 1, RUBRIC B1 and B2
risk:      an expected answer may be read too strictly or too loosely when marking;
           q09's "once" depends on num_401_calls starting at 1, which is set outside
           handle_401

## Entry 4
artifact:  askcode/search_words.py at commit d36351e; results/retrieval_words.csv at commit d6e6258
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   continuation of the walkthrough; the assistant wrote search_words from the
           docstring rules; prompts/search-words-01.md
review:    checked each docstring rule against the code: the question is a set minus
           STOPWORDS, words absent from every chunk are dropped, the score is rounded
           with round(score, 6), and sorting on (-score, index) keeps ties in chunk order;
           recomputed the handout's weights to confirm the formula.
           I read every line against scoring rules 1 to 6 and looked into the four misses
           (q02, q03, q06, q09): there is no stemming, so "raised" does not match "raise"
           in q02, and common words gave other functions higher scores. I changed
           nothing, because the docstring fixes the formula
checks:    pytest tests/test_search_words.py: 7 passed; df("authorization") = 8, weight
           3.36 and df("self") = 155, weight 0.39, both as in HANDOUT Step 3;
           python -m askcode.run_eval --search words --no-ai: right function in top 3 for
           5 of 9 answerable questions; python -m askcode.check_freeze: PASS
evidence:  HANDOUT Step 3, search_words.py docstring rules 1 to 6, RUBRIC A2 and A6
risk:      the search has no stemming or synonyms, so paraphrased questions miss
           (q02, q03, q06, q09); these feed Step 5's fault analysis rather than a change
           to the search

## Entry 5
artifact:  askcode/prompt.py and askcode/answer.py at commit 7cae1d4
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   continuation of the walkthrough; the assistant wrote the five-part prompt and
           the reply check from the docstrings; prompts/prompt-answer-01.md
review:    the assistant checked the prompt against requirements 1 to 6 (SYSTEM is a
           module constant, so it is identical for every question; the example question
           is not one of my ten; the not-found rule uses the exact phrase and null) and
           checked parse_reply against rules 1 to 5 (bool is refused as line via
           type(line) is int; any unexpected exception becomes BadReply).
           I read the five-part prompt myself: the Goal, Inputs and outputs, Rules,
           Example and Reply format parts. I did not read parse_reply line by line; for
           it I rely on the tests and the assistant's extra edge-case script
checks:    pytest tests/test_prompt.py tests/test_answer.py: 22 passed; a manual script
           with 9 extra bad replies: all 9 raised BadReply with the rule named
evidence:  HANDOUT Step 4, prompt.py requirements 1 to 6, answer.py rules 1 to 5, RUBRIC A3, A4 and A6
risk:      I have not read parse_reply line by line myself; an uppercase ```JSON fence
           is refused, which the docstring allows but does not require; a whitespace-only
           file string is accepted, because rule 4 says only "non-empty"

## Entry 6
artifact:  askcode/search_meaning.py at commit a92c4f9; results/retrieval_meaning.csv at commit fb6f7e2
tool:      Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06;
           local embedding model BAAI/bge-small-en-v1.5 through askcode/embed.py
prompts:   continuation of the walkthrough; the assistant wrote cosine and MeaningIndex;
           prompts/search-meaning-01.md
review:    the assistant checked rules 1 to 4 of __init__ and 1 to 3 of search, and
           rejected its first version, which skipped embed_passages for an empty chunk
           list; the defaults are looked up from askcode.embed at call time.
           I read every line of cosine and MeaningIndex against the docstring and agreed
           with that fix: rule 3 requires embed_passages to be called exactly once, even
           for an empty list
checks:    pytest tests/test_search_meaning.py: 6 passed; pytest (all public tests):
           47 passed; python -m askcode.run_eval --search meaning --no-ai: right function
           in top 3 for 9 of 9 answerable questions
evidence:  HANDOUT Step 7, search_meaning.py docstring, RUBRIC A5, A6, B3, B4 and C4
risk:      the rank comparison is one run of one embedding model; ties in cosine are
           unlikely with real vectors, so tie order is only covered by the fake-model tests
dataset:   questions/questions.json at commit cbb60a1; corpus requests v2.32.3 (230 chunks)
result:    hit in top 3: meaning 9 of 9 against words 5 of 9 (results/retrieval_words.csv);
           ranks words to meaning: q01 3 to 1, q02 miss to 1, q03 miss to 3, q04 3 to 2,
           q05 1 to 2, q06 miss to 1, q07 1 to 1, q08 1 to 1, q09 miss to 1;
           results/retrieval_meaning.csv
changed:   meaning search wins on paraphrased questions (q02, q06, q09), and word search
           wins q05 because "login" appears in only 1 of 230 functions (weight 5.44) and
           get_netrc_auth also shares "auth", "host" and "pass"; I
           kept word search as the top3 context for Steps 5 and 6, as the handout requires,
           and will use these ranks in REPORT section 4

## Entry 7
artifact:  results/top3_words_five_part.csv, whole_five_part.csv and gold_five_part.csv;
           replies at commit 9aec437, marks at commit 79cd24d
tool:      askcode run_eval, openai gpt-5.6-luna, 2026-12-06; marking helped by Claude Code
           (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   the five-part prompt in askcode/prompt.py at commit f1c4bfd; my run approval and
           marking decisions in prompts/experiments-01.md
review:    read all 30 replies next to my expected answers and marked the correct column;
           decided three borderline rows myself: top3 q08 yes (hostname matching is right,
           the IP branch is left out), whole q05 yes ("the netrc file" answers where,
           although it cites the caller Session.prepare_request), gold q05 no (it names a
           non-existent ~/._netrc and reverses the order of ~/.netrc and ~/_netrc)
checks:    dry runs first: estimated input $0.0023, $0.0544 and $0.0009;
           python -m askcode.run_eval --search words --context top3 --prompt five_part:
           valid JSON 10 of 10, right place 6 of 10, $0.0025;
           python -m askcode.run_eval --context whole --prompt five_part: valid JSON 10 of
           10, right place 9 of 10, $0.0552;
           python -m askcode.run_eval --context gold --prompt five_part: valid JSON 10 of
           10, right place 10 of 10, $0.0011;
           a rerun after marking made no new replies (still 40 in ai_replies/) and changed
           only the correct column
evidence:  HANDOUT Step 5, RUBRIC B3, B4, B5, C1, C2 and C5
risk:      one run each, and a fresh run may answer differently; the marks are my judgement
           against one-sentence expected answers
dataset:   questions/questions.json at commit cbb60a1; corpus requests v2.32.3
result:    correct: top3_words 6 of 10 (21,919 input tokens, $0.0025), whole 10 of 10
           (548,938 input tokens, $0.0552), gold 9 of 10 (8,212 input tokens, $0.0011);
           all four top3 misses (q02, q03, q06, q09) have hit = no and gold = yes, so all
           are retrieval failures; Table 2 and Table 3 of python -m askcode.summary
changed:   I left the prompt alone, because generation was never the fault in top3; the
           fix that would help is retrieval: meaning search (Step 7) found all four missed
           functions in its top 3

## Entry 8
artifact:  results/top3_words_minimal.csv; replies at commit 9aec437, marks at commit 79cd24d
tool:      askcode run_eval, openai gpt-5.6-luna, 2026-12-06; analysis helped by Claude Code
           (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5), 2026-12-06
prompts:   the given build_prompt_minimal in askcode/core.py; prompts/minimal-01.md
review:    read all 10 replies and marked correct; re-ran parse_reply on the 7 rejected
           replies to see which rule failed: 6 gave line as a string or range ("766-770",
           "approximately 190") and q04 gave answer as a list; also saw that on q02, q03,
           q06 and q09 the minimal replies answered from memory although the right
           function was not in the code shown
checks:    python -m askcode.run_eval --search words --context top3 --prompt minimal:
           valid JSON 3 of 10, right place 3 of 10, 18,239 input tokens, $0.0027
evidence:  HANDOUT Step 6, RUBRIC B3, B4, B5 and C3
risk:      one run only; "answered from memory" is read from the reply text, not measured
dataset:   questions/questions.json at commit cbb60a1; corpus requests v2.32.3; the same
           word-search top 3 as top3_words_five_part
result:    minimal against five-part: valid JSON 3 against 10, right place 3 against 6,
           correct 3 against 6; results/top3_words_minimal.csv and Table 2
changed:   kept the five-part prompt; its Reply format and Rules parts (integer line,
           answer only from the code shown) are what the minimal prompt lacked
