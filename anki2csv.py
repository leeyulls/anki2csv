#!/usr/bin/env python3
"""anki2csv: Zero-dependency CLI to convert plain 'Front | Back' study notes into Anki CSV."""
import argparse, csv, sys

def convert_lines(lines: list[str]) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for raw in lines:
        s = raw.strip()
        if not s or "|" not in s:
            continue
        f, b = s.split("|", 1)
        if f.strip() and b.strip():
            out.append((f.strip(), b.strip()))
    return out

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Convert 'Front | Back' notes to Anki CSV.")
    p.add_argument("file", nargs="?", help="Input text file (reads stdin if omitted)")
    args = p.parse_args(argv)
    lines = open(args.file, "r", encoding="utf-8", errors="replace").read().splitlines() if args.file else sys.stdin.read().splitlines()
    w = csv.writer(sys.stdout, lineterminator="\n")
    for row in convert_lines(lines):
        w.writerow(row)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
