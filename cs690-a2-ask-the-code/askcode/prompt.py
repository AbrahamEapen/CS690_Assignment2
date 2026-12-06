"""Step 4, part A: the five-part prompt from the Week 3 slides.

YOUR CODE. Read HANDOUT.md, Step 4, first.
Check your work with:  pytest tests/test_prompt.py
"""

from __future__ import annotations

from askcode.core import NO_CODE, Chunk, Prompt, format_chunk


SYSTEM = """\
Goal:
Answer a developer's question about the Python `requests` library, using only the code
you are shown, and point to the file and line where the answer is.

Inputs and outputs:
Input: a "Code:" section with up to a few functions from the library, each under a
header line "### <file>, <function>, lines <start> to <end>" and with every line
numbered, followed by a "Question:" line. Output: one JSON object with your answer and
the file and line number in that code that support it.

Rules:
- Answer only from the code shown. Do not use what you know about requests from
  anywhere else, and do not guess.
- If the code shown does not answer the question, reply with the answer
  "not found in the code shown" and null for both file and line.
- file is the file name exactly as written in the header, for example "sessions.py".
- line is one line number taken from the numbered code that best supports the answer.
- Keep the answer to one or two sentences and name the function it comes from.

Example:
Question: Does requests keep the Authorization header when a redirect goes from http to
https on the same host?
Reply: {"answer": "Yes. SessionRedirectMixin.should_strip_auth returns False for an http to https redirect on the same host with standard ports, so the header is kept.", "file": "sessions.py", "line": 137}

Reply format:
Reply with exactly one JSON object and nothing before or after it: no explanation and
no Markdown. It has exactly three keys: "answer" (a string), "file" (a string, or null)
and "line" (an integer, or null). file and line are both null or both set.
"""


def build_prompt_five_part(question: str, chunks: list[Chunk]) -> Prompt:
    """Build the prompt your pipeline sends to the AI.

    Requirements. The tests check each one.

    1. prompt.system holds the five parts from slide 6. Each part starts on its own
       line with its label, in this order:
           Goal:
           Inputs and outputs:
           Rules:
           Example:
           Reply format:
    2. Rules tell the model to answer only from the code shown, and, when that code
       does not answer the question, to reply with the answer
       "not found in the code shown" and null for both file and line.
    3. Example holds one sample question and its correct reply written as a JSON
       object with the keys "answer", "file" and "line". Do not use one of your own
       ten questions.
    4. Reply format asks for exactly one JSON object with the keys "answer" (a string),
       "file" (a string or null) and "line" (an integer or null), with nothing before
       or after it.
    5. prompt.system is the same text for every question and every set of chunks.
       It is the stable part of the prompt, so it goes first (slide 26).
    6. prompt.user is a line "Code:", then every chunk shown with format_chunk(chunk)
       in the order given, separated by blank lines, then a line "Question:", then
       the question. The question comes last. If chunks is empty, put NO_CODE under
       "Code:" instead.
    """
    code = "\n\n".join(format_chunk(c) for c in chunks) or NO_CODE
    user = f"Code:\n{code}\n\nQuestion:\n{question}"
    return Prompt(system=SYSTEM, user=user)
