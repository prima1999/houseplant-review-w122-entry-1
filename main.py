"""One-line houseplant review, written by the plant about its human."""

import os

# The plant speaks for itself: one review, one line, no excuses.
LINE = "My human waters me like she texts back: in sudden floods after long silences. I have adapted. My roots have trust issues."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
        handle.write("\n")


if __name__ == "__main__":
    main()  # the plant files its review
