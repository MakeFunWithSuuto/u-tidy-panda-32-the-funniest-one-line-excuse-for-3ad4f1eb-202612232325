import sys

EXCUSE = (
    "Sorry, late for the 9:00. The cat won't get off my shoes, "
    "so I've offered tuna, salmon, and now your job. "
    "She's asking about dental."
)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)


if __name__ == "__main__":
    main()
