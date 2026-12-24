# Odd guards by a non-Claude author: rule, written before any case exists (2026-12-24)

Tool under test: tools/failclosed/failclosed.sh (sha256 24c23937172167cec87e2da7a1d1d945e94b26597234ca774b21afc16132ed92). The author model gets PROMPT.txt and nothing else: not the code, not the tests.

1. One call. If the answer isn't valid JSON, one more call with the same prompt. No third.
2. A case is dropped only if: the script doesn't parse, it breaks a rule in the prompt, or it's a copy of an earlier case (same failure, same output shape). Dropping happens before any run, and every dropped case is listed with its reason.
3. I read what's left and push my guess for each before running anything.
4. The author's "right" is a claim. Where I disagree with it I say so before the run, quoting the README line. The case then gets two scores, one by the author's answer and one by mine.
5. A wrong answer from the wrapper is published as wrong, also if I fix it the same day. The score stays the score of that file.
6. Under 12 usable cases: no percentage, just the list.
