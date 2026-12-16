#!/usr/bin/env python3
"""Safe classroom helpers: Caesar CLI (--freq / --try), Vigenere, and XOR stream demo."""
import argparse
from collections import Counter
from pathlib import Path


def caesar(text: str, shift: int) -> str:
    out = []
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            out.append(chr(base + (ord(c) - base + shift) % 26))
        else:
            out.append(c)
    return "".join(out)


def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    key = "".join(c.upper() for c in key if c.isalpha())
    out, ki = [], 0
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            s = (ord(key[ki % len(key)]) - 65) * (-1 if decrypt else 1)
            out.append(chr(base + (ord(c) - base + s) % 26))
            ki += 1
        else:
            out.append(c)
    return "".join(out)


def frequencies(text: str) -> dict:
    letters = [c.upper() for c in text if c.isalpha()]
    return dict(Counter(letters).most_common())


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    ap = argparse.ArgumentParser(description="Classical cipher frequency & shift explorer")
    ap.add_argument("--file", help="Path to ciphertext text file")
    ap.add_argument("--freq", action="store_true", help="Print letter frequency histogram")
    ap.add_argument("--try", dest="try_shift", type=int, help="Decrypt Caesar text using backward shift k")
    ap.add_argument("--vigenere-key", help="Decrypt Vigenere text using repeating key")
    args = ap.parse_args()
    if not args.file:
        print("Import this module or pass --file samples/ciphertext.txt --freq --try 3")
        return
    txt = Path(args.file).read_text(encoding="utf-8").strip()
    if args.freq:
        freq = frequencies(txt)
        print("Top frequencies:", list(freq.items())[:8])
    if args.try_shift is not None:
        print(f"Shift -{args.try_shift}:", caesar(txt, -args.try_shift))
    if args.vigenere_key:
        print(f"Vigenere ({args.vigenere_key}):", vigenere(txt, args.vigenere_key, decrypt=True))


if __name__ == "__main__":
    main()
