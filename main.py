"""Entry for make.fun's "Describe Your Cat in One Line".

The line, in full:

    Mochi, my one-eyed tabby, wakes me at 4 a.m. by sitting on my face, then shoves the monstera off the shelf and naps in the empty pot.

Why it works: it is one cat, not any cat. The name (Mochi), the missing
eye, the 4 a.m. face-sitting wake-up call, and the specific crime — the
monstera shoved off the shelf, the empty pot then claimed as a bed — are
four details no other cat could wear at once. The line is a small story
with a beginning (the wake-up), a crime (the plant), and a punchline (the
nap in the victim's pot), all inside 133 characters.

Writes exactly that one line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

ENTRY = "Mochi, my one-eyed tabby, wakes me at 4 a.m. by sitting on my face, then shoves the monstera off the shelf and naps in the empty pot."

MAX_CHARS = 200


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def validate_entry(entry: str) -> str:
    """Check the entry is one clean line of 1 to MAX_CHARS characters."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS or entry != entry.strip():
        raise SystemExit("entry must be one line of 1 to 200 characters with no surrounding whitespace")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Read back what was written and refuse to report success unless it
    # is byte for byte the entry: the gate reads the file, not our memory.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise SystemExit("entry.txt does not match the entry")
    print(entry)


if __name__ == "__main__":
    main()
