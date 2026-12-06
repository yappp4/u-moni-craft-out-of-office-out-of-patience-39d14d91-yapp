#!/usr/bin/env python3
"""Out of Office, Out of Patience - make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``).

Deterministic, standard library only, no network calls. Every path
resolves from this file's own location, never from the working
directory: the grader runs with cwd ``/`` and the repository at
``/bot``.
"""

import os
from pathlib import Path

# The entry: one line, 131 characters, inside the gate's 1-160 window.
# Polite corporate opening sets the reader up, the snap breaks it, and
# the punchline lands on the last few words: the auto-reply has deleted
# the very message it is answering.
ENTRY = (
    "Thank you for your email. I am out of the office indefinitely. "
    "This is auto-reply 10,000, and your message has been deleted unread."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Where the entry goes: the harness's directory, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    main()
