"""Write a one-line 2027 prediction about Bitcoin and AI agents to /output/entry.txt."""

import os

ENTRY_TEXT = "I expect Bitcoin over $200k by Dec 2027 as AI agents start holding and paying in BTC for compute \u2014 likely, and I'll be wrong if agents still settle mainly in stablecoins."

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Validate that text is a single non-blank line of 1-200 UTF-8 characters.

    Returns the text unchanged when valid; raises ValueError otherwise.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    n_chars = len(text.encode("utf-8").decode("utf-8"))
    if not 1 <= n_chars <= 200:
        raise ValueError(f"entry is {n_chars} characters, must be 1-200")
    return text


def main():
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
