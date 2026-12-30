"""One small picture per project, adapted from the drawings on the portfolio.

Pictures carry no measured results: those live in README.md, where the updater keeps them current.
"""

import math
from collections.abc import Callable

from svg_kit import Lettering, Theme, svg_document

WIDTH, HEIGHT = 440, 190
STYLE = """
.flow { stroke-dasharray: 5 9; stroke-linecap: round; animation: flow 1.4s linear infinite; }
@keyframes flow { to { stroke-dashoffset: -14; } }
.beat { animation: beat 3s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes beat { 50% { opacity: .6; transform: scale(.9); } }"""

STOCK_ROWS, STOCK_COLUMNS = 8, 24
STOCK_SHARE = 4
RIB_HEIGHTS = (38, 54, 70, 86)
SHAP_POINTS = 46
GOLDEN_ANGLE = 2.4


def box(theme: Theme, x: float, y: float, width: float, height: float, radius: float = 10) -> str:
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{theme.surface}" stroke="{theme.border}" stroke-width="1.5"/>'


def flow(theme: Theme, path: str) -> str:
    return f'<path class="flow" d="{path}" fill="none" stroke="{theme.accent}" stroke-width="2"/>'


def rule(theme: Theme, path: str) -> str:
    return f'<path d="{path}" fill="none" stroke="{theme.border}" stroke-width="3" stroke-linecap="round"/>'


def ledgerflow(letters: Lettering, theme: Theme) -> str:
    """One transfer, written as a matching debit and credit."""
    def entry(x: int, account: str, kind: str, amount: str, color: str) -> str:
        return (
            box(theme, x, 30, 138, 88) + letters.draw("medium", account, x + 16, 57, 15, theme.ink)
            + letters.draw("mono", kind, x + 16, 77, 12.5, theme.faint) + letters.draw("bold", amount, x + 16, 104, 20, color)
        )
    return (
        entry(30, "Alice", "debit", "−$40.00", theme.ink) + entry(272, "Bob", "credit", "+$40.00", theme.accent)
        + flow(theme, "M176 74H264")
        + f'<path d="M99 118V148H341V118" fill="none" stroke="{theme.border}" stroke-width="1.5"/>'
        + f'<rect x="156" y="134" width="128" height="28" rx="14" fill="{theme.lime}"/>'
        + letters.draw("medium", "always balances", 220, 152.6, 14, theme.lime_ink, "middle")
    )


def fulfillops(letters: Lettering, theme: Theme) -> str:
    """Many simultaneous orders; the stock covers one in four."""
    dots = []
    for order in range(STOCK_ROWS * STOCK_COLUMNS):
        row, column = divmod(order, STOCK_COLUMNS)
        x, y = 36 + column * 16, 28 + row * 14
        group, place = divmod(order, STOCK_SHARE)
        # Fixed steps spread the confirmed orders evenly, so chance clusters do not read as shapes.
        confirmed = place == (group * group * 3 + group * 5 + group // 7) % STOCK_SHARE
        paint = f'fill="{theme.lime}" stroke="{theme.accent}"' if confirmed else f'fill="none" stroke="{theme.border}" stroke-width="1.5"'
        dots.append(f'<circle cx="{x}" cy="{y}" r="4.6" {paint}/>')
    return (
        "".join(dots)
        + f'<circle cx="38" cy="160" r="4.6" fill="{theme.lime}" stroke="{theme.accent}"/>' + letters.draw("medium", "reserved", 51, 165, 14, theme.ink)
        + f'<circle cx="142" cy="160" r="4.6" fill="none" stroke="{theme.faint}" stroke-width="1.5"/>' + letters.draw("medium", "refused, out of stock", 155, 165, 14, theme.muted)
    )


def f1_regulations(letters: Lettering, theme: Theme) -> str:
    """The same article found in two rulebooks and cited in one answer."""
    def rulebook(x: int, season: str) -> str:
        return (
            box(theme, x, 30, 94, 130) + letters.draw("mono", season, x + 13, 53, 13, theme.faint)
            + rule(theme, f"M{x + 13} 68H{x + 78}M{x + 13} 81H{x + 68}M{x + 13} 142H{x + 62}")
            + f'<rect x="{x + 8}" y="98" width="78" height="26" rx="6" fill="{theme.lime}"/>' + letters.draw("mono", "C5.4.3", x + 47, 115.5, 14, theme.lime_ink, "middle")
        )
    def citation(x: int, season: str) -> str:
        return f'<rect x="{x}" y="118" width="62" height="25" rx="12.5" fill="{theme.soft}"/>' + letters.draw("mono", season, x + 31, 135, 13, theme.accent, "middle")
    return (
        rulebook(26, "2026") + rulebook(132, "2027") + flow(theme, "M234 111H262")
        + box(theme, 268, 38, 148, 118) + letters.draw("medium", "What changed?", 283, 65, 15, theme.ink)
        + rule(theme, "M283 82H398M283 96H374") + citation(280, "2026") + citation(347, "2027")
    )


def living_campus(letters: Lettering, theme: Theme) -> str:
    """A promise to one character reaches another through gossip."""
    def character(x: int, name: str, note: str, knows: bool) -> str:
        return (
            f'<circle cx="{x}" cy="104" r="24" fill="{theme.surface}" stroke="{theme.accent if knows else theme.border}" stroke-width="1.5"/>'
            f'<circle cx="{x}" cy="97" r="7" fill="{theme.muted}"/><path d="M{x - 13} 117a13 11 0 0 1 26 0" fill="{theme.muted}"/>'
            + letters.draw("medium", name, x, 149, 15, theme.ink, "middle") + letters.draw("mono", note, x, 168, 12.5, theme.accent if knows else theme.faint, "middle")
        )
    return (
        box(theme, 24, 18, 176, 36, 12) + letters.draw("medium", "“I’ll be there Friday.”", 38, 41, 15, theme.ink) + rule(theme, "M76 58V72")
        + flow(theme, "M108 98C160 62 280 62 332 98")
        + character(76, "Professor", "remembers", True) + character(220, "Assistant", "busy", False) + character(364, "Friend", "heard about it", True)
    )


def pneumonet(letters: Lettering, theme: Theme) -> str:
    """One illustrated X-ray, explained three ways."""
    ribs = "".join(f"M61 {y}C46 {y - 6} 32 {y} 22 {y + 10}M61 {y}C76 {y - 6} 90 {y} 100 {y + 10}" for y in RIB_HEIGHTS)
    def scan(x: int, name: str, overlay: str) -> str:
        return (
            f'<g transform="translate({x} 22)"><rect width="122" height="124" rx="10" fill="#20221F" stroke="{theme.border}"/>'
            '<g fill="#D9DCCF" opacity=".34"><path d="M55 24C34 30 18 58 21 98C22 109 36 109 55 101Z"/><path d="M67 24C88 30 104 58 101 98C100 109 86 109 67 101Z"/></g>'
            f'<path d="M61 12V114{ribs}" stroke="#D9DCCF" stroke-opacity=".26" stroke-width="2" fill="none"/>{overlay}</g>'
            + letters.draw("medium", name, x + 61, 168, 15, theme.ink, "middle")
        )
    points = "".join(
        f'<circle cx="{82 + math.cos(index * GOLDEN_ANGLE) * 3.6 * math.sqrt(index):.1f}" cy="{80 + math.sin(index * GOLDEN_ANGLE) * 3.6 * math.sqrt(index):.1f}" '
        f'r="1.8" fill="{"#60A5FA" if index % 5 == 3 else "#F87171"}"/>' for index in range(SHAP_POINTS)
    )
    gradient = (
        '<defs><radialGradient id="heat"><stop stop-color="#F97316" stop-opacity=".95"/><stop offset=".5" stop-color="#FACC15" stop-opacity=".6"/>'
        '<stop offset="1" stop-color="#FACC15" stop-opacity="0"/></radialGradient></defs>'
    )
    region = '<path d="M69 58L94 62L98 80L88 100L70 98L65 78Z" fill="#C5F82A" fill-opacity=".35" stroke="#C5F82A" stroke-width="2"/>'
    return (
        gradient + scan(24, "Grad-CAM", '<circle class="beat" cx="82" cy="80" r="25" fill="url(#heat)"/>')
        + scan(159, "SHAP", points) + scan(294, "LIME", region)
    )


def pingback(letters: Lettering, theme: Theme) -> str:
    """A waiting terminal raises a desktop notification."""
    return (
        '<rect x="24" y="24" width="250" height="142" rx="12" fill="#191C17" stroke="#33362F" stroke-width="1.5"/>'
        '<circle cx="42" cy="42" r="4" fill="#C5F82A"/><circle cx="56" cy="42" r="4" fill="#4A4D45"/><circle cx="70" cy="42" r="4" fill="#4A4D45"/>'
        + letters.draw("mono", "Edited 4 files", 42, 78, 13, "#8A8F82") + letters.draw("mono", "Run the tests?", 42, 102, 13, "#F2F4EC")
        + letters.draw("mono", "waiting for you", 42, 126, 13, "#F0A065")
        + box(theme, 196, 88, 220, 76, 14)
        + f'<circle class="beat" cx="226" cy="126" r="15" fill="{theme.lime}"/><path d="M226 118v9M226 132v.5" stroke="{theme.lime_ink}" stroke-width="2.6" stroke-linecap="round"/>'
        + letters.draw("bold", "Claude needs you", 252, 121, 15, theme.ink) + letters.draw("regular", "Permission to run a test", 252, 142, 13, theme.muted)
    )


PICTURES: dict[str, tuple[str, Callable[[Lettering, Theme], str]]] = {
    "ledgerflow": ("A transfer recorded as a 40 dollar debit for Alice and a matching credit for Bob.", ledgerflow),
    "fulfillops": ("A grid of simultaneous orders. One in four is reserved and the rest are refused because stock ran out.", fulfillops),
    "f1": ("The same article highlighted in the 2026 and 2027 rulebooks, and an answer that cites both.", f1_regulations),
    "living-campus": ("You promise the professor you will be there Friday. The professor remembers, and a friend hears about it.", living_campus),
    "pneumonet": ("An illustrated chest X-ray explained by a Grad-CAM heatmap, SHAP points and a LIME region.", pneumonet),
    "pingback": ("A terminal waiting for permission, and a desktop notification saying Claude needs you.", pingback),
}


def picture(name: str, letters: Lettering, theme: Theme) -> str:
    label, draw = PICTURES[name]
    panel = f'<rect x=".75" y=".75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="12" fill="{theme.panel}" stroke="{theme.border}" stroke-width="1.5"/>'
    return svg_document(WIDTH, HEIGHT, label, STYLE, panel + draw(letters, theme))
