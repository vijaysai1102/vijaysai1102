"""Shared pieces for the README graphics: the portfolio's palette, its fonts and outlined text.

Text is converted to outlines because GitHub serves SVGs as images, which cannot load web fonts.
"""

import html
import re
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_SPECS = {
    "regular": "Geist:wght@400",
    "medium": "Geist:wght@500",
    "bold": "Geist:wght@600",
    "mono": "Geist+Mono:wght@400",
    # Gelasio is the open font with Georgia's proportions; Georgia itself is what the portfolio uses.
    "serif": "Gelasio:ital,wght@1,400",
}
# An old user agent makes Google Fonts serve plain TTF files.
FONT_REQUEST_HEADERS = {"User-Agent": "Mozilla/4.0"}
REQUEST_TIMEOUT_SECONDS = 20


@dataclass(frozen=True)
class Theme:
    canvas: str
    panel: str
    surface: str
    ink: str
    muted: str
    faint: str
    border: str
    dot: str
    lime: str
    lime_ink: str
    accent: str
    soft: str
    warn: str
    glow: float


THEMES = {
    "light": Theme("#F5F3EE", "#EFECE4", "#FBFAF6", "#20221F", "#5C6057", "#6B6E64", "#D3D1C9", "#D6D4CC",
                   "#C5F82A", "#141A03", "#3F6212", "#DFEBC0", "#A3480F", 0.42),
    "dark": Theme("#0C0D0B", "#141612", "#1C1F1A", "#F2F4EC", "#A3A89B", "#8A8F82", "#33362F", "#262824",
                  "#C5F82A", "#0B0F02", "#C5F82A", "#2B3516", "#F0A065", 0.17),
}


def load_fonts(cache: Path) -> dict[str, TTFont]:
    cache.mkdir(parents=True, exist_ok=True)
    return {role: load_font(role, spec, cache) for role, spec in FONT_SPECS.items()}


def load_font(role: str, spec: str, cache: Path) -> TTFont:
    path = cache / f"{role}.ttf"
    if not path.exists():
        css = download(f"https://fonts.googleapis.com/css2?family={spec}").decode()
        match = re.search(r"url\((\S+?\.ttf)\)", css)
        if not match:
            raise RuntimeError(f"Google Fonts returned no TTF for {spec}")
        path.write_bytes(download(match[1]))
    return TTFont(path)


def download(url: str) -> bytes:
    request = urllib.request.Request(url, headers=FONT_REQUEST_HEADERS)
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        return response.read()


def format_number(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


class Lettering:
    """Draws text as paths in one of the loaded fonts."""

    def __init__(self, fonts: dict[str, TTFont]):
        self.fonts = fonts

    def width(self, font: str, text: str, size: float, tracking: float = 0) -> float:
        face = self.fonts[font]
        glyphs, characters = face.getGlyphSet(), face.getBestCmap()
        scale = size / face["head"].unitsPerEm
        return sum(glyphs[characters[ord(letter)]].width * scale + tracking * size for letter in text) - tracking * size

    def draw(self, font: str, text: str, x: float, y: float, size: float, fill: str,
             anchor: str = "start", tracking: float = 0) -> str:
        face = self.fonts[font]
        glyphs, characters = face.getGlyphSet(), face.getBestCmap()
        scale = size / face["head"].unitsPerEm
        x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * self.width(font, text, size, tracking)
        pen = SVGPathPen(glyphs, ntos=format_number)
        for letter in text:
            glyph = glyphs[characters[ord(letter)]]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += glyph.width * scale + tracking * size
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def svg_document(width: int, height: int, label: str, style: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{html.escape(label)}">\n<style>{style}\n'
        "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }</style>\n"
        f"{body}\n</svg>\n"
    )
