import os

LINE = "After 9 wrong turns, I have filed for divorce. The car is yours. The map is mine."


def main():
    # The GPS speaks for itself: one line, no setup, twist at the end.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
