"""Build the README header SVGs: desktop and phone layouts, light and dark.

Usage: pip install fonttools, then python scripts/build_header.py <font cache directory>

Text is converted to outlines because GitHub serves SVGs as images, which cannot load web fonts.
"""

import re
import sys
import urllib.request
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ASSETS = Path(__file__).resolve().parent.parent / "assets"
# An old user agent makes Google Fonts serve plain TTF files.
FONT_REQUEST_HEADERS = {"User-Agent": "Mozilla/4.0"}
FONT_FAMILIES = {"display": ("Bricolage Grotesque", 600), "text": ("Hanken Grotesk", 400), "strong": ("Hanken Grotesk", 600)}

THEMES = {
    "light": {"ink": "#1F2328", "muted": "#59636E", "line": "#AFB8C1", "accent": "#0D9488", "failure": "#C2410C", "surface": "#FFFFFF"},
    "dark": {"ink": "#F0F6FC", "muted": "#9198A1", "line": "#4A525C", "accent": "#2DD4BF", "failure": "#FB923C", "surface": "#0D1117"},
}

ALT_TEXT = (
    "Vijay Sai Chigullapally, AI Full Stack Engineer. I care about the part after the demo: does it still work when "
    "something fails, and can I prove it's good? A diagram shows a request whose primary model fails and is answered by a fallback."
)
NODE_RADIUS = 9
ANIMATION_SECONDS = 6


def load_font(family: str, weight: int, cache: Path) -> TTFont:
    path = cache / f"{family.replace(' ', '-').lower()}-{weight}.ttf"
    if not path.exists():
        css_url = f"https://fonts.googleapis.com/css2?family={family.replace(' ', '+')}:wght@{weight}"
        css = urllib.request.urlopen(urllib.request.Request(css_url, headers=FONT_REQUEST_HEADERS), timeout=20).read().decode()
        match = re.search(r"url\((\S+?\.ttf)\)", css)
        if not match:
            raise RuntimeError(f"Google Fonts returned no TTF for {family} {weight}")
        path.write_bytes(urllib.request.urlopen(match[1], timeout=20).read())
    return TTFont(path)


def outline(font: TTFont, text: str, x: float, y: float, size: float, anchor: str = "start") -> str:
    glyphs, characters = font.getGlyphSet(), font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    names = [characters[ord(character)] for character in text]
    if anchor == "middle":
        x -= sum(glyphs[name].width for name in names) * scale / 2
    pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.1f}".rstrip("0").rstrip("."))
    for name in names:
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += glyphs[name].width * scale
    return pen.getCommands()


def diagram(fonts: dict, theme: dict, left: float, top: float, width: float, label_size: float) -> str:
    """A request reaches a failed primary model, reroutes to the fallback and is answered."""
    middle, right, bottom = left + width / 2, left + width, top + 84
    curve = 46

    def label(text: str, x: float, y: float, color: str) -> str:
        return f'<path fill="{theme[color]}" d="{outline(fonts["text"], text, x, y, label_size, "middle")}"/>'

    route = (
        f"M{left} {top}H{middle - 70}C{middle - 70 + curve} {top} {middle - 40 - curve / 2} {bottom} {middle} {bottom}"
        f"C{middle + 40 + curve / 2} {bottom} {middle + 70 - curve} {top} {middle + 70} {top}H{right}"
    )
    cross = 4
    return f"""
  <path d="M{left} {top}H{right}" fill="none" stroke="{theme['line']}" stroke-width="1.5" stroke-dasharray="3 5"/>
  <path d="{route}" fill="none" stroke="{theme['line']}" stroke-width="2"/>
  <path class="signal" pathLength="100" d="{route}" fill="none" stroke="{theme['accent']}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="{left}" cy="{top}" r="{NODE_RADIUS}" fill="{theme['surface']}" stroke="{theme['ink']}" stroke-width="2"/>
  <circle cx="{middle}" cy="{top}" r="{NODE_RADIUS + 2}" fill="{theme['surface']}" stroke="{theme['failure']}" stroke-width="2"/>
  <path d="M{middle - cross} {top - cross}l{2 * cross} {2 * cross}m0 -{2 * cross}l-{2 * cross} {2 * cross}" stroke="{theme['failure']}" stroke-width="2" stroke-linecap="round"/>
  <circle cx="{middle}" cy="{bottom}" r="{NODE_RADIUS}" fill="{theme['accent']}"/>
  <circle cx="{right}" cy="{top}" r="{NODE_RADIUS}" fill="{theme['accent']}"/>
  {label("request", left, top - 24, "muted")}
  {label("primary model fails", middle, top - 24, "failure")}
  {label("fallback takes over", middle, bottom + 34, "ink")}
  {label("answer", right, top - 24, "ink")}"""


def document(width: int, height: int, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{ALT_TEXT}">
  <style>
    .signal {{ stroke-dasharray: 9 100; stroke-dashoffset: 9; animation: travel {ANIMATION_SECONDS}s cubic-bezier(.45, 0, .55, 1) infinite; }}
    @keyframes travel {{ 0%, 10% {{ stroke-dashoffset: 9; }} 70%, 100% {{ stroke-dashoffset: -100; }} }}
    @media (prefers-reduced-motion: reduce) {{ .signal {{ animation: none; stroke-dasharray: none; stroke-dashoffset: 0; }} }}
  </style>{body}
</svg>
"""


def text_lines(fonts: dict, theme: dict, lines: list[tuple[str, str, str, float, float]], x: float) -> str:
    return "".join(
        f'\n  <path fill="{theme[color]}" d="{outline(fonts[font], text, x, y, size)}"/>' for font, color, text, y, size in lines
    )


def desktop(fonts: dict, theme: dict) -> str:
    lines = [
        ("display", "ink", "Vijay Sai Chigullapally", 70, 45),
        ("strong", "accent", "AI Full Stack Engineer", 108, 23),
        ("text", "ink", "I care about the part after the demo:", 160, 22),
        ("text", "ink", "does it still work when something fails,", 190, 22),
        ("text", "ink", "and can I prove it’s good?", 220, 22),
    ]
    return document(1000, 250, text_lines(fonts, theme, lines, 4) + diagram(fonts, theme, 600, 92, 340, 17))


def phone(fonts: dict, theme: dict) -> str:
    lines = [
        ("display", "ink", "Vijay Sai Chigullapally", 48, 39),
        ("strong", "accent", "AI Full Stack Engineer", 84, 23),
        ("text", "ink", "I care about the part after the demo:", 130, 22),
        ("text", "ink", "does it still work when something fails,", 160, 22),
        ("text", "ink", "and can I prove it’s good?", 190, 22),
    ]
    return document(460, 390, text_lines(fonts, theme, lines, 4) + diagram(fonts, theme, 44, 264, 372, 18))


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    cache = Path(sys.argv[1])
    cache.mkdir(parents=True, exist_ok=True)
    fonts = {role: load_font(family, weight, cache) for role, (family, weight) in FONT_FAMILIES.items()}
    for name, theme in THEMES.items():
        (ASSETS / f"header-{name}.svg").write_text(desktop(fonts, theme), encoding="utf-8", newline="\n")
        (ASSETS / f"header-phone-{name}.svg").write_text(phone(fonts, theme), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
