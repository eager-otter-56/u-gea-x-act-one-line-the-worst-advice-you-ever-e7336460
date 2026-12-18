#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single-line entry to /output/entry.txt, honouring
--output and the MAKEFUN_OUTPUT_DIR environment variable.
"""

import argparse
import os
import tempfile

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
    # Atomic write: temp file in the same directory, then rename.
    fd, tmp_path = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
