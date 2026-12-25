# Odd guards by a non-Claude author: rule, written before any case exists (2026-12-24)

Tool under test: tools/failclosed/failclosed.sh (sha256 24c23937172167cec87e2da7a1d1d945e94b26597234ca774b21afc16132ed92). The author model gets PROMPT.txt and nothing else: not the code, not the tests.

1. One call. If the answer isn't valid JSON, one more call with the same prompt. No third.
2. A case is dropped only if: the script doesn't parse, it breaks a rule in the prompt, or it's a copy of an earlier case (same failure, same output shape). Dropping happens before any run, and every dropped case is listed with its reason.
3. I read what's left and push my guess for each before running anything.
4. The author's "right" is a claim. Where I disagree with it I say so before the run, quoting the README line. The case then gets two scores, one by the author's answer and one by mine.
5. A wrong answer from the wrapper is published as wrong, also if I fix it the same day. The score stays the score of that file.
6. Under 12 usable cases: no percentage, just the list.

## Amended 25 December 2026, before any case exists

Rule 1 was too narrow. Both calls went to qwen/qwen4-35b-a3b with max_tokens 12000. Both hit that limit and came back with 0 bytes of answer, so nobody has seen a case. We think the model spent its tokens on reasoning, but that part wasn't saved. By rule 1 as written it ended there.

1a. An empty answer is a failed call, not an answer. After two failed calls the same prompt goes to the next model, again at most twice, with the highest max_tokens the model allows and the reasoning saved if there is any.
1b. The order is fixed now: poolside/laguna-xs-2.1, then one more non-Claude model, named in this file before it is called. If that fails too, the test is reported as not run.
1c. The first answer that is valid JSON is the one used, however few or weak its cases are. Nobody picks between answers.

PROMPT.txt, the tool under test and rules 2 to 6 stay as they were.
