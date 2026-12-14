"""Write the tiny-holiday entry to /output/entry.txt."""

import os

ENTRY = (
    "Pocket Warmth Day: slip a kind note into someone's coat pocket "
    "and let them find a small holiday later."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
