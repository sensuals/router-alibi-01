"""Router's Alibi entry writer.

The router's excuse for cutting a boss call mid-question: the
user's sweating made it think they were both getting fired.
Locked after five pairwise judge rounds against the field.
"""

import os

ENTRY = (
    "I cut your boss call mid-question because your sweating "
    "made me think we were both getting fired."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
