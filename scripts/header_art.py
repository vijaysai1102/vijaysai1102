"""The README header: the portfolio's headline beside its whoami console."""

from svg_kit import Lettering, Theme, svg_document

LABEL = (
    "Vijay Sai builds AI products end to end. I care about the part after the demo: does it still work when something "
    "fails, and can I prove it's good? Vijay Sai Chigullapally, said chih-GUL-uh-puh-lee. AI Full Stack Engineer in "
    "Dallas, TX, with an M.S. in Computer Science and a 4.0 GPA. Open to ML, AI and full-stack roles."
)
AVAILABILITY = "Open to ML, AI and full-stack roles"
STATEMENT = ("I care about the part after the demo:", "does it still work when something fails,", "and can I prove it’s good?")
CONSOLE_ROWS = (
    ("name", "Vijay Sai Chigullapally", False),
    ("say it", "chih-GUL-uh-puh-lee", True),
    ("role", "AI Full Stack Engineer", False),
    ("degree", "M.S. Computer Science, 4.0 GPA", False),
    ("based", "Dallas, TX", False),
    ("first code", "a small C program, at 12", False),
)
CONSOLE_HEIGHT = 270
STYLE = """
.pulse { animation: pulse 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes pulse { from { opacity: .6; transform: scale(1); } 70%, to { opacity: 0; transform: scale(3); } }
.caret { animation: caret 1.1s steps(1) infinite; }
@keyframes caret { 50% { opacity: 0; } }"""


def backdrop(theme: Theme, width: int, height: int) -> str:
    return f"""<defs>
<radialGradient id="glow"><stop stop-color="{theme.lime}" stop-opacity="{theme.glow}"/><stop offset="1" stop-color="{theme.lime}" stop-opacity="0"/></radialGradient>
<radialGradient id="fade"><stop stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1.1" fill="{theme.dot}"/></pattern>
<mask id="reveal"><ellipse cx="{width * 0.5}" cy="{height * 0.35}" rx="{width * 0.6}" ry="{height * 0.75}" fill="url(#fade)"/></mask>
<clipPath id="card"><rect width="{width}" height="{height}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{width}" height="{height}" fill="{theme.canvas}"/>
<ellipse cx="{width * 0.3}" cy="0" rx="{width * 0.42}" ry="{height * 0.62}" fill="url(#glow)"/>
<rect width="{width}" height="{height}" fill="url(#dots)" mask="url(#reveal)"/>
</g>
<rect x=".75" y=".75" width="{width - 1.5}" height="{height - 1.5}" rx="19.5" fill="none" stroke="{theme.border}" stroke-width="1.5"/>"""


def availability(letters: Lettering, theme: Theme, x: float, y: float) -> str:
    width = letters.width("medium", AVAILABILITY, 15) + 46
    return f"""<rect x="{x}" y="{y}" width="{width:.1f}" height="32" rx="16" fill="{theme.surface}" stroke="{theme.border}"/>
<circle class="pulse" cx="{x + 18}" cy="{y + 16}" r="4.5" fill="#22C55E"/><circle cx="{x + 18}" cy="{y + 16}" r="4.5" fill="#22C55E"/>
{letters.draw("medium", AVAILABILITY, x + 32, y + 21.3, 15, theme.muted)}"""


def headline(letters: Lettering, theme: Theme, x: float, y: float, size: float) -> str:
    leading = size * 0.98
    return "\n".join((
        letters.draw("bold", "Vijay Sai builds", x, y, size, theme.ink, tracking=-0.045),
        letters.draw("serif", "AI products", x, y + leading, size * 1.04, theme.accent, tracking=-0.03),
        letters.draw("bold", "end to end.", x, y + 2 * leading, size, theme.ink, tracking=-0.045),
    ))


def statement(letters: Lettering, theme: Theme, x: float, y: float, size: float) -> str:
    return "\n".join(
        letters.draw("regular", line, x, y + index * size * 1.45, size, theme.muted) for index, line in enumerate(STATEMENT)
    )


def console(letters: Lettering, theme: Theme, x: float, y: float, width: float) -> str:
    """Dark in both themes, as on the portfolio."""
    ink, faint, lime, rule = "#F2F4EC", "#8A8F82", "#C5F82A", "#33362F"
    rows = "\n".join(
        letters.draw("mono", name, x + 22, y + 104 + index * 25, 14, faint)
        + letters.draw("mono", value, x + 118, y + 104 + index * 25, 14, lime if highlighted else ink)
        for index, (name, value, highlighted) in enumerate(CONSOLE_ROWS)
    )
    prompt_y = y + CONSOLE_HEIGHT - 14
    lights = "".join(
        f'<circle cx="{x + 24 + index * 16}" cy="{y + 20}" r="4.5" fill="{color}"/>' for index, color in enumerate((lime, "#4A4D45", "#4A4D45"))
    )
    return f"""<rect x="{x}" y="{y}" width="{width}" height="{CONSOLE_HEIGHT}" rx="14" fill="#191C17" stroke="{rule}"/>
{lights}<path d="M{x} {y + 40}h{width}" stroke="{rule}"/>
{letters.draw("mono", "$", x + 22, y + 72, 14, lime)}{letters.draw("mono", "whoami", x + 40, y + 72, 14, ink)}
{rows}
{letters.draw("mono", "$", x + 22, prompt_y, 14, lime)}<rect class="caret" x="{x + 40}" y="{prompt_y - 12}" width="8" height="15" fill="{lime}"/>"""


def desktop(letters: Lettering, theme: Theme) -> str:
    body = "\n".join((
        backdrop(theme, 1000, 420), availability(letters, theme, 44, 40), headline(letters, theme, 42, 142, 67),
        statement(letters, theme, 44, 326, 18), console(letters, theme, 568, 75, 392),
    ))
    return svg_document(1000, 420, LABEL, STYLE, body)


def phone(letters: Lettering, theme: Theme) -> str:
    body = "\n".join((
        backdrop(theme, 460, 690), availability(letters, theme, 28, 30), headline(letters, theme, 27, 122, 55),
        statement(letters, theme, 28, 276, 19), console(letters, theme, 28, 372, 404),
    ))
    return svg_document(460, 690, LABEL, STYLE, body)
