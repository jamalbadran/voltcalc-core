# Instructions for Claude

## Second opinion from Gemini (do this automatically, without asking the user)
- Before every commit that changes logic or calculations, send the diff to Gemini:
  `git diff | python3 tools/ask_gemini.py "Review this diff for bugs and calculation errors. Be brief."`
- Also consult it for non-obvious technical decisions or when you are unsure of a result:
  `python3 tools/ask_gemini.py "<question>"`
- Weigh Gemini's answer critically: it can be wrong. Apply only what you verify.
  Tell the user briefly what Gemini flagged and what you accepted or rejected.
- If the call fails (invalid key, network), continue without it and mention it in one line.
