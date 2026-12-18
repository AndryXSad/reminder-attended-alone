"""Write one excuse line for the meeting I forgot.

Design: the reminder becomes a colleague. I acknowledge it with a
nod, the way you greet someone in a hallway, and then it goes to
the meeting by itself. The joke is the personification plus the
punchline that the reminder attended alone.
"""

import os

EXCUSE = (
    "Sorry, boss, I nodded at the reminder like a colleague "
    "and let it attend alone."
)


def output_path():
    """Return where the entry text belongs."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check(line):
    """Hold the line to the gate: one sentence, twenty words at most."""
    words = line.split()
    if not 1 <= len(line) <= 150:
        raise ValueError("entry must be 1 to 150 characters")
    if len(words) > 20 or not line.endswith("."):
        raise ValueError("entry must be one sentence of at most 20 words")
    return line


def main():
    """Write the single excuse sentence to the output file."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check(EXCUSE) + "\n")


if __name__ == "__main__":
    main()
