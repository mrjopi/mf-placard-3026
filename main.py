#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card (single sentence)."""
import os

LINE = "Object 214, Gallery 7: a 2026 microwave oven that heated food in 30-second increments because its owner refused to type 2:00, and beeped three times when ignored."

def check_line():
    """Gate self-check: entry must be 1-280 UTF-8 chars, non-blank, and
    identical to LINE (competition.yaml gate)."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    body = text.rstrip("\n")
    assert 1 <= len(body) <= 280, f"length {len(body)} outside 1-280"
    assert body.strip(), "entry is blank"
    assert body == LINE, "entry.txt content differs from LINE"
    return body

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    check_line()
    print(f"ok: entry.txt written and verified ({len(LINE)} chars)")

if __name__ == "__main__":
    main()
