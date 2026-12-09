"""Your Cat's One-Line Review of Your Life Choices.

Writes the one-line cat review to the grader output folder.
"""

import os

LINE = "He traded 9-to-6 for a corner office, then bought a $400 chair to sit in it alone. I sleep on the warm laptop. We both chose poorly. I chose better."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-character line to {out_path}")


if __name__ == "__main__":
    main()
