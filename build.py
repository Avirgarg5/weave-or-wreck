#!/usr/bin/env python3
"""Build the single shipped index.html from src/.

The portals and the Android WebView take one file, so the split tree is for working in and the
build glues it back together. Order matters: manifest.txt is the order, and the build refuses to
run if a listed part is missing. Nothing here transforms text - concatenation only - so a refactor
that only moves code between parts must produce byte-identical output. Compare against
baseline-2.1.27.html in the repo root: 1,562,503 bytes, md5 ac8efb95a33f914f7642f0e8bf3effaf.
"""
import hashlib, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "index.html")

def build():
    with open(os.path.join(ROOT, "manifest.txt"), encoding="utf-8") as f:
        # manifest lines carry a trailing "# src/<folder>/" note; keep only the filename
        parts = [l.split("#")[0].strip() for l in f]
        parts = [p for p in parts if p]
    chunks = []
    for p in parts:
        full = os.path.join(ROOT, p)
        if not os.path.exists(full):
            sys.exit("missing part: " + p)
        with open(full, encoding="utf-8") as fh:
            chunks.append(fh.read())
    data = "".join(chunks)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(data)
    raw = data.encode("utf-8")
    print("built", OUT)
    print("bytes", len(raw))
    print("md5  ", hashlib.md5(raw).hexdigest())
    return data

if __name__ == "__main__":
    build()
