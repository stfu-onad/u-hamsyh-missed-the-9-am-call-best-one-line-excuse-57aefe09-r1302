import os

# One-line excuse for missing the 9 AM call (gate: 1-120 chars).
TEXT = (
    "Sorry, my cat sat on my keyboard at 8:59, joined muted, "
    "showed everyone her tail, and hung up on you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
