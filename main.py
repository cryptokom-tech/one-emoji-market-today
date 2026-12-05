import os

# Exactly one emoji, nothing else: a melting face for a market down ~15% today.
ENTRY = "\U0001FAE0"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
