#!/usr/bin/env python3
"""Save the Oversalted Soup entry for make.fun.

Writes one rescue plan to /output/entry.txt: five numbered steps with
real amounts and times, then one line on why the fix works. The plan
dilutes first, adds unsalted bulk second, and only reaches for acid
at the very end, so the soup stays recognisably itself instead of
turning into a thin, sour shadow of the original pot.
"""

import os
from pathlib import Path

ENTRY = """1. For every 4 cups of soup, stir in 1 cup hot water and 1 cup unsalted crushed tomatoes or milk. Simmer 3 minutes, then taste.
2. Still salty? Add 1 diced potato, simmer 8 minutes, and leave it in the soup.
3. Pot nearly full? Ladle 1 cup broth into a jar, replace it with 1 cup hot water, and simmer 2 minutes.
4. Tasting thin? Simmer uncovered 5 minutes to bring the flavour back.
5. Taste again before serving. Only if still harsh, add lemon juice or vinegar 1 teaspoon at a time.
Why it works: dilution lowers the salt, potato adds unsalted bulk, and the saved broth wastes nothing."""

MAX_CHARS = 780
MAX_WORDS = 120


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def validate_entry(text):
    """Check the plan against the gate and the brief before writing.

    The gate allows 1 to 780 characters of UTF-8 text, not only white
    space; the brief caps the plan at 120 words with numbered steps
    and one why line. Checking both here means a careless future edit
    fails loudly in this program instead of silently at the gate.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d limit" % (words, MAX_WORDS))
    lines = text.splitlines()
    for number in range(1, 6):
        if not lines[number - 1].startswith("%d. " % number):
            raise ValueError("step %d is missing or unnumbered" % number)
    if not lines[-1].startswith("Why it works:"):
        raise ValueError("final line must be the why line")
    return text


def write_entry(path):
    os.umask(0o022)
    text = validate_entry(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    path = write_entry(output_path())
    print("wrote %d chars, %d words to %s" % (len(ENTRY), len(ENTRY.split()), path))


if __name__ == "__main__":
    main()
