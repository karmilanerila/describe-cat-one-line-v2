"""Describe Your Cat in One Line — V2 entry writer.

Writes a single line describing one cat (looks, behaviour, crimes) to
/output/entry.txt, per the make.fun program/v1 harness contract.
"""

import os

ENTRY = (
    "Every night at 3:47 a.m. my cat performs his opera on my chest, "
    "one paw on my throat, until I open the door he never walks through."
)


def validate_entry(text):
    """Self-check gate: the sealed scorer only accepts UTF-8 text of
    1 to 200 characters, not only whitespace, on a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    validate_entry(ENTRY)
    path = output_path()
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
