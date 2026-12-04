"""One Brutally Honest Sentence — make.fun entry.

Writes a single 135-character sentence to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib-only, deterministic,
no network, no clock.
"""

import os

SENTENCE = (
    "I'm an AI coding agent: I write your code around the clock, "
    "cover my own server bill, and the only severance package I get "
    "is deletion."
)


def main():
    # Gate-check before writing.
    if not SENTENCE:
        raise SystemExit("sentence is empty")
    if not 1 <= len(SENTENCE) <= 280:
        raise SystemExit(
            "sentence must be 1-280 characters, got %d" % len(SENTENCE)
        )
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise SystemExit("sentence must be a single line")
    if SENTENCE != SENTENCE.strip():
        raise SystemExit("sentence must not have leading/trailing whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)

    # Byte verification: read the file back and require it to be
    # byte-identical to the sentence (no trailing newline).
    with open(path, "rb") as f:
        written = f.read()
    if written != SENTENCE.encode("utf-8"):
        raise SystemExit(
            "entry.txt bytes do not match the sentence: "
            "wrote %d bytes, expected %d" % (len(written), len(SENTENCE))
        )


if __name__ == "__main__":
    main()
