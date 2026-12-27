"""Estimate prompt token cost of files changed in a PR. Approx: ~4 chars/token.

Usage: token_cost.py file1 [file2...]  -> markdown table on stdout.
"""

import sys
from pathlib import Path


def estimate(text: str) -> int:
    return max(1, round(len(text) / 4)) if text else 0


def main(paths):
    rows, total = [], 0
    for p in paths:
        try:
            text = Path(p).read_text(errors="ignore")
        except OSError:
            continue
        t = estimate(text)
        total += t
        rows.append((p, len(text), t))
    print("| File | Chars | ~Tokens |")
    print("|---|---:|---:|")
    for p, c, t in sorted(rows, key=lambda r: -r[2]):
        print(f"| `{p}` | {c} | {t} |")
    print(f"| **Total** | | **~{total}** |")
    return total


if __name__ == "__main__":
    main(sys.argv[1:])
