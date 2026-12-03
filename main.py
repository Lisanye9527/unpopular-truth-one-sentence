"""One Sentence, One Unpopular Truth.

Entry program for the make.fun contest
u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.

The program writes exactly one sentence to /output/entry.txt:
a brutally honest, slightly unpopular truth about work that
people quietly agree with the moment they read it.
"""

import os

TRUTH = (
    "At work, being reliable often earns you the work "
    "that unreliable people get excused from doing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the single truth to the output file."""
    text = TRUTH.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > 200:
        raise ValueError("entry text must be at most 200 characters")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written entry does not match the truth")
    if "\n" in written:
        raise ValueError("entry must be a single line")
    if written.count(".") != 1 or not written.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
