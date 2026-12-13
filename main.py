import os

LINE = (
    "Thanks for the 6:04 p.m. Friday 'quick question' — it now has "
    "38 replies, two decks, and my entire weekend, so maybe stop "
    "giving emergencies a cute nickname."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
