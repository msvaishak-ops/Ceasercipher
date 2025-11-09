#!/usr/bin/env python3
# caesar.py

import argparse
import sys
from typing import Optional

ALPHA = 26

def shift_char(ch: str, k: int) -> str:
    if 'a' <= ch <= 'z':
        base = ord('a')
        return chr((ord(ch) - base + k) % ALPHA + base)
    if 'A' <= ch <= 'Z':
        base = ord('A')
        return chr((ord(ch) - base + k) % ALPHA + base)
    return ch  # leave punctuation, spaces, digits as-is

def transform(text: str, k: int, mode: str) -> str:
    k = k % ALPHA
    if mode == "decrypt":
        k = (-k) % ALPHA
    return ''.join(shift_char(c, k) for c in text)

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Encrypt or decrypt text using the Caesar cipher."
    )
    p.add_argument("--mode", choices=["encrypt", "decrypt"],
                   help="Operation to perform.")
    p.add_argument("--shift", type=int,
                   help="Shift value (can be negative or >26).")
    p.add_argument("--message",
                   help="Message text. If omitted, uses --in or interactive prompt.")
    p.add_argument("--in", dest="infile",
                   help="Path to input file (optional).")
    p.add_argument("--out", dest="outfile",
                   help="Path to output file (optional).")
    return p.parse_args()

def read_input(message: Optional[str], infile: Optional[str]) -> str:
    if message is not None:
        return message
    if infile:
        with open(infile, "r", encoding="utf-8") as f:
            return f.read()
    # Interactive
    return input("Enter your message: ")

def main():
    args = parse_args()

    mode = args.mode or input("Choose mode (encrypt/decrypt): ").strip().lower()
    if mode not in ("encrypt", "decrypt"):
        print("Error: mode must be 'encrypt' or 'decrypt'.", file=sys.stderr)
        sys.exit(1)

    if args.shift is None:
        while True:
            raw = input("Enter shift (integer, e.g., 3 or -5): ").strip()
            try:
                shift = int(raw)
                break
            except ValueError:
                print("Please enter a valid integer.")
    else:
        shift = args.shift

    text = read_input(args.message, args.infile)
    result = transform(text, shift, mode)

    if args.outfile:
        with open(args.outfile, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Done. Wrote result to %s" % args.outfile)
    else:
        print("\nResult:")
        print(result)

if __name__ == "__main__":
    main()
