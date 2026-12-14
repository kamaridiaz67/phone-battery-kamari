#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You. Writes entry to /output/entry.txt."""
import os
LINE = 'Three percent left: you ignored every charger, filmed lunch, and now pray to me like I chose this.'
def validate(text):
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("entry must stay within 25 words")
    if text.strip() != text or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    return text
def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
