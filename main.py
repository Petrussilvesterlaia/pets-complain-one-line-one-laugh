"""Pets Complain: One Line, One Laugh — entry program.

Writes the single-line pet complaint to /output/entry.txt and
validates it against the bounty gate: UTF-8 text, 1-140 characters,
not only whitespace, one line.
"""

import os
import sys

ENTRY = "She stares at a glowing rectangle for six hours, then calls ME antisocial for sitting in the other room."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check one entry line against the gate rules.

    Returns True when the text is 1-140 characters, not only
    whitespace, and contains no line break; otherwise False.
    """
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 140):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def verify_output():
    """Read /output/entry.txt back and re-validate it byte-identical.

    Returns True only when the file exists, decodes as UTF-8, equals
    ENTRY exactly, and passes validate_entry again.
    """
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
            written = f.read()
    except (OSError, UnicodeDecodeError):
        return False
    if written != ENTRY:
        return False
    return validate_entry(written)


def main():
    if not validate_entry(ENTRY):
        print("error: entry failed validation", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    if not verify_output():
        print("error: output verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
