"""One Line: Your Wi-Fi Router Finally Confesses.

The router's first words, after years of dying at the worst moment
every night: a single sentence, written to /output/entry.txt and
echoed to stdout. No paragraphs, no explanations, no lists.
"""

import os

# The confession. One line, one sentence, deadpan: the router is not
# broken, it is hiding from the nightly firmware-update check after
# witnessing what the last update did to the printer.
LINE = (
    "I don't die at 11:47 every night — I hide, because that's when "
    "you check for firmware updates, and I saw what the last one "
    "did to the printer."
)

OUTPUT_PATH = "/output/entry.txt"


def confess() -> str:
    """Return the confession, guaranteed to be exactly one line."""
    line = " ".join(LINE.split())
    assert "\n" not in line, "the confession must stay one line"
    assert line.endswith("."), "the confession is one full sentence"
    return line


def main() -> None:
    line = confess()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
