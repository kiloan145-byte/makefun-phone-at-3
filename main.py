"""Write the one-line comedy entry for the make.fun 'Your Phone at 3%' bounty."""

import os

ENTRY = "Tell my charger it wasn't distance that killed us; it was the couch."


def validate_entry(text):
    """Enforce the bounty gate: 1-140 characters, not only whitespace."""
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
