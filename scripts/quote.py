"""Generate the profile's daily SVGs. Usage: python scripts/quote.py dist"""

from datetime import datetime, timezone
from html import escape
from pathlib import Path
import sys

# English lines by Tim Peters are from https://peps.python.org/pep-0020/.
# The classical Chinese lines are paired with short English translations.
QUOTES = [
    ("Readability counts.", "可读性很重要。", "Tim Peters"),
    ("Learn from the past to discover the new.", "温故而知新。", "《论语》"),
    ("Simple is better than complex.", "简单胜于复杂。", "Tim Peters"),
    ("A thousand miles begin with one step.", "千里之行，始于足下。", "《道德经》"),
    ("Explicit is better than implicit.", "清晰明示，胜过含蓄暗示。", "Tim Peters"),
    ("A stream grows into a sea, drop by drop.", "不积小流，无以成江海。", "《荀子》"),
    ("Now is better than never.", "现在动手，胜过永远不做。", "Tim Peters"),
    ("Climb higher to see farther.", "欲穷千里目，更上一层楼。", "王之涣"),
    ("Errors should never pass silently.", "别让错误悄无声息地溜走。", "Tim Peters"),
    ("To learn is to know what you lack.", "学然后知不足。", "《礼记》"),
]

THEMES = {
    "light": ("#effcf8", "#e4f1ff", "#103953", "#335e71", "#088e88", "#748cca"),
    "dark": ("#102739", "#1b2045", "#edfcff", "#acc9db", "#57ead5", "#a692ff"),
}


def render(quote, colors):
    line, translation, author = map(escape, quote)
    start, end, ink, muted, aqua, violet = colors
    heights = [4, 10, 6, 16, 30, 20, 48, 72, 36, 22, 44, 16, 8, 18, 38, 24, 12, 6, 12, 4]
    bars = "".join(
        f'<rect x="{i * 7}" y="{-h // 2}" width="4" height="{h}" rx="2"/>'
        for i, h in enumerate(heights)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 152" width="880" height="152">
  <title>{line} — {author}</title>
  <desc>{translation}</desc>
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
  <text x="95" y="63" fill="{ink}" font-family="Georgia, serif" font-size="32" font-style="italic">{line}</text>
  <g font-family="system-ui, sans-serif" fill="{muted}">
    <text x="95" y="113" font-size="25" lang="zh-CN">{translation}</text>
    <text x="675" y="113" font-size="23" text-anchor="end">— {author}</text>
  </g>
</svg>
'''


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=True)
    today = datetime.now(timezone.utc).date()
    quote = QUOTES[today.toordinal() % len(QUOTES)]
    for theme, colors in THEMES.items():
        (output / f"quote-{theme}.svg").write_text(render(quote, colors), encoding="utf-8")
