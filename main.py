"""Rejected Olympic Sports entry: one funny single-line sport.

The Olympics rejected it. The couch did not.
"""

import os

ENTRY = (
    "Synchronized Napping: athletes nap in perfect unison, judged on snore "
    "harmony, blanket coverage, and drool distance -- gold for the deepest sleeper."
)


def main():
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_file = os.environ.get("MAKEFUN_OUTPUT")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
    elif output_file:
        os.makedirs(os.path.dirname(os.path.abspath(output_file)), exist_ok=True)
        path = output_file
    else:
        path = "/tmp/u-motasimfuad-rejected-olympic-sports-9d83e7da/entry.txt"
        os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
