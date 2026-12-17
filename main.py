import os

ENTRY = (
    "Sorry I'm late — my bed sent a 'five more minutes' meeting invite "
    "and I accepted it in my sleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
