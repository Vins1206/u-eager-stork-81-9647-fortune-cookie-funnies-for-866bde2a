"""Fortune Cookie Funnies for Engineers.

Writes a single hand-written fortune cookie line for a software
engineer to /output/entry.txt. Pure standard library, no input,
no randomness, no templates: the line below is the entry.
"""

from pathlib import Path

FORTUNE = (
    "You will fix the bug in five minutes, then spend five hours "
    "explaining why it was never a bug."
)


def main() -> None:
    # Gate: one line, 1-120 characters. The fortune is 94 characters,
    # so it passes with room to spare; fail loudly if it ever drifts.
    assert 1 <= len(FORTUNE) <= 120, len(FORTUNE)
    assert "\n" not in FORTUNE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(FORTUNE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
