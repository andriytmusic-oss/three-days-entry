#!/usr/bin/env python3
"""Write the three-day work record exactly as issued.

The record text lives in record.txt beside this file. It is copied
word for word from the site's the_record field after the last day
done, stamps included, and is refreshed after each further day.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "record.txt"), encoding="utf-8") as fh:
        text = fh.read().strip()
    if not 1 <= len(text) <= 1000:
        print(f"record must be 1..1000 characters, got {len(text)}", file=sys.stderr)
        return 1
    if "PLACEHOLDER" in text or "http://" in text or "https://" in text:
        print("record still holds a placeholder or a link", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        print("record holds control characters", file=sys.stderr)
        return 1
    if "Day " not in text:
        print("record carries no day stamp", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
