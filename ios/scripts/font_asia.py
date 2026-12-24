#!/usr/bin/env python3
"""Regenerates the title fonts for Japanese, Korean and Chinese, subset to the characters the app shows.

Anton (titles, `Shared/ComicPen.swift`) only has the Latin alphabet: in JA/KO/ZH the ideograms are drawn by a heavy OFL
font, subset to those of the texts in the catalogs. A character that comes from elsewhere (a name) is the system's.

The full fonts are downloaded from github.com/google/fonts at a fixed commit and checked with SHA-256 (cache in
build/font_asia/). Output in App/Fonts/: one .ttf per language with the OFL license next to it. It stops if the full
font lacks a character; `FontTests` checks the saved files at every `swift test`.

Run again whenever the texts change, after scripts/cataloghi.py:
  python3 scripts/font_asia.py        (needs: pip install fonttools)
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "App" / "Fonts"
CACHE = ROOT / "build" / "font_asia"
CATALOGS = ["App/Localizable.xcstrings", "Shared/Widget.xcstrings"]
GOOGLE_FONTS = "https://raw.githubusercontent.com/google/fonts/47d54ca1ebb14fd864695f1d39dc734f39017c33/ofl/"

# language → font. `file`: name in App/Fonts; `wght`: instance of the variable font (900 = Black).
TARGETS = {
    "ja": dict(file="DelaGothicOne-NEAT.ttf", src="delagothicone/DelaGothicOne-Regular.ttf", wght=None,
               sha="4ff87a0965f1b0505e5a2c58424bc6ad3cff27e56a82f21c2fc9d6b0e3857ee2", license="DelaGothicOne-OFL.txt"),
    "ko": dict(file="BlackHanSans-NEAT.ttf", src="blackhansans/BlackHanSans-Regular.ttf", wght=None,
               sha="31960809284026681774a8e52dc19ebcad26cf69b0ad9d560f288296fbb52739", license="BlackHanSans-OFL.txt"),
    "zh-Hans": dict(file="NotoSansSC-Black-NEAT.ttf", src="notosanssc/NotoSansSC%5Bwght%5D.ttf", wght=900,
                    sha="a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da", license="NotoSansSC-OFL.txt"),
    "zh-Hant": dict(file="NotoSansTC-Black-NEAT.ttf", src="notosanstc/NotoSansTC%5Bwght%5D.ttf", wght=900,
                    sha="864727d210d54f2537bbe23b3a839436c3992af72de9322af5270897246bd44f", license="NotoSansTC-OFL.txt"),
}


def fetch(rel, sha):
    """Downloads (once) a google/fonts file and checks its SHA-256."""
    dest = CACHE / rel.replace("%5B", "[").replace("%5D", "]")
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"scarico {rel}")
        with urllib.request.urlopen(GOOGLE_FONTS + rel) as r:
            dest.write_bytes(r.read())
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    if sha and digest != sha:
        sys.exit(f"{rel}: SHA-256 {digest}, atteso {sha}")
    return dest


def written(lang):
    """Every text of the language, with its plural forms."""
    def values(node):
        if isinstance(node, dict):
            for k, v in node.items():
                yield from [v] if k == "value" else values(v)
    for path in CATALOGS:
        for entry in json.loads((ROOT / path).read_text(encoding="utf-8"))["strings"].values():
            yield from values(entry["localizations"].get(lang, {}))


def main():
    for lang, t in TARGETS.items():
        # as `ComicType.font`: below, it is Anton's
        need = sorted({c for text in written(lang) for c in text if ord(c) > 0x2E7F})
        font = TTFont(fetch(t["src"], t["sha"]))
        if t["wght"]:
            font = instancer.instantiateVariableFont(font, {"wght": t["wght"]}, updateFontNames=True)
        missing = [c for c in need if ord(c) not in font.getBestCmap()]
        if missing:
            sys.exit(f"{lang}: il font {t['src']} non ha {''.join(missing)}")
        opts = subset.Options()
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        opts.name_languages = ["*"]
        opts.notdef_outline = True
        sub = subset.Subsetter(opts)
        sub.populate(text="".join(need))
        sub.subset(font)
        out = FONTS / t["file"]
        font.recalcTimestamp = False      # same date as the original font: identical file at every regeneration
        font.save(out)
        lic = fetch(t["src"].split("/")[0] + "/OFL.txt", "")
        (FONTS / t["license"]).write_bytes(lic.read_bytes())
        print(f"{lang}: {t['file']} ({TTFont(out)['name'].getDebugName(6)}) — {len(need)} caratteri, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
