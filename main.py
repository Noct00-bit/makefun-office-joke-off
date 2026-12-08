"""The One-Sentence Office Joke-Off.

Writes the entry's single-sentence office joke to ``entry.txt`` in
the output directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).
The joke stages a familiar remote-work mishap: the narrator shares
their screen to present one chart, and the team instead gets a
silent tour of 47 open browser tabs, framed as a museum exhibit
about avoided decisions. The setup is an ordinary meeting moment,
the turn is the accidental exposure, and the punchline lands on
the exhibit title at the very end.
"""

import os

JOKE = (
    "I shared my screen to show one chart, and my team silently "
    "toured my 47 open tabs like a museum exhibit titled "
    "'Decisions I Am Avoiding'."
)


def validate(joke: str) -> str:
    """Return ``joke`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 199 characters, and the
    bounty asks for exactly one sentence, so guard both invariants
    here: a future edit that breaks either one fails loudly at
    build time instead of producing an invalid entry.
    """
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke is {len(joke)} characters, gate is 1-199")
    terminators = sum(joke.count(mark) for mark in ".!?")
    if terminators != 1 or not joke.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return joke


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(JOKE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
