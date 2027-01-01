import os
import re
import sys
import urllib.request

STATS_URL = (
    "https://github-readme-stats-fast.vercel.app/api"
    "?username=soumik7484-art"
    "&show_icons=true"
    "&bg_color=0a0d14"
    "&title_color=ff2e3a"
    "&text_color=e6edf3"
    "&icon_color=00a8ff"
    "&border_color=e62429"
    "&rank_icon=github"
)

OUT_PATH = os.path.join("assets", "github-stats-spider.svg")

SPIDER_ICON_SVG = """<svg x="-34" y="-26" width="58" height="58" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" data-testid="spider-rank-icon">
          <defs>
            <linearGradient id="spideySplit" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#ff2e3a" />
              <stop offset="49%" stop-color="#ff2e3a" />
              <stop offset="51%" stop-color="#00a8ff" />
              <stop offset="100%" stop-color="#00a8ff" />
            </linearGradient>
          </defs>
          <g fill="none" stroke="url(#spideySplit)" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M44 41 L31 28 L35 10" />
            <path d="M56 41 L69 28 L65 10" />
            <path d="M42 46 L21 36 L14 18" />
            <path d="M58 46 L79 36 L86 18" />
            <path d="M42 53 L21 62 L14 82" />
            <path d="M58 53 L79 62 L86 82" />
            <path d="M44 58 L32 72 L36 91" />
            <path d="M56 58 L68 72 L64 91" />
          </g>
          <path d="M46 37 L44 30 L48 34 M54 37 L56 30 L52 34" fill="none" stroke="url(#spideySplit)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
          <polygon points="50,35 58,44 50,53 42,44" fill="url(#spideySplit)" />
          <polygon points="50,54 60,64 50,82 40,64" fill="url(#spideySplit)" />
          <polygon points="50,38 50,51 44,44" fill="#0a0d14" fill-opacity="0.28" />
          <polygon points="50,56 50,79 42,64" fill="#0a0d14" fill-opacity="0.28" />
        </svg>"""


def main():
    req = urllib.request.Request(STATS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        svg = resp.read().decode("utf-8")

    # Never overwrite the committed SVG with an error response
    if "<svg" not in svg or "Something went wrong" in svg or "Maximum retries" in svg:
        print("Upstream returned non-valid stats SVG; keeping existing file.", file=sys.stderr)
        return 0

    pattern = r'<svg[^>]*data-testid="github-rank-icon"[\s\S]*?</svg>'
    new_svg, count = re.subn(pattern, SPIDER_ICON_SVG, svg, count=1)
    if count != 1:
        print(f"Expected 1 github-rank-icon element, found {count}; keeping existing file.", file=sys.stderr)
        return 0

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(new_svg)
    print(f"Updated {OUT_PATH} ({len(new_svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
