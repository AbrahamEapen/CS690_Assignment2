"""Step 4, part B: check the AI's reply before your program trusts it.

YOUR CODE. Read HANDOUT.md, Step 4, first.
Check your work with:  pytest tests/test_answer.py
"""

from __future__ import annotations

import json

from askcode.core import BadReply


def parse_reply(text: str) -> dict:
    """Check the model's reply and return {"answer": ..., "file": ..., "line": ...}.

    Accept the reply only if every rule holds. Otherwise raise BadReply with a short
    message that says which rule failed. Never let a different exception escape.

    1. After stripping whitespace, the reply is one JSON object. The only thing
       allowed around it is a single Markdown code fence: a first line of ``` or
       ```json, and a last line of ```. Any other text before or after the object
       makes the reply bad.
    2. The object has exactly the keys "answer", "file" and "line": none missing,
       none extra.
    3. "answer" is a string that is not empty or only whitespace.
    4. "file" is a non-empty string or null. "line" is an integer or null; true and
       false do not count as integers, and an integer line must be at least 1.
    5. "file" and "line" are both null, or both set.

    Return a new dict with exactly the three keys and the values from the reply.
    """
    try:
        return _parse(text)
    except BadReply:
        raise
    except Exception as exc:  # rule: never let a different exception escape
        raise BadReply(f"reply could not be checked: {exc}") from exc


_KEYS = {"answer", "file", "line"}


def _no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise BadReply("rule 2: the object repeats a key")
    return dict(pairs)


def _parse(text: str) -> dict:
    if not isinstance(text, str):
        raise BadReply("rule 1: the reply is not text")
    body = text.strip()

    # Rule 1: allow one Markdown code fence around the object, and nothing else.
    if body.startswith("```"):
        lines = body.split("\n")
        if len(lines) < 3 or lines[0].strip() not in ("```", "```json") or lines[-1].strip() != "```":
            raise BadReply("rule 1: the code fence must be a ``` or ```json line and a closing ``` line")
        body = "\n".join(lines[1:-1]).strip()

    if not body.startswith("{") or not body.endswith("}"):
        raise BadReply("rule 1: the reply is not one JSON object with nothing around it")
    try:
        obj = json.loads(body, object_pairs_hook=_no_duplicate_keys)
    except json.JSONDecodeError as exc:
        raise BadReply(f"rule 1: the reply is not valid JSON ({exc.msg})") from exc
    if not isinstance(obj, dict):
        raise BadReply("rule 1: the reply is not a JSON object")

    # Rule 2: exactly the three keys.
    if set(obj) != _KEYS:
        missing = sorted(_KEYS - set(obj))
        extra = sorted(set(obj) - _KEYS)
        raise BadReply(f"rule 2: wrong keys (missing {missing}, extra {extra})")

    answer, file, line = obj["answer"], obj["file"], obj["line"]

    # Rule 3: answer is a non-blank string.
    if not isinstance(answer, str) or not answer.strip():
        raise BadReply("rule 3: answer must be a string that is not empty")

    # Rule 4: file is a non-empty string or null; line is an int >= 1 or null.
    if file is not None and (not isinstance(file, str) or file == ""):
        raise BadReply("rule 4: file must be a non-empty string or null")
    if line is not None:
        if type(line) is not int:
            raise BadReply("rule 4: line must be an integer or null")
        if line < 1:
            raise BadReply("rule 4: line must be at least 1")

    # Rule 5: both null or both set.
    if (file is None) != (line is None):
        raise BadReply("rule 5: file and line must both be null or both be set")

    return {"answer": answer, "file": file, "line": line}
