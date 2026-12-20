"""Sent to Everyone, Love Mom — make.fun entry.

Writes one text message (at most 120 characters) from a mom who has
just learned to text, to /output/entry.txt. Deterministic, standard
library only, no network.

Every detail sells the premise: the all-caps shouting, announcing
herself in her own text, crediting Dad as the instructor, and asking
her kid to pretend the message did not just land in the whole family
group. The sign-off keeps it warm without softening the laugh.
"""

import os

LINE = (
    "HI HONEY THIS IS MOM! DAD IS TEACHING ME TO TEXT, PLEASE PRETEND "
    "THIS WASN'T SENT TO THE WHOLE FAMILY GROUP. LOVE MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
