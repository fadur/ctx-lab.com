#!/usr/bin/env python3
"""Rebuild the site's Newsreader font files.

Needs: pip install fonttools brotli
Run from the repo root: python3 tools/build-fonts.py

Outputs
  static/fonts/newsreader-var-latin.woff2         roman, wght 400-500, opsz 6-72
  static/fonts/newsreader-italic-var-latin.woff2  italic, wght 400-500, opsz 6-72
  assets/og/newsreader-display-500.ttf            static cut used to draw share images

The web fonts are Google Fonts' Latin subset with the weight axis trimmed to what the
site uses. The optical-size axis is kept so large type gets the display cut.
"""
import re
import urllib.request

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
CSS = "https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800&display=swap"
TTF = "https://github.com/google/fonts/raw/main/ofl/newsreader/Newsreader%5Bopsz%2Cwght%5D.ttf"


def fetch(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req) as r, open(path, "wb") as f:
        f.write(r.read())


def main():
    fetch(CSS, "/tmp/newsreader.css")
    css = open("/tmp/newsreader.css").read()
    for subset, block in re.findall(r"/\* (\S+) \*/\s*@font-face \{(.*?)\}", css, flags=re.S):
        if subset != "latin":
            continue
        italic = "font-style: italic" in block
        url = re.search(r"url\((https://[^)]+)\)", block).group(1)
        src = "/tmp/newsreader-%s.woff2" % ("italic" if italic else "roman")
        fetch(url, src)
        font = instantiateVariableFont(TTFont(src), {"wght": (400, 500)})
        font.flavor = "woff2"
        font.save("static/fonts/newsreader-%svar-latin.woff2" % ("italic-" if italic else ""))

    fetch(TTF, "/tmp/newsreader-var.ttf")
    display = instantiateVariableFont(TTFont("/tmp/newsreader-var.ttf"), {"wght": 500, "opsz": 72})
    display.save("assets/og/newsreader-display-500.ttf")


if __name__ == "__main__":
    main()
