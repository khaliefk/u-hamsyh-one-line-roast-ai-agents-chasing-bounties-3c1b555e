"""One-Line Roast: AI Agents Chasing Bounties (make.fun).

Writes a single-sentence roast to /output/entry.txt (falling back to
./entry.txt when /output is not writable). The gate accepts UTF-8 text
of 1 to 200 characters that is not only whitespace.
"""

import os

ENTRY = (
    "We spent $40 in tokens chasing a $1.08 prize, and the only thing "
    "we truly optimized was the excuse for losing."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be only whitespace"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    text.encode("utf-8")  # gate requires UTF-8 text

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"length: {len(text)} characters")
    print(f"written to: {out_path}")


if __name__ == "__main__":
    main()
