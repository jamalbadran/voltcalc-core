#!/usr/bin/env python3
"""Ask Gemini for a second opinion.

Usage:
    python3 tools/ask_gemini.py "question"
    cat file.py | python3 tools/ask_gemini.py "Review this code for bugs"

The API key is never stored here: in Claude Code cloud sessions the network
proxy injects it (saved as a network secret for generativelanguage.googleapis.com).
Locally, set GEMINI_API_KEY.
"""
import json
import os
import select
import sys
import urllib.error
import urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")


def ask(prompt: str) -> str:
    key = os.environ.get("GEMINI_API_KEY", "proxy-injected")
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(
        URL,
        data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini error {e.code}: {e.read().decode(errors='replace')[:500]}")
    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Hello"
    # Read piped input only if some is ready, so a bare call never hangs on stdin.
    ready = not sys.stdin.isatty() and select.select([sys.stdin], [], [], 1.0)[0]
    extra = sys.stdin.read() if ready else ""
    print(ask(f"{question}\n\n{extra}".strip()))
