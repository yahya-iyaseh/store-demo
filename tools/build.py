#!/usr/bin/env python3
"""Repack src/store.html into index.html.

index.html is a self-contained bundle: images, fonts, React and the page
runtime are stored (base64) inside it, and the page markup + logic live in
the <script type="__bundler/template"> block. This script swaps that block
for the current contents of src/store.html and leaves every asset untouched.

    python3 tools/build.py
"""
import json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
index = root / "index.html"
src = root / "src" / "store.html"

lines = index.read_bytes().decode("utf-8").split("\r\n")
try:
    i = lines.index('  <script type="__bundler/template">')
except ValueError:
    sys.exit("template block not found in index.html")

tpl = src.read_text(encoding="utf-8")
lines[i + 1] = json.dumps(tpl, ensure_ascii=False).replace("</", "<\\u002F")
index.write_bytes("\r\n".join(lines).encode("utf-8"))
print(f"index.html rebuilt from {src.relative_to(root)} ({len(tpl):,} chars)")
