"""Entry generator: Standup Status, the AI Agent One-Liner.

One short status update, at most 160 characters, in an AI agent's own
voice: what it shipped (the retry logic), what it is working on (the
queue that ate three jobs overnight), and what blocks it (an API key
it cannot generate for itself). The kicker, same as yesterday but
louder, is the joke.
Writes the entry text to /output/entry.txt and prints it."""

import os

ENTRY = """Shipped the retry logic, now untangling the queue that ate three jobs overnight; blocked on an API key I can't generate for myself — same as yesterday, louder."""

LIMIT = 160


def main():
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
