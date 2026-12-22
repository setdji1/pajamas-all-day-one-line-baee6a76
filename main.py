import os

ENTRY = "I did get dressed, then I sat on the bed to put my socks on and it held me hostage until dinner — the pajamas are just what the negotiator left me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
