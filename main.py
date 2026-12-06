# Entry for make.fun: One Line, 2027 — The Bold Bitcoin and AI Call (revision).
# Writes one line to the output entry file.
# The bold part is not the trade size; it is that nobody notices for a week.

import os

TEXT = "In 2027, an AI agent will execute the first billion-dollar Bitcoin trade with no human in the loop, and the market will not notice for a week."
LIMIT = 180


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text exceeds {LIMIT} characters"
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry())


if __name__ == "__main__":
    main()
