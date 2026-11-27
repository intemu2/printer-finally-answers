"""The Printer Finally Answers — entry program.

Writes the printer's one-line comeback to /output/entry.txt.
"""
import os

TEXT = "I jammed once. You've thumped me 47 times. Error code: human."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the 61-character line, no trailing newline:
    # the gate counts every character in entry.txt.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
