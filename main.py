#!/usr/bin/env python3
"""Delete Prod, Say Please — a program that writes one very polite,
very funny one-line apology after deleting the production database.

Stdlib only, deterministic: the same line every run.
"""
import os

LINE = (
    "Do please forgive me \u2014 I accidentally deleted the entire "
    "production database, and I am terribly sorry. I have put the kettle "
    "on and am rebuilding it from the backups, one keystroke at a time."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
