#!/usr/bin/env python3
"""Output the Sauvage-inspired DIY eau de toilette recipe to an entry file."""

import argparse
import os
import sys

ENTRY = "Sauvage-inspired Eau de Toilette（100 ml，约 12%）：8 ml 佛手柑精油、2 ml 四川花椒 CO2 萃取、3 ml 薰衣草精油、1 ml 八角精油、4 ml 龙涎香醚 10% 溶液、3 ml 香草酊 10% 溶液，余量补香水酒精至 100 ml。按前调→中调→基调顺序混合，静置 24 小时，避光熟化 4 周（每周摇匀），过滤后稀释至 12%，使用前做 24 小时皮肤贴试。酒精易燃：通风处调配、远离明火、阴凉避光储存。"

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
EXPECTED_BYTES = len(ENTRY.encode("utf-8"))


def write_entry(path):
    """Write ENTRY verbatim to path with world-readable permissions.

    Returns the number of bytes written. Raises OSError on failure and
    ValueError if the written content does not match ENTRY exactly.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    written = os.path.getsize(path)
    if written != EXPECTED_BYTES:
        raise ValueError(
            "output length mismatch: wrote %d bytes, expected %d"
            % (written, EXPECTED_BYTES)
        )
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise ValueError("output content does not match ENTRY")
    return written


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT_PATH,
        help="destination file (default: %(default)s)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        written = write_entry(args.output)
    except (OSError, ValueError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d bytes to %s" % (written, args.output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
