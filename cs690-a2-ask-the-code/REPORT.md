# Assignment 2 Report: Ask the Code

Name: Abraham Eapen
Provider and model: OpenAI, gpt-5.6-luna (the default model; AI_MODEL left blank)
Prices used (per million tokens, input and output), and the page you found them on: $0.10 input and $0.50 output per million tokens, from https://openai.com/api/pricing/ on 2026-12-06

## Table 1. Finding the right function

| Run | Right function in top 3 |
| --- | --- |
| retrieval_words | 5 of 9 |
| retrieval_meaning | 9 of 9 |

## Table 2. Answers

| Run | Valid JSON | Right place | Correct (your marks) | Input tokens | Output tokens | Cost (USD) |
| --- | --- | --- | --- | --- | --- | --- |
| top3_words_five_part | 10 of 10 | 6 of 10 | 6 of 10 | 21,919 | 549 | 0.0025 |
| whole_five_part | 10 of 10 | 9 of 10 | 10 of 10 | 548,938 | 615 | 0.0552 |
| gold_five_part | 10 of 10 | 10 of 10 | 9 of 10 | 8,212 | 473 | 0.0011 |
| top3_words_minimal | 3 of 10 | 3 of 10 | 3 of 10 | 18,239 | 1,773 | 0.0027 |

## 1. Whose fault is it? (Step 5)

One row for every question marked `no` in top3_words_five_part. Take the first three
columns from Table 3 of `python -m askcode.summary`. Fault is retrieval, generation or
both, following the rule in Step 5. Evidence is one sentence about what you saw in the
reply or the retrieved functions.

| Question | Hit in top 3 | Correct with gold context | Fault | Evidence |
| --- | --- | --- | --- | --- |
| q02 | no | yes | retrieval | Word search returned Session.__init__, SessionRedirectMixin.resolve_redirects and Response.text (Response.raise_for_status ranked 10th, because "raised", "codes" and "exception" do not occur in it), so the reply correctly said "not found in the code shown". |
| q03 | no | yes | retrieval | Word search returned super_len, parse_list_header and api.request, none of which handle redirects, so the reply said "not found in the code shown", while with gold context it named TooManyRedirects. |
| q06 | no | yes | retrieval | Word search returned Response.json, Response.__init__ and HTTPAdapter.send instead of Response.text, so the reply wrongly said the shown code does not say how the charset is chosen; with gold context it named apparent_encoding. |
| q09 | no | yes | retrieval | Word search returned api.request, Session.request and HTTPAdapter.send, none of them digest-auth code, so the reply said "not found in the code shown"; with gold context it correctly said it retries once. |

## 2. Paste everything or search? (Step 5)

top3_words_five_part got 6 of 10 correct with 21,919 input tokens for $0.0025;
whole_five_part got 10 of 10 correct with 548,938 input tokens for $0.0552. Pasting the
whole codebase gave better answers, fixing all four retrieval failures, for about 25 times
the input tokens and 22 times the cost. At this model's price the difference was worth
it for ten questions ($0.05 more in total, about half a cent per question), but at
1,000 questions a day it would be about $5.52 against $0.25.

## 3. Minimal prompt against five-part prompt (Step 6)

The five-part prompt did better on both. Right place: five-part 6 of 10, minimal 3 of 10.
Correct: five-part 6 of 10, minimal 3 of 10. The minimal prompt also gave valid JSON for
only 3 of 10 replies, against 10 of 10.

The replies differed on q04 (CA bundle environment variables). The five-part reply was a
valid object naming REQUESTS_CA_BUNDLE then CURL_CA_BUNDLE with file "sessions.py" and
line 768. The minimal reply gave "answer" as a list ["REQUESTS_CA_BUNDLE",
"CURL_CA_BUNDLE"] and "line" as the string "766-770", so the check rejected it, even
though the content was right. Six of the seven rejected minimal replies wrote line as a
string or a range, which the five-part Reply format rules out. On q02, q03, q06 and q09,
where the right function was not retrieved, the minimal prompt also answered from memory
instead of saying "not found in the code shown", which its lack of rules allows.

## 4. Word search against meaning search (Step 7)

Meaning search ranked higher: q02 ("Which status codes make raise_for_status raise an
error...") was not in the top 3 with words and was rank 1 with meaning. Meaning search
won because the question says "raised", "codes" and "exception", which are not words in
Response.raise_for_status, but their meaning is close to the status-code checks and the
HTTPError raise in that function.

Word search ranked higher: q05 ("Where does requests look for saved login credentials...")
was rank 1 with words and rank 2 with meaning. Word search won because "login" appears in
only 1 of the 230 functions, so it weighs log(230 / 1) = 5.44, and get_netrc_auth also
shares "auth", "host" and "pass" with the question.

## 5. Your decision rule (Step 8)

For this codebase (18 files, about 549,000 input tokens across ten questions, or about
55,000 per question), paste everything while the whole codebase fits in the model's
context and the cost per question stays under about one cent; search when it does not,
or when the question volume makes the 22-times cost matter. Measured: pasting everything
(whole_five_part) got 10 of 10 correct for $0.0552, and word search
(top3_words_five_part) got 6 of 10 correct for $0.0025. All four search misses were
retrieval failures, and meaning search found the right function for 9 of 9 answerable
questions (Table 1), so when I must search I would use meaning search for the top 3,
though I did not measure its answer accuracy in this assignment.
