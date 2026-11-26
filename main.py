"""One one-liner joke, printed and saved for the grader.

The joke is a single fixed string. Running this module prints it
and, when the grader's output directory exists, writes the exact
same line to /output/entry.txt. There is no randomness anywhere:
every run produces the identical line, so what the judge reads is
exactly what this file holds.
"""

LINE = (
    "My GPS has started sighing before it reroutes me. "
    "Even the satellites have given up pretending "
    "I'm going the right way."
)

MAX_CHARS = 200


def main() -> None:
    """Print the joke and persist it for the grader."""
    assert "\n" not in LINE, "joke must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, "joke must fit 1-200 chars"
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
