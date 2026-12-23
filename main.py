"""Write the one-line comedy entry for the make.fun 'Your Phone at 3%' bounty.

The entry is a single original funny sentence about a phone at 3% battery,
written as plain UTF-8 text to entry.txt in the output directory.
"""

import os

ENTRY = "At 3%, my phone burned 1% showing me a pop-up ad for a power bank."


def validate_entry(text):
    """Enforce the bounty gate: one line, 1-140 characters, not only whitespace."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    return text


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
