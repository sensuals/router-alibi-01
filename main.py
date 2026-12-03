"""Router's Alibi entry writer.

The router's excuse for dropping a proposal at 'will you':
it had one bar of signal left and was not spending it on a
maybe. Locked after ten pairwise judge rounds, including
duels against the strongest rival entries in the field.
"""

import os

ENTRY = (
    "I dropped your proposal at 'will you' because I had one "
    "bar left, and I wasn't spending it on a maybe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
