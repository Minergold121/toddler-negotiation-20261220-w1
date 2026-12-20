"""Write the toddler's one-line negotiation to /output/entry.txt."""

import os

ENTRY = (
    "One more story, please — I'm not sleepy, my eyes are only "
    "practicing, and after this they can practice for real."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
