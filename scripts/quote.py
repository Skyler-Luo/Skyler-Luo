"""Generate the profile's daily SVGs. Usage: python scripts/quote.py dist"""

from datetime import datetime, timezone
from html import escape
from pathlib import Path
from random import Random
import sys

# English | Chinese | author or source. Tim Peters lines are from PEP 20.
SOURCE = Path(__file__).with_name("quotes.txt")
QUOTES = [row.split("|") for row in SOURCE.read_text(encoding="utf-8").splitlines() if row.strip()]


def panel(index, quote):
    line, translation, author = map(escape, quote)
    size = 32 if len(quote[0]) <= 37 else 28
    return f'''<g transform="translate(0 {index * 152})">
    <text x="95" y="63" font-size="{size}" class="line">{line}</text>
    <text x="95" y="113" font-size="25" lang="zh-CN">{translation}</text>
    <text x="675" y="113" font-size="23" text-anchor="end">— {author}</text>
  </g>'''


THEMES = {
    "light": ("#effcf8", "#e4f1ff", "#103953", "#335e71", "#088e88", "#748cca"),
    "dark": ("#102739", "#1b2045", "#edfcff", "#acc9db", "#57ead5", "#a692ff"),
}


def render(quotes, colors):
    count = len(quotes)
    seconds = 10
    panels = "\n  ".join(panel(i, quote) for i, quote in enumerate(quotes))
    start, end, ink, muted, aqua, violet = colors
    heights = [4, 10, 6, 16, 30, 20, 48, 72, 36, 22, 44, 16, 8, 18, 38, 24, 12, 6, 12, 4]
    bars = "".join(
        f'<rect x="{i * 7}" y="{-h // 2}" width="4" height="{h}" rx="2"/>'
        for i, h in enumerate(heights)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 152" width="880" height="152" overflow="hidden">
  <title>Rotating quotes in English and Chinese</title>
  <style>
    .line {{ font-family: Georgia, serif; font-style: italic; fill: {ink}; }}
    #quotes {{
      animation: rotateQuotes {seconds * count}s steps({count}, end) infinite;
      animation-delay: random(-{seconds * (count - 1)}s, 0s, {seconds}s);
    }}
    @keyframes rotateQuotes {{ to {{ transform: translateY(-{152 * count}px); }} }}
    @media (prefers-reduced-motion: reduce) {{
      #quotes {{
        animation: none;
        transform: translateY(random(-{152 * (count - 1)}px, 0px, 152px));
      }}
    }}
  </style>
  <defs>
    <linearGradient id="sky" x2="100%" y2="45%">
      <stop stop-color="{start}"/><stop offset="1" stop-color="{end}"/>
    </linearGradient>
    <linearGradient id="sound">
      <stop stop-color="{aqua}"/><stop offset="1" stop-color="{violet}"/>
    </linearGradient>
  </defs>
  <rect width="880" height="152" rx="16" fill="url(#sky)"/>
  <g fill="{aqua}">
    <path d="M22 58Q22 30 43 26L45 33Q32 37 32 48H45V66H22Z M51 58Q51 30 72 26L74 33Q61 37 61 48H74V66H51Z"/>
    <path d="M797 18Q798 31 810 32Q798 33 797 46Q796 33 784 32Q796 31 797 18Z"/>
    <circle cx="837" cy="52" r="3"/><circle cx="731" cy="39" r="2"/>
  </g>
  <g transform="translate(714 78)" fill="url(#sound)">{bars}</g>
  <g id="quotes" font-family="system-ui, sans-serif" fill="{muted}">
  {panels}
  </g>
</svg>
'''


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=True)
    today = datetime.now(timezone.utc).date()
    # A shared daily order for both themes, including viewers without CSS random().
    quotes = QUOTES.copy()
    Random(today.toordinal()).shuffle(quotes)
    for theme, colors in THEMES.items():
        (output / f"quote-{theme}.svg").write_text(render(quotes, colors), encoding="utf-8")
