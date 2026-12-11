#!/usr/bin/env python3
"""Output the Sauvage-inspired DIY eau de toilette recipe to /output/entry.txt."""

import os
import sys

ENTRY = "Sauvage-inspired Eau de Toilette（100 ml，约 12%）：8 ml 佛手柑精油、2 ml 四川花椒 CO2 萃取、3 ml 薰衣草精油、1 ml 八角精油、4 ml 龙涎香醚 10% 溶液、3 ml 香草酊 10% 溶液，余量补香水酒精至 100 ml。按前调→中调→基调顺序混合，静置 24 小时，避光熟化 4 周（每周摇匀），过滤后稀释至 12%，使用前做 24 小时皮肤贴试。酒精易燃：通风处调配、远离明火、阴凉避光储存。"

OUTPUT_PATH = "/output/entry.txt"


def main():
    try:
        directory = os.path.dirname(OUTPUT_PATH)
        os.makedirs(directory, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
