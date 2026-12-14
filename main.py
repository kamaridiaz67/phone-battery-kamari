#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You. Writes entry to /output/entry.txt."""
import os
LINE = 'Three percent left: you ignored every charger, filmed lunch, and now pray to me like I chose this.'
def main():
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE) <= 1000
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
