#!/usr/bin/env python3
"""Copy only the public site files into dist/ (for Cloudflare Pages and other static hosts).

Run after tools/build.py:   python3 tools/build.py && python3 tools/package.py
Output folder: dist/
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'dist'
FILES = ['index.html', '404.html', 'robots.txt', 'sitemap.xml', '_headers']
DIRS = ['services', 'assets']

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for f in FILES:
    shutil.copy2(ROOT / f, OUT / f)
for d in DIRS:
    shutil.copytree(ROOT / d, OUT / d)
print('dist/ ready:', sum(1 for _ in OUT.rglob('*') if _.is_file()), 'files')
