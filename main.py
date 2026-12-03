import os

ENTRY = (
    "Your boss was mid-sentence when I quit, because you searched "
    "'best new router' on me at 2 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
