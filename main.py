"""news-image-20261203 — Sum up 3 December 2026 world news in one image.

Deterministic, no network: copies the bundled entry.png to /output/entry.png.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    with open(OUT, "rb") as f:
        print("entry.png", os.path.getsize(OUT), "bytes",
              hashlib.sha256(f.read()).hexdigest())

if __name__ == "__main__":
    main()
