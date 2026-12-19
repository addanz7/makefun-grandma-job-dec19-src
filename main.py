"""Explain Your Job to Grandma in One Line — make.fun entry.

One sentence, at most 25 words, plain words: programming explained as
writing instructions for a very literal robot that obeys every typo.
"""

import os

ENTRY = (
    "I write instructions for a very fast, very literal robot "
    "that proudly follows every typo exactly as written."
)


def check(entry):
    words = entry.split()
    assert len(words) <= 25, f"over 25 words: {len(words)}"
    assert entry.count(".") == 1 and entry.endswith("."), "must be one sentence"
    assert "!" not in entry and "?" not in entry, "must be one sentence"
    assert "\n" not in entry, "must be a single line"
    for token in ("instructions", "robot", "typo"):
        assert token in entry, f"missing key token: {token}"
    assert entry[0].isupper(), "must start capitalized"
    assert len(words) >= 10, "too thin to explain the job"


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
