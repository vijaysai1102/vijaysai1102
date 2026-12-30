"""Build every README graphic, light and dark.

Usage: pip install fonttools, then python scripts/build_graphics.py <font cache directory>
"""

import sys
from pathlib import Path

import header_art
import project_art
from svg_kit import THEMES, Lettering, load_fonts

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    letters = Lettering(load_fonts(Path(sys.argv[1])))
    for mode, theme in THEMES.items():
        graphics = {
            "header": header_art.desktop(letters, theme),
            "header-phone": header_art.phone(letters, theme),
            **{name: project_art.picture(name, letters, theme) for name in project_art.PICTURES},
        }
        for name, content in graphics.items():
            (ASSETS / f"{name}-{mode}.svg").write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
