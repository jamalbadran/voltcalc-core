# Instructions for Claude

## Second opinion before commits (do this automatically, without asking the user)
- Before every commit that changes logic or calculations, start a separate Claude
  subagent (Agent tool) to review the diff independently. Give it the full diff
  (`git diff --staged` or `git diff`) and ask it to check for bugs, wrong formulas,
  unit mistakes and edge cases, and to reply briefly with concrete findings only.
- Also consult a subagent for non-obvious technical decisions or when you are
  unsure of a result.
- Weigh the reviewer's answer critically: it can be wrong. Apply only what you verify.
  Tell the user briefly what the review flagged and what you accepted or rejected.

## Optional: Gemini (only if it works)
- `tools/ask_gemini.py` can ask Gemini for an extra opinion, e.g.
  `git diff | python3 tools/ask_gemini.py "Review this diff for bugs. Be brief."`
- It needs a valid Gemini API key saved as a network secret for
  generativelanguage.googleapis.com. If the call fails, skip it silently
  (mention it in one line at most) and rely on the Claude review above.
