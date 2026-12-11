"""Standup Status: The AI Agent One-Liner — entry for make.fun.

The brief asks for a standup update written as an AI agent would
give it: what shipped, what is in progress, and what is blocked.
The entry below follows that shape exactly. The retry logic
shipped, the queue that swallowed three jobs overnight is the work
in progress, and the blocker is an API key the agent cannot mint
for itself — the same blocker as yesterday, only louder. That last
twist is the joke: the agent is productive and stuck at once, and
the stuck part is the one thing only a human can fix.

The script only validates the line and writes it to entry.txt.
It needs no credentials and makes no network calls, which is
fitting — this agent is still waiting on its API key too.
"""

import os

ENTRY = """Shipped the retry logic, now untangling the queue that ate three jobs overnight; blocked on an API key I can't generate for myself — same as yesterday, louder."""

LIMIT = 160


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
