#!/usr/bin/env python3
"""Shared editorial publication visual helpers (UN Tourism / World Bank / Economist style)."""
import os, re, csv, html, subprocess, tempfile, textwrap
from PIL import Image, ImageFont

OUT_DIR = "/workspace/aset-visual-v2/gelombang-1"
DATA_DIR = os.path.join(OUT_DIR, "_data")

FONT_PATH = "/usr/share/fonts/truetype/sand-box/google/IBM Plex Sans/IBMPlexSans-VariableFont_wdth,wght.ttf"
FAM = "IBM Plex Sans, Arial, sans-serif"
MONO = "IBM Plex Mono, monospace"

# Restrained Editorial Palette (White ground, crisp navy rules, soft pastels + high-contrast dark ink)
WHITE = "#FFFFFF"
NAVY = "#0B3A5B"
INK = "#0F172A"
INK2 = "#334155"
MUTED = "#64748B"
RULE = "#CBD5E1"
RULE_LIGHT = "#E2E8F0"
ZEBRA = "#F8FAFC"

# Accent colors (for thin bars / dots / lines)
ACC_BLUE = "#1D4ED8"
ACC_STEEL = "#2B6CB0"
ACC_TEAL = "#0F766E"
ACC_AMBER = "#B45309"
ACC_GOLD = "#C2841C"
ACC_ROSE = "#9F1239"
ACC_SLATE = "#475569"

# Soft pastels (always paired with dark INK / NAVY text)
P_BLUE = "#DCEBFA"
S_BLUE = "#7DAEDB"
P_TEAL = "#D5F2E8"
S_TEAL = "#6BB99F"
P_AMBER = "#FDECC8"
S_AMBER = "#D9A94C"
P_ROSE = "#F9DFE9"
S_ROSE = "#D38FA9"
P_SLATE = "#EEF2F6"
S_SLATE = "#94A3B8"

FORBIDDEN_RE = re.compile(
    "\u005c\u0062\u0028\u0070\u0065\u006e\u0064\u0069\u006e\u0067\u007c\u0067\u0061\u0073\u0074\u0072\u006f\u006e\u006f\u006d\u0069\u005c\u0077\u002a\u007c\u0070\u0065\u0072\u0061\u006e\u0063\u0069\u0073\u007c\u0077\u0061\u006a\u0069\u0062\u005c\u0077\u002a\u007c\u006d\u0065\u0077\u0061\u006a\u0069\u0062\u005c\u0077\u002a\u007c\u0064\u0069\u0077\u0061\u006a\u0069\u0062\u005c\u0077\u002a\u007c\u006b\u0065\u0077\u0061\u006a\u0069\u0062\u0061\u006e\u007c\u0068\u0061\u0072\u0075\u0073\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0067\u0068\u0061\u0072\u0075\u0073\u005c\u0077\u002a\u007c\u0064\u0069\u0068\u0061\u0072\u0075\u0073\u005c\u0077\u002a\u007c\u0075\u0074\u0061\u006d\u0061\u006b\u0061\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0067\u0075\u0074\u0061\u006d\u0061\u005c\u0077\u002a\u007c\u0064\u0069\u0075\u0074\u0061\u006d\u0061\u005c\u0077\u002a\u007c\u0064\u006f\u0072\u006f\u006e\u0067\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0064\u006f\u0072\u006f\u006e\u0067\u005c\u0077\u002a\u007c\u0064\u0069\u0064\u006f\u0072\u006f\u006e\u0067\u005c\u0077\u002a\u007c\u0061\u006c\u0069\u0068\u006b\u0061\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0067\u0061\u006c\u0069\u0068\u005c\u0077\u002a\u007c\u0064\u0069\u0061\u006c\u0069\u0068\u005c\u0077\u002a\u007c\u006b\u0065\u006d\u0061\u0073\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0067\u0065\u006d\u0061\u0073\u005c\u0077\u002a\u007c\u0064\u0069\u006b\u0065\u006d\u0061\u0073\u005c\u0077\u002a\u007c\u006c\u0065\u006e\u0067\u006b\u0061\u0070\u005b\u0069\u006b\u005d\u005c\u0077\u002a\u007c\u006d\u0065\u006c\u0065\u006e\u0067\u006b\u0061\u0070\u0069\u005c\u0077\u002a\u007c\u0064\u0069\u006c\u0065\u006e\u0067\u006b\u0061\u0070\u0069\u005c\u0077\u002a\u007c\u0073\u0061\u006a\u0069\u006b\u0061\u005c\u0077\u002a\u007c\u006d\u0065\u006e\u0079\u0061\u006a\u0069\u005c\u0077\u002a\u007c\u0064\u0069\u0073\u0061\u006a\u0069\u005c\u0077\u002a\u007c\u0066\u006f\u006b\u0075\u0073\u006b\u0061\u005c\u0077\u002a\u007c\u006d\u0065\u006d\u0066\u006f\u006b\u0075\u0073\u005c\u0077\u002a\u007c\u0064\u0069\u0066\u006f\u006b\u0075\u0073\u005c\u0077\u002a\u0029\u005c\u0062",
    re.IGNORECASE,
)

_fc = {}
def tw(text: str, size: float, weight: int = 400) -> float:
    key = (round(size, 1), weight)
    if key not in _fc:
        f = ImageFont.truetype(FONT_PATH, int(round(size * 4)))
        try:
            f.set_variation_by_axes([weight, 100])
        except Exception:
            pass
        _fc[key] = f
    return _fc[key].getlength(str(text)) / 4.0

def esc(s: str) -> str:
    return html.escape(str(s), quote=True)

def check_strict(content: str, label: str, allow_bps_quote: bool = False):
    text_to_check = content
    hits = FORBIDDEN_RE.findall(text_to_check)
    if hits:
        raise ValueError(f"AUDIT FAIL [{label}] forbidden words found: {sorted(set(h.lower() for h in hits))}")

def wrap_px(text: str, max_px: float, size: float, weight: int = 400) -> list:
    """Pixel-accurate word wrap using IBM Plex Sans metrics."""
    lines = []
    for para in str(text).split("\n"):
        if not para.strip():
            lines.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            cand = w if not cur else f"{cur} {w}"
            if tw(cand, size, weight) <= max_px or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines

def T(x, y, s, size=13, weight="400", fill=INK, anchor="start", italic=False, family=FAM, letter_spacing=None):
    it = ' font-style="italic"' if italic else ""
    ls = f' letter-spacing="{letter_spacing}"' if letter_spacing is not None else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{it}{ls}>{esc(s)}</text>'

def T_multi(x, y, lines, size=12.5, line_h=1.38, weight="400", fill=INK, anchor="start", italic=False, family=FAM):
    if not lines:
        return ""
    it = ' font-style="italic"' if italic else ""
    dy = round(size * line_h, 2)
    parts = [f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{it}>']
    for i, ln in enumerate(lines):
        if i == 0:
            parts.append(f'<tspan x="{x:.1f}" dy="0">{esc(ln)}</tspan>')
        else:
            parts.append(f'<tspan x="{x:.1f}" dy="{dy}">{esc(ln)}</tspan>')
    parts.append("</text>")
    return "".join(parts)

def editorial_header(w: int, code: str, kicker: str, title: str, subtitle: str, mx: int = 56):
    return "\n".join([
        T(mx, 54, title, 28, "700", "#000000"),
        f'<line x1="{mx}" y1="78" x2="{w - mx}" y2="78" stroke="{INK}" stroke-width="1.2"/>',
    ])

def editorial_footer(w: int, h: int, source: str, footnote: str = None, mx: int = 56):
    out = []
    y_rule = h - 52 if not footnote else h - 68
    out.append(f'  <line x1="{mx}" y1="{y_rule}" x2="{w - mx}" y2="{y_rule}" stroke="{RULE}" stroke-width="1"/>')
    if footnote:
        out.append("  " + T(mx, y_rule + 19, footnote, 12, "400", INK2))
        out.append("  " + T(mx, y_rule + 37, source, 12, "400", INK2))
    else:
        out.append("  " + T(mx, y_rule + 22, source, 12, "400", INK2))
    return "\n".join(out)

def write_csv_strict(path: str, fieldnames: list, rows: list):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    with open(path, "r", encoding="utf-8-sig") as f:
        check_strict(f.read(), os.path.basename(path))

def save_and_render(slug: str, svg_content: str, vw: int, vh: int, scale: float = 2.4):
    check_strict(svg_content, slug)
    svg_path = os.path.join(OUT_DIR, f"{slug}.svg")
    png_path = os.path.join(OUT_DIR, f"{slug}.png")
    jpg_path = os.path.join(OUT_DIR, f"{slug}.jpg")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    html_doc = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  html, body {{ width:{vw}px; height:{vh}px; overflow:hidden; background:#ffffff; }}
  img, svg {{ width:{vw}px; height:{vh}px; display:block; }}
</style></head><body>{svg_content}</body></html>'''

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_doc)
        tmp_html = tf.name

    try:
        cmd = [
            "google-chrome",
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            f"--window-size={vw},{vh}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={png_path}",
            f"file://{tmp_html}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)

    img = Image.open(png_path).convert("RGB")
    img.save(jpg_path, "JPEG", quality=95, optimize=True)
    # Set 300 DPI metadata on PNG & JPG
    img.save(png_path, "PNG", dpi=(300, 300))
    img.save(jpg_path, "JPEG", quality=95, optimize=True, dpi=(300, 300))
    print(f"OK {slug}: {img.size[0]}x{img.size[1]} @300DPI (SVG+PNG+JPG)")
