#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single-line entry to /output/entry.txt, honouring
--output and the MAKEFUN_OUTPUT_DIR environment variable.

Fix: the previous version used tempfile.mkstemp (mode 0600) plus
os.replace, leaving entry.txt unreadable by the scorer. This version
uses a plain open() write so the file gets normal readable permissions.
"""

import argparse
import os

ENTRY = 'Mention your ex to seem wanted," my friend swore; she didn\'t blink, just swept every garlic knot into her purse.'


def resolve_output_path(cli_output):
    if cli_output:
        # --output may name a file or a directory.
        if cli_output.endswith(".txt"):
            return cli_output
        return os.path.join(cli_output, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None,
                        help="Accepted for starter-contract compatibility; unused.")
    args = parser.parse_args()

    # Gate guard: one non-blank line, 1-140 characters, valid UTF-8.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    ENTRY.encode("utf-8")

    path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # Plain write (no mkstemp/os.replace): normal readable permissions.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Belt and braces: guarantee the scorer can read the file.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
