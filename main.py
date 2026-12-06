"""Your Job in 2027: The Sharpest Line -- v3 entry.

Writes a single one-line prediction about what AI does to a
radiologist's job by 2027 to /output/entry.txt.
"""

import os

LINE = (
    "By 2027 AI will flag every nodule the radiologist missed on her "
    "third espresso, and her dictation mic gathers dust in a drawer."
)


MAX_CHARS = 140


def write_entry(out_dir, line):
    """Write one line to entry.txt, enforcing the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, LINE)


if __name__ == "__main__":
    main()
