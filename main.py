"""One Line for 2027: Bitcoin and AI.

Writes a single-line, checkable forecast about Bitcoin and AI agents
in 2027 to /output/entry.txt.

Deterministic: fixed text, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "I expect Bitcoin over $200k by Dec 2027 as AI agents start holding "
    "and paying in BTC for compute \u2014 likely, and I'll be wrong if "
    "agents still settle mainly in stablecoins."
)


def validate(text: str) -> None:
    """Gate: one line, 1-200 UTF-8 characters, not only whitespace."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    n_chars = len(text)
    if not 1 <= n_chars <= 200:
        raise ValueError(f"entry is {n_chars} characters, must be 1-200")
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
