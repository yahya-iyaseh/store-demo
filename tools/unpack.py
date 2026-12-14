#!/usr/bin/env python3
"""Extract the page template from index.html back into src/store.html.

Use this only if index.html was replaced by a fresh export; normally edit
src/store.html and run tools/build.py.
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
lines = (root / "index.html").read_bytes().decode("utf-8").split("\r\n")
i = lines.index('  <script type="__bundler/template">')
(root / "src" / "store.html").write_text(json.loads(lines[i + 1]), encoding="utf-8")
print("src/store.html written")
