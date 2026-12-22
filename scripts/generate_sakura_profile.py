#!/usr/bin/env python3
"""
Sakura-Cream Pixel Journal SVG Generator for Angel-Gril's GitHub Profile.
Generates Light & Dark paired, XML-validated static SVGs on an 846px 4-col Bento grid.
"""

import os
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
AVATAR_PATH = Path("D:/AI Agent/11/_inspect/avatar.png")

TOKENS = {
    "light": {
        "bg": "#FFF9FB",
        "surface": "#FFFFFF",
        "surface_alt": "#FFF0F5",
        "grid": "#FBE4EC",
        "border": "#F5C6D6",
        "border_strong": "#EB98B4",
        "text": "#4A3341",
        "text_muted": "#8E6D7E",
        "accent": "#F06292",
        "accent_soft": "#FFD6E4",
        "accent_2": "#6BB8F6",
        "accent_2_soft": "#E5F4FF",
        "gold": "#F0B156",
        "gold_soft": "#FFF4DF",
        "mint": "#5DC2A0",
        "mint_soft": "#E4F8F0",
        "petal_1": "#FFB7C5",
        "petal_2": "#FFD1DC",
        "petal_3": "#FFA0B8",
        "shadow": "#F3D3DF",
        "cat_body": "#FFFFFF",
        "cat_stroke": "#6E4D5E",
        "cat_ear": "#FFB3C6",
        "cat_blush": "#FF9EBB",
        "cat_eye": "#5BAEEB",
        "vinyl_outer": "#3D2B38",
        "vinyl_groove": "#5A4052",
        "vinyl_label": "#FF9EBB",
        "sky_top": "#FFE7F0",
        "sky_bot": "#E4F4FF",
    },
    "dark": {
        "bg": "#191422",
        "surface": "#221B2E",
        "surface_alt": "#2C223B",
        "grid": "#2D233D",
        "border": "#48365E",
        "border_strong": "#8A567C",
        "text": "#FCECF3",
        "text_muted": "#BA9FB3",
        "accent": "#FF8EB3",
        "accent_soft": "#4A2742",
        "accent_2": "#86CFFF",
        "accent_2_soft": "#1E344A",
        "gold": "#FFD080",
        "gold_soft": "#3D3024",
        "mint": "#7AE0BC",
        "mint_soft": "#1E3A34",
        "petal_1": "#FF8EB3",
        "petal_2": "#FFB7C5",
        "petal_3": "#F06292",
        "shadow": "#110D18",
        "cat_body": "#FFF4F8",
        "cat_stroke": "#422E3D",
        "cat_ear": "#FF8EB3",
        "cat_blush": "#FF7AA8",
        "cat_eye": "#6BC4FF",
        "vinyl_outer": "#140F1C",
        "vinyl_groove": "#332642",
        "vinyl_label": "#FF8EB3",
        "sky_top": "#2D2042",
        "sky_bot": "#1E2D45",
    },
}

FONT_SANS = "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def save_svg(filename: str, content: str) -> None:
    # Strict XML validation
    ET.fromstring(content.encode("utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)
    out = ASSETS / filename
    out.write_text(content, encoding="utf-8")


def build_pixel_avatar_rects(x0: int, y0: int, cell: int = 3, grid_size: int = 32) -> str:
    """Convert Angel-Gril's real avatar into crisp SVG pixel-art rectangles."""
    if not AVATAR_PATH.exists():
        return ""
    im = Image.open(AVATAR_PATH).convert("RGB")
    w, h = im.size
    # Focus on the portrait face & upper ribbon area for maximum clarity
    crop_box = (int(w * 0.16), int(h * 0.02), int(w * 0.84), int(h * 0.70))
    im = im.crop(crop_box).resize((grid_size, grid_size), Image.Resampling.BILINEAR)
    # Quantize softly to 40 colors for crisp pastel pixel-art portrait
    im = im.quantize(colors=40, method=Image.Quantize.MEDIANCUT).convert("RGB")
    pixels = im.load()

    rects = []
    for gy in range(grid_size):
        gx = 0
        while gx < grid_size:
            rgb = pixels[gx, gy]
            run = 1
            while gx + run < grid_size and pixels[gx + run, gy] == rgb:
                run += 1
            color = f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"
            rx = x0 + gx * cell
            ry = y0 + gy * cell
            rw = run * cell
            rects.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{cell}" fill="{color}"/>')
            gx += run
    return "\n      ".join(rects)


def sakura_blossom(cx: float, cy: float, r: float, fill: str, center: str, opacity: float = 0.9) -> str:
    """Draw a delicate 5-petal sakura blossom."""
    petals = []
    for angle in (0, 72, 144, 216, 288):
        petals.append(
            f'<ellipse cx="0" cy="{-r * 0.78:.1f}" rx="{r * 0.44:.1f}" ry="{r * 0.72:.1f}" '
            f'fill="{fill}" transform="rotate({angle})"/>'
        )
    petals.append(f'<circle cx="0" cy="0" r="{r * 0.28:.1f}" fill="{center}"/>')
    return f'<g transform="translate({cx:.1f},{cy:.1f})" opacity="{opacity}">{"".join(petals)}</g>'


def ribbon_bow(cx: float, cy: float, fill: str, stroke: str, scale: float = 1.0) -> str:
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <path d="M-2,2 L-9,12 L-4,10 L-1,13 Z" fill="{fill}" stroke="{stroke}" stroke-width="1"/>
      <path d="M2,2 L9,12 L4,10 L1,13 Z" fill="{fill}" stroke="{stroke}" stroke-width="1"/>
      <path d="M0,0 C-7,-8 -15,-4 -12,3 C-10,7 -4,5 0,1 Z" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>
      <path d="M0,0 C7,-8 15,-4 12,3 C10,7 4,5 0,1 Z" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>
      <circle cx="0" cy="1" r="2.6" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>
    </g>'''


def card_frame(w: int, h: int, t: dict, title: str = "", badge: str = "", badge_color: str = "") -> str:
    """Shared Sakura-Cream Journal card shell with grid texture and cute header."""
    bc = badge_color or t["accent_soft"]
    bt = t["accent"] if bc == t["accent_soft"] else t["text"]
    header = ""
    if title:
        header = f'''
  <rect x="1" y="1" width="{w-2}" height="32" rx="14" fill="{t["surface_alt"]}"/>
  <rect x="1" y="18" width="{w-2}" height="15" fill="{t["surface_alt"]}"/>
  <line x1="1" y1="33" x2="{w-1}" y2="33" stroke="{t["border"]}" stroke-width="1"/>
  <circle cx="18" cy="17" r="4.5" fill="{t["accent"]}"/>
  <circle cx="32" cy="17" r="4.5" fill="{t["accent_2"]}"/>
  <circle cx="46" cy="17" r="4.5" fill="{t["gold"]}"/>
  <text x="62" y="21.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["text"]}" letter-spacing="0.4">{esc(title)}</text>'''
        if badge:
            bw = max(54, len(badge) * 7 + 18)
            bx = w - bw - 12
            header += f'''
  <rect x="{bx}" y="8" width="{bw}" height="18" rx="9" fill="{bc}"/>
  <text x="{bx + bw/2:.1f}" y="20.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{bt}">{esc(badge)}</text>'''

    return f'''  <defs>
    <pattern id="grid-{w}-{h}" width="18" height="18" patternUnits="userSpaceOnUse">
      <path d="M 18 0 L 0 0 0 18" fill="none" stroke="{t["grid"]}" stroke-width="0.9"/>
    </pattern>
  </defs>
  <rect x="4" y="4" width="{w-6}" height="{h-6}" rx="15" fill="{t["shadow"]}" opacity="0.55"/>
  <rect x="1" y="1" width="{w-4}" height="{h-4}" rx="15" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>
  <rect x="2" y="2" width="{w-6}" height="{h-6}" rx="14" fill="url(#grid-{w}-{h})" opacity="0.7"/>
  {header}'''


# ---------------------------------------------------------------------------
# 1. HERO BANNER (846 x 244)
# ---------------------------------------------------------------------------
def gen_hero(mode: str, avatar_rects: str) -> str:
    t = TOKENS[mode]
    w, h = 846, 244
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Angel-Gril Sakura Profile Banner">
  <defs>
    <pattern id="hero-grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="{t["grid"]}" stroke-width="1"/>
    </pattern>
    <linearGradient id="hero-wash" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["surface"]}"/>
      <stop offset="55%" stop-color="{t["bg"]}"/>
      <stop offset="100%" stop-color="{t["surface_alt"]}"/>
    </linearGradient>
    <linearGradient id="name-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}"/>
      <stop offset="65%" stop-color="{t["border_strong"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}"/>
    </linearGradient>
    <clipPath id="avatar-clip">
      <rect x="44" y="54" width="96" height="96" rx="10"/>
    </clipPath>
    <style>
      @keyframes petalFall1 {{
        0% {{ transform: translate(0px, -18px) rotate(0deg); opacity: 0; }}
        15% {{ opacity: 0.9; }}
        85% {{ opacity: 0.85; }}
        100% {{ transform: translate(-26px, 210px) rotate(140deg); opacity: 0; }}
      }}
      @keyframes petalFall2 {{
        0% {{ transform: translate(0px, -20px) rotate(20deg); opacity: 0; }}
        20% {{ opacity: 0.85; }}
        85% {{ opacity: 0.8; }}
        100% {{ transform: translate(22px, 220px) rotate(-130deg); opacity: 0; }}
      }}
      @keyframes gentleFloat {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-4px); }}
      }}
      @keyframes catBlink {{
        0%, 44%, 48%, 100% {{ transform: scaleY(1); }}
        46% {{ transform: scaleY(0.12); }}
      }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.4; }}
      }}
      .p1 {{ animation: petalFall1 7.5s ease-in-out infinite; }}
      .p2 {{ animation: petalFall2 9.2s ease-in-out infinite 1.8s; }}
      .p3 {{ animation: petalFall1 8.4s ease-in-out infinite 3.4s; }}
      .p4 {{ animation: petalFall2 10.0s ease-in-out infinite 0.7s; }}
      .p5 {{ animation: petalFall1 6.8s ease-in-out infinite 4.5s; }}
      .float-slow {{ animation: gentleFloat 4.2s ease-in-out infinite; }}
      .blink-eye {{ transform-box: fill-box; transform-origin: center; animation: catBlink 4.8s infinite; }}
      .online-dot {{ animation: pulseDot 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <!-- Outer journal sheet -->
  <rect x="4" y="4" width="{w-6}" height="{h-6}" rx="18" fill="{t["shadow"]}" opacity="0.6"/>
  <rect x="1" y="1" width="{w-4}" height="{h-4}" rx="18" fill="url(#hero-wash)" stroke="{t["border"]}" stroke-width="1.8"/>
  <rect x="2" y="2" width="{w-6}" height="{h-6}" rx="17" fill="url(#hero-grid)" opacity="0.75"/>

  <!-- Inner stitched journal border -->
  <rect x="12" y="12" width="{w-26}" height="{h-26}" rx="13" fill="none" stroke="{t["border_strong"]}" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.65"/>

  <!-- Top sakura branch accent (right) -->
  <path d="M 650 13 Q 715 36 785 24 Q 812 20 832 34" fill="none" stroke="{t["border_strong"]}" stroke-width="2.2" stroke-linecap="round" opacity="0.6"/>
  <path d="M 725 27 Q 748 48 776 52" fill="none" stroke="{t["border_strong"]}" stroke-width="1.6" stroke-linecap="round" opacity="0.5"/>
  {sakura_blossom(688, 25, 11, t["petal_1"], t["gold"], 0.92)}
  {sakura_blossom(742, 34, 9, t["petal_2"], t["accent"], 0.88)}
  {sakura_blossom(776, 52, 8, t["petal_1"], t["gold"], 0.85)}
  {sakura_blossom(805, 24, 10, t["petal_3"], t["gold"], 0.85)}

  <!-- Falling sakura petals -->
  <g class="p1"><ellipse cx="260" cy="24" rx="6" ry="3.5" fill="{t["petal_1"]}" transform="rotate(25 260 24)"/></g>
  <g class="p2"><ellipse cx="470" cy="18" rx="5.5" ry="3.2" fill="{t["petal_2"]}" transform="rotate(-20 470 18)"/></g>
  <g class="p3"><ellipse cx="620" cy="22" rx="6.5" ry="3.6" fill="{t["petal_3"]}" transform="rotate(35 620 22)"/></g>
  <g class="p4"><ellipse cx="730" cy="30" rx="5" ry="3" fill="{t["petal_1"]}" transform="rotate(-30 730 30)"/></g>
  <g class="p5"><ellipse cx="360" cy="20" rx="4.5" ry="2.8" fill="{t["petal_2"]}" transform="rotate(15 360 20)"/></g>

  <!-- Polaroid frame with pixelized real avatar -->
  <g transform="rotate(-2.2 92 115)">
    <rect x="34" y="42" width="118" height="148" rx="12" fill="{t["shadow"]}" opacity="0.5"/>
    <rect x="31" y="39" width="118" height="148" rx="12" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.6"/>
    <!-- Washi tape sticker at top of polaroid -->
    <rect x="65" y="31" width="50" height="14" rx="3" fill="{t["accent_2_soft"]}" stroke="{t["accent_2"]}" stroke-width="1" opacity="0.95"/>
    <rect x="44" y="54" width="96" height="96" rx="10" fill="{t["surface_alt"]}"/>
    <g clip-path="url(#avatar-clip)">
      {avatar_rects}
    </g>
    <rect x="44" y="54" width="96" height="96" rx="10" fill="none" stroke="{t["border"]}" stroke-width="1.4"/>
    <text x="90" y="172" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["text_muted"]}">angel-gril.px</text>
  </g>
  {ribbon_bow(146, 56, t["accent_soft"], t["accent"], 0.9)}

  <!-- Main identity copy -->
  <g transform="translate(184, 52)">
    <!-- Online status badge -->
    <rect x="0" y="0" width="218" height="24" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>
    <circle cx="15" cy="12" r="4.5" fill="{t["mint"]}" class="online-dot"/>
    <text x="27" y="15.8" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["text_muted"]}">SAKURA GARDEN · ONLINE</text>

    <!-- Display title -->
    <text x="0" y="68" font-family="{FONT_SANS}" font-size="40" font-weight="800" fill="url(#name-grad)" letter-spacing="0.5">Angel-Gril</text>
    <!-- Cute sparkle next to name -->
    <path d="M 232 40 L 235 48 L 243 51 L 235 54 L 232 62 L 229 54 L 221 51 L 229 48 Z" fill="{t["gold"]}"/>
    <path d="M 250 30 L 252 35 L 257 37 L 252 39 L 250 44 L 248 39 L 243 37 L 248 35 Z" fill="{t["accent_2"]}"/>

    <!-- Subtitle (contrasting cute & hardcore) -->
    <text x="2" y="99" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="{t["text"]}">写点硬核代码，也爱樱花、像素与一切漂亮的小东西</text>
    <text x="2" y="122" font-family="{FONT_MONO}" font-size="12" fill="{t["text_muted"]}">AI Tools · Protocol Analysis · Creative Web · Sweet Pixel Vibes</text>

    <!-- Mini tag pills -->
    <g transform="translate(0, 138)">
      <rect x="0" y="0" width="98" height="24" rx="12" fill="{t["accent_soft"]}"/>
      <text x="49" y="15.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["accent"]}">Pythonista</text>

      <rect x="108" y="0" width="114" height="24" rx="12" fill="{t["accent_2_soft"]}"/>
      <text x="165" y="15.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["accent_2"]}">AI &amp; Reverse</text>

      <rect x="232" y="0" width="112" height="24" rx="12" fill="{t["gold_soft"]}"/>
      <text x="288" y="15.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["gold"]}">Sakura Lover</text>

      <rect x="354" y="0" width="104" height="24" rx="12" fill="{t["mint_soft"]}"/>
      <text x="406" y="15.8" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["mint"]}">32 Originals</text>
    </g>
  </g>

  <!-- Right-bottom peeking cute pixel cat sticker (outer translate + inner animation) -->
  <g transform="translate(694, 122)">
    <g class="float-slow">
    <!-- Mini note card -->
    <rect x="0" y="18" width="118" height="76" rx="14" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.5"/>
    <!-- Cat ears -->
    <polygon points="28,24 38,2 52,22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="34,21 39,9 47,20" fill="{t["cat_ear"]}"/>
    <polygon points="90,24 80,2 66,22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="84,21 79,9 71,20" fill="{t["cat_ear"]}"/>
    <!-- Cat head -->
    <ellipse cx="59" cy="40" rx="34" ry="24" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8"/>
    <!-- Sakura on ear -->
    {sakura_blossom(84, 17, 6.5, t["petal_1"], t["gold"], 0.98)}
    <!-- Blinking blue eyes -->
    <g class="blink-eye">
      <circle cx="46" cy="39" r="4.2" fill="{t["cat_eye"]}"/>
      <circle cx="47.5" cy="37.5" r="1.4" fill="#FFFFFF"/>
      <circle cx="72" cy="39" r="4.2" fill="{t["cat_eye"]}"/>
      <circle cx="73.5" cy="37.5" r="1.4" fill="#FFFFFF"/>
    </g>
    <!-- Blush & tiny mouth -->
    <ellipse cx="36" cy="45" rx="4.5" ry="2.4" fill="{t["cat_blush"]}" opacity="0.7"/>
    <ellipse cx="82" cy="45" rx="4.5" ry="2.4" fill="{t["cat_blush"]}" opacity="0.7"/>
    <path d="M 55 44 Q 57 47 59 44 Q 61 47 63 44" fill="none" stroke="{t["cat_stroke"]}" stroke-width="1.5" stroke-linecap="round"/>
    <!-- Paws on card edge -->
    <ellipse cx="40" cy="63" rx="8" ry="5" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.5"/>
    <ellipse cx="78" cy="63" rx="8" ry="5" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.5"/>
    <text x="59" y="83" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{t["accent"]}">Welcome~</text>
    </g>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 2. BENTO W01: PIXEL CAT DESK COMPANION (418 x 168)
# ---------------------------------------------------------------------------
def gen_widget_cat(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 418, 168
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sakura Kitty Desk Companion">
  <style>
    @keyframes tailWag {{
      0%, 100% {{ transform: rotate(-6deg); }}
      50% {{ transform: rotate(10deg); }}
    }}
    @keyframes kittyBlink {{
      0%, 45%, 49%, 100% {{ transform: scaleY(1); }}
      47% {{ transform: scaleY(0.1); }}
    }}
    @keyframes heartFloat {{
      0%, 100% {{ transform: translateY(0px); opacity: 0.75; }}
      50% {{ transform: translateY(-5px); opacity: 1; }}
    }}
    .tail {{ transform-box: fill-box; transform-origin: left bottom; animation: tailWag 2.6s ease-in-out infinite; }}
    .k-eye {{ transform-box: fill-box; transform-origin: center; animation: kittyBlink 4.4s infinite; }}
    .heart {{ animation: heartFloat 2.8s ease-in-out infinite; }}
  </style>
  {card_frame(w, h, t, "KITTY_COMPANION.APP", "MOOD: SWEET", t["accent_soft"])}

  <!-- Cute desk ground -->
  <rect x="20" y="136" width="378" height="14" rx="7" fill="{t["surface_alt"]}" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Pixel-styled cozy kitty on left -->
  <g transform="translate(36, 52)">
    <!-- Tail -->
    <path d="M 80 76 Q 104 68 99 48" fill="none" stroke="{t["cat_stroke"]}" stroke-width="6" stroke-linecap="round" class="tail"/>
    <path d="M 80 76 Q 104 68 99 48" fill="none" stroke="{t["cat_body"]}" stroke-width="3.2" stroke-linecap="round" class="tail"/>
    <!-- Body -->
    <ellipse cx="52" cy="68" rx="30" ry="22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8"/>
    <!-- Cute blue ribbon collar echoing avatar -->
    <path d="M 33 56 Q 52 63 71 56" fill="none" stroke="{t["accent_2"]}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="52" cy="62" r="3.6" fill="{t["gold"]}" stroke="{t["cat_stroke"]}" stroke-width="1"/>
    <!-- Ears -->
    <polygon points="26,28 32,6 47,22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="31,24 34,12 43,21" fill="{t["cat_ear"]}"/>
    <polygon points="78,28 72,6 57,22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="73,24 70,12 61,21" fill="{t["cat_ear"]}"/>
    <!-- Head -->
    <ellipse cx="52" cy="37" rx="29" ry="22" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.8"/>
    {sakura_blossom(72, 18, 6.2, t["petal_1"], t["gold"], 0.98)}
    <!-- Eyes -->
    <g class="k-eye">
      <circle cx="41" cy="36" r="3.8" fill="{t["cat_eye"]}"/>
      <circle cx="42.3" cy="34.6" r="1.3" fill="#FFFFFF"/>
      <circle cx="63" cy="36" r="3.8" fill="{t["cat_eye"]}"/>
      <circle cx="64.3" cy="34.6" r="1.3" fill="#FFFFFF"/>
    </g>
    <!-- Blush & smile -->
    <ellipse cx="32" cy="42" rx="4" ry="2.2" fill="{t["cat_blush"]}" opacity="0.75"/>
    <ellipse cx="72" cy="42" rx="4" ry="2.2" fill="{t["cat_blush"]}" opacity="0.75"/>
    <path d="M 48 41 Q 50 44 52 41 Q 54 44 56 41" fill="none" stroke="{t["cat_stroke"]}" stroke-width="1.4" stroke-linecap="round"/>
    <!-- Paws -->
    <ellipse cx="39" cy="86" rx="8" ry="4.5" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.5"/>
    <ellipse cx="65" cy="86" rx="8" ry="4.5" fill="{t["cat_body"]}" stroke="{t["cat_stroke"]}" stroke-width="1.5"/>
  </g>

  <!-- Floating mini heart (outer translate + inner animation) -->
  <g transform="translate(128, 52)">
    <g class="heart">
      <path d="M 7 12 C 7 12 0 7.5 0 3.8 C 0 1.6 1.7 0 3.8 0 C 5.2 0 6.4 0.8 7 2 C 7.6 0.8 8.8 0 10.2 0 C 12.3 0 14 1.6 14 3.8 C 14 7.5 7 12 7 12 Z" fill="{t["accent"]}"/>
    </g>
  </g>

  <!-- Journal speech bubble -->
  <g transform="translate(154, 48)">
    <rect x="0" y="0" width="242" height="76" rx="14" fill="{t["surface_alt"]}" stroke="{t["border_strong"]}" stroke-width="1.4"/>
    <polygon points="0,34 -11,40 0,46" fill="{t["surface_alt"]}" stroke="{t["border_strong"]}" stroke-width="1.4" stroke-linejoin="round"/>
    <rect x="-2" y="34.5" width="4" height="11" fill="{t["surface_alt"]}"/>
    <text x="16" y="27" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" fill="{t["text"]}">喵~ 欢迎来到我的樱花小花园</text>
    <text x="16" y="49" font-family="{FONT_SANS}" font-size="12" fill="{t["text_muted"]}">写代码、挖协议、攒奇思妙想</text>
    <text x="16" y="66" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["accent"]}">BUGS: 0  ·  SAKURA: MAX</text>
  </g>
</svg>'''


# ---------------------------------------------------------------------------
# 3. BENTO W02: PINK VINYL MUSIC DECK (418 x 168)
# ---------------------------------------------------------------------------
def gen_widget_vinyl(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 418, 168
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sakura Vinyl Music Deck">
  <style>
    @keyframes spinDisc {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes eq1 {{ 0%, 100% {{ height: 8px; y: 120px; }} 50% {{ height: 22px; y: 106px; }} }}
    @keyframes eq2 {{ 0%, 100% {{ height: 18px; y: 110px; }} 50% {{ height: 7px; y: 121px; }} }}
    @keyframes eq3 {{ 0%, 100% {{ height: 11px; y: 117px; }} 50% {{ height: 25px; y: 103px; }} }}
    @keyframes eq4 {{ 0%, 100% {{ height: 20px; y: 108px; }} 50% {{ height: 9px; y: 119px; }} }}
    .disc {{ transform-box: fill-box; transform-origin: center; animation: spinDisc 9s linear infinite; }}
    .b1 {{ animation: eq1 1.1s ease-in-out infinite; }}
    .b2 {{ animation: eq2 0.9s ease-in-out infinite 0.15s; }}
    .b3 {{ animation: eq3 1.25s ease-in-out infinite 0.3s; }}
    .b4 {{ animation: eq4 1.0s ease-in-out infinite 0.45s; }}
  </style>
  {card_frame(w, h, t, "SAKURA_PLAYER.FM", "LOOPING", t["accent_2_soft"])}

  <!-- Spinning vinyl disc -->
  <g transform="translate(82, 100)">
    <g class="disc">
      <circle cx="0" cy="0" r="46" fill="{t["vinyl_outer"]}" stroke="{t["border_strong"]}" stroke-width="1.6"/>
      <circle cx="0" cy="0" r="38" fill="none" stroke="{t["vinyl_groove"]}" stroke-width="1.1"/>
      <circle cx="0" cy="0" r="31" fill="none" stroke="{t["vinyl_groove"]}" stroke-width="1.1"/>
      <circle cx="0" cy="0" r="24" fill="none" stroke="{t["vinyl_groove"]}" stroke-width="1.1"/>
      <!-- Gloss arc -->
      <path d="M -29 -24 A 38 38 0 0 1 12 -36" fill="none" stroke="#FFFFFF" stroke-width="2" opacity="0.22" stroke-linecap="round"/>
      <!-- Sakura center label -->
      <circle cx="0" cy="0" r="16" fill="{t["vinyl_label"]}"/>
      {sakura_blossom(0, 0, 8.5, "#FFF7FA", t["gold"], 0.95)}
      <circle cx="0" cy="0" r="3" fill="{t["surface"]}"/>
    </g>
    <!-- Tonearm -->
    <circle cx="48" cy="-34" r="6" fill="{t["surface_alt"]}" stroke="{t["border_strong"]}" stroke-width="1.5"/>
    <path d="M 48 -34 L 40 -6 L 26 8" fill="none" stroke="{t["gold"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="22" y="5" width="7" height="5" rx="1.5" fill="{t["accent"]}" transform="rotate(-40 25 7)"/>
  </g>

  <!-- Track info & playback deck -->
  <g transform="translate(158, 52)">
    <text x="0" y="16" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{t["accent"]}" letter-spacing="0.8">NOW SPINNING · LO-FI</text>
    <text x="0" y="40" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{t["text"]}">樱花雨与深夜代码</text>
    <text x="0" y="59" font-family="{FONT_MONO}" font-size="11" fill="{t["text_muted"]}">Sakura Breeze · Coding Radio</text>

    <!-- Progress bar -->
    <rect x="0" y="74" width="166" height="6" rx="3" fill="{t["surface_alt"]}" stroke="{t["border"]}" stroke-width="0.8"/>
    <rect x="0" y="74" width="112" height="6" rx="3" fill="{t["accent"]}"/>
    <circle cx="112" cy="77" r="4.5" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="2"/>
    <text x="0" y="95" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_muted"]}">02:14</text>
    <text x="166" y="95" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_muted"]}">03:20</text>
  </g>

  <!-- Animated equalizer bars on right -->
  <rect x="344" y="114" width="7" height="14" rx="3.5" fill="{t["accent"]}" class="b1"/>
  <rect x="356" y="108" width="7" height="20" rx="3.5" fill="{t["accent_2"]}" class="b2"/>
  <rect x="368" y="112" width="7" height="16" rx="3.5" fill="{t["petal_1"]}" class="b3"/>
  <rect x="380" y="106" width="7" height="22" rx="3.5" fill="{t["gold"]}" class="b4"/>
</svg>'''


# ---------------------------------------------------------------------------
# 4. BENTO W04: SKILL CLOUD DOCK (418 x 168)
# ---------------------------------------------------------------------------
def gen_widget_skills(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 418, 168
    pills = [
        # row 1
        (20, 50, 82, "Python", t["accent_soft"], t["accent"]),
        (110, 50, 108, "TypeScript", t["accent_2_soft"], t["accent_2"]),
        (226, 50, 62, "Go", t["mint_soft"], t["mint"]),
        (296, 50, 100, "JavaScript", t["gold_soft"], t["gold"]),
        # row 2
        (20, 86, 68, "Rust", t["gold_soft"], t["gold"]),
        (96, 86, 98, "AI Agents", t["accent_soft"], t["accent"]),
        (202, 86, 110, "Protocol/Rev", t["accent_2_soft"], t["accent_2"]),
        (320, 86, 76, "FastAPI", t["mint_soft"], t["mint"]),
    ]
    pill_svg = []
    for px, py, pw, label, bg, fg in pills:
        pill_svg.append(
            f'<rect x="{px}" y="{py}" width="{pw}" height="27" rx="13.5" fill="{bg}" stroke="{fg}" stroke-width="1" stroke-opacity="0.45"/>'
            f'<circle cx="{px+13}" cy="{py+13.5}" r="3.2" fill="{fg}"/>'
            f'<text x="{px + pw/2 + 5:.1f}" y="{py+17.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{fg}">{esc(label)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Skill Cloud Dock">
  {card_frame(w, h, t, "TOOLBOX.STICKERS", "STACK", t["mint_soft"])}
  {"".join(pill_svg)}
  <!-- Bottom sakura language mix ribbon -->
  <text x="22" y="135" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{t["text_muted"]}">ORIGINAL REPO MIX</text>
  <text x="394" y="135" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t["text_muted"]}">Python 53% · TS/JS 19% · Go 9% · More</text>
  <rect x="20" y="143" width="376" height="9" rx="4.5" fill="{t["surface_alt"]}"/>
  <rect x="20" y="143" width="200" height="9" rx="4.5" fill="{t["accent"]}"/>
  <rect x="223" y="143" width="72" height="9" rx="4.5" fill="{t["accent_2"]}"/>
  <rect x="298" y="143" width="38" height="9" rx="4.5" fill="{t["mint"]}"/>
  <rect x="339" y="143" width="57" height="9" rx="4.5" fill="{t["gold"]}"/>
</svg>'''


# ---------------------------------------------------------------------------
# 5. BENTO W08-A: SAKURA ISLAND MOOD WINDOW (204 x 168)
# ---------------------------------------------------------------------------
def gen_widget_mood(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 204, 168
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sakura Island Weather Window">
  <defs>
    <linearGradient id="sky-grad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["sky_top"]}"/>
      <stop offset="100%" stop-color="{t["sky_bot"]}"/>
    </linearGradient>
    <style>
      @keyframes cloudDrift {{
        0%, 100% {{ transform: translateX(0px); }}
        50% {{ transform: translateX(8px); }}
      }}
      .cloud {{ animation: cloudDrift 5s ease-in-out infinite; }}
    </style>
  </defs>
  {card_frame(w, h, t, "SAKURA.SKY")}

  <!-- Sky window pane -->
  <rect x="16" y="44" width="170" height="76" rx="12" fill="url(#sky-grad)" stroke="{t["border"]}" stroke-width="1.2"/>
  <!-- Cute sun/moon -->
  <circle cx="152" cy="68" r="13" fill="{t["gold"]}" opacity="0.92"/>
  <circle cx="152" cy="68" r="18" fill="{t["gold"]}" opacity="0.2"/>
  <!-- Fluffy cloud -->
  <g class="cloud">
    <ellipse cx="64" cy="84" rx="22" ry="12" fill="#FFFFFF" opacity="0.92"/>
    <circle cx="54" cy="76" r="11" fill="#FFFFFF" opacity="0.92"/>
    <circle cx="72" cy="74" r="13" fill="#FFFFFF" opacity="0.92"/>
  </g>
  {sakura_blossom(112, 92, 6, t["petal_1"], t["gold"], 0.95)}
  {sakura_blossom(138, 102, 4.8, t["petal_3"], t["gold"], 0.85)}

  <text x="102" y="138" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["text"]}">樱花岛 · 22°C</text>
  <text x="102" y="154" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{t["accent"]}">Petal Shower · Cozy</text>
</svg>'''


# ---------------------------------------------------------------------------
# 6. BENTO W08-B: STRAWBERRY MILK TEA TILE (204 x 168)
# ---------------------------------------------------------------------------
def gen_widget_tea(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 204, 168
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Strawberry Milk Energy Tile">
  <style>
    @keyframes steamRise {{
      0% {{ transform: translateY(4px); opacity: 0.25; }}
      50% {{ transform: translateY(-4px); opacity: 0.9; }}
      100% {{ transform: translateY(-9px); opacity: 0.15; }}
    }}
    .st1 {{ animation: steamRise 2.4s ease-in-out infinite; }}
    .st2 {{ animation: steamRise 2.4s ease-in-out infinite 0.7s; }}
  </style>
  {card_frame(w, h, t, "FUEL.BREW")}

  <!-- Rising steam -->
  <path d="M 88 64 Q 83 56 89 48" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" class="st1"/>
  <path d="M 106 62 Q 111 54 105 46" fill="none" stroke="{t["accent_2"]}" stroke-width="2" stroke-linecap="round" class="st2"/>

  <!-- Cute strawberry milk mug -->
  <g transform="translate(66, 68)">
    <!-- Handle -->
    <path d="M 56 12 C 70 12 70 36 56 36" fill="none" stroke="{t["border_strong"]}" stroke-width="4.5" stroke-linecap="round"/>
    <!-- Cup body -->
    <rect x="4" y="4" width="54" height="44" rx="12" fill="{t["surface_alt"]}" stroke="{t["border_strong"]}" stroke-width="1.8"/>
    <!-- Pink drink top -->
    <ellipse cx="31" cy="10" rx="22" ry="5.5" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.2"/>
    <!-- Cute kawaii face on mug -->
    <circle cx="22" cy="28" r="2.2" fill="{t["text"]}"/>
    <circle cx="40" cy="28" r="2.2" fill="{t["text"]}"/>
    <path d="M 28 31 Q 31 34 34 31" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round"/>
    <ellipse cx="16" cy="31" rx="3" ry="1.6" fill="{t["petal_1"]}"/>
    <ellipse cx="46" cy="31" rx="3" ry="1.6" fill="{t["petal_1"]}"/>
    <!-- Saucer -->
    <ellipse cx="31" cy="50" rx="34" ry="4.5" fill="{t["accent_soft"]}" stroke="{t["border"]}" stroke-width="1"/>
  </g>

  <text x="102" y="138" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["text"]}">草莓热牛奶</text>
  <text x="102" y="154" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{t["mint"]}">ENERGY: 100% READY</text>
</svg>'''


# ---------------------------------------------------------------------------
# 7. ANIMATED PIXEL RUNWAY DIVIDER (846 x 42)
# ---------------------------------------------------------------------------
def gen_divider(mode: str, label: str = "FEATURED PROJECTS · 精选原创仓库", filename: str = "divider-projects") -> str:
    t = TOKENS[mode]
    w, h = 846, 42
    # Generous width accounting for wider CJK glyphs + side dot margins
    est = sum(14 if ord(ch) > 127 else 8.8 for ch in label)
    tw = max(280, int(est) + 64)
    tx = (w - tw) / 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <line x1="16" y1="21" x2="{tx - 14:.1f}" y2="21" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="5 5"/>
  <line x1="{tx + tw + 14:.1f}" y1="21" x2="{w - 16}" y2="21" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="5 5"/>
  {sakura_blossom(24, 21, 7, t["petal_1"], t["gold"], 0.9)}
  {sakura_blossom(w - 24, 21, 7, t["petal_1"], t["gold"], 0.9)}
  <rect x="{tx:.1f}" y="6" width="{tw:.1f}" height="30" rx="15" fill="{t["surface"]}" stroke="{t["border_strong"]}" stroke-width="1.4"/>
  <circle cx="{tx + 16:.1f}" cy="21" r="3.5" fill="{t["accent"]}"/>
  <circle cx="{tx + tw - 16:.1f}" cy="21" r="3.5" fill="{t["accent_2"]}"/>
  <text x="{w/2:.1f}" y="25.2" text-anchor="middle" font-family="{FONT_SANS}" font-size="12.5" font-weight="700" fill="{t["text"]}" letter-spacing="0.4">{esc(label)}</text>
</svg>'''


# ---------------------------------------------------------------------------
# 8. FEATURED PROJECT CARDS (418 x 134, 6 clickable cards)
# ---------------------------------------------------------------------------
PROJECTS = [
    {
        "slug": "kimi-ppt",
        "repo": "Kimi-PPT-Skills",
        "tag": "AI SKILL",
        "lang": "Python",
        "stars": "8",
        "forks": "12",
        "desc1": "AI Agent 演示文稿全链路生成与复刻 Skill",
        "desc2": "支持双产出 PPTD + PPTX 成品与本地在线编辑器",
        "accent_key": "accent",
        "soft_key": "accent_soft",
        "icon": "slides",
    },
    {
        "slug": "apk-reverse",
        "repo": "apk-reverse-new",
        "tag": "REVERSE",
        "lang": "Python",
        "stars": "8",
        "forks": "11",
        "desc1": "Android APK 自动化逆向分析与安全研究工具箱",
        "desc2": "面向 Agent 与研究者的脱壳、协议与静态剖析工作流",
        "accent_key": "accent_2",
        "soft_key": "accent_2_soft",
        "icon": "shield",
    },
    {
        "slug": "flybird",
        "repo": "FlyBird-ProtocolAnalysis",
        "tag": "PROTOCOL",
        "lang": "Python",
        "stars": "6",
        "forks": "7",
        "desc1": "Flutter 客户端 APXS v2 协议分析与 mTLS 测绘",
        "desc2": "包含四条提取路线、纯协议复现与 CWE-602 加固建议",
        "accent_key": "mint",
        "soft_key": "mint_soft",
        "icon": "wave",
    },
    {
        "slug": "douying-api",
        "repo": "Douying-api",
        "tag": "FASTAPI",
        "lang": "Python",
        "stars": "5",
        "forks": "0",
        "desc1": "多平台短视频无水印解析与流式下载代理服务",
        "desc2": "覆盖抖音 / 小红书 / 快手，支持原画探测与 OpenAPI",
        "accent_key": "gold",
        "soft_key": "gold_soft",
        "icon": "play",
    },
    {
        "slug": "drawbox",
        "repo": "DrawBox",
        "tag": "GALLERY",
        "lang": "HTML / JS",
        "stars": "Live",
        "forks": "20k+ imgs",
        "desc1": "5,000+ 精选 AI 绘画提示词画廊与参考图匹配 Skill",
        "desc2": "纯静态极速搜索、灯箱预览与本地收藏，在线即开即用",
        "accent_key": "accent",
        "soft_key": "accent_soft",
        "icon": "palette",
    },
    {
        "slug": "ss-erp",
        "repo": "SS",
        "tag": "FULL-STACK",
        "lang": "TypeScript",
        "stars": "1",
        "forks": "1",
        "desc1": "松鼠跨境 ERP — Ozon 多店全链路运营与 MV3 插件",
        "desc2": "集成 AI 改图、定价核算、面单履约与 MCP Server",
        "accent_key": "accent_2",
        "soft_key": "accent_2_soft",
        "icon": "box",
    },
]


def project_icon_svg(kind: str, fg: str, bg: str) -> str:
    if kind == "slides":
        inner = f'<rect x="9" y="10" width="18" height="13" rx="2.5" fill="none" stroke="{fg}" stroke-width="2"/><line x1="18" y1="23" x2="18" y2="27" stroke="{fg}" stroke-width="2"/><line x1="13" y1="27" x2="23" y2="27" stroke="{fg}" stroke-width="2" stroke-linecap="round"/><circle cx="15" cy="16" r="2" fill="{fg}"/>'
    elif kind == "shield":
        inner = f'<path d="M18 8 L27 12 V19 C27 24 22.8 27.5 18 29 C13.2 27.5 9 24 9 19 V12 Z" fill="none" stroke="{fg}" stroke-width="2" stroke-linejoin="round"/><path d="M14.5 18.5 L17 21 L22 15.5" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    elif kind == "wave":
        inner = f'<path d="M8 19 H12 L15 11 L20 25 L23 17 H28" fill="none" stroke="{fg}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>'
    elif kind == "play":
        inner = f'<polygon points="14,11 26,18 14,25" fill="{fg}" stroke="{fg}" stroke-width="1.5" stroke-linejoin="round"/>'
    elif kind == "palette":
        inner = f'<circle cx="18" cy="18" r="9.5" fill="none" stroke="{fg}" stroke-width="2"/><circle cx="14.5" cy="15.5" r="1.8" fill="{fg}"/><circle cx="20.5" cy="14.5" r="1.8" fill="{fg}"/><circle cx="22" cy="19.5" r="1.8" fill="{fg}"/>'
    else:
        inner = f'<path d="M18 9 L27 13.8 V22.8 L18 27.5 L9 22.8 V13.8 Z" fill="none" stroke="{fg}" stroke-width="2" stroke-linejoin="round"/><path d="M9 14 L18 18.8 L27 14 M18 18.8 V27.5" fill="none" stroke="{fg}" stroke-width="1.6"/>'
    return f'<rect x="0" y="0" width="36" height="36" rx="10" fill="{bg}" stroke="{fg}" stroke-width="1.2" stroke-opacity="0.45"/>{inner}'


def gen_project_card(mode: str, proj: dict) -> str:
    t = TOKENS[mode]
    w, h = 418, 134
    fg = t[proj["accent_key"]]
    bg = t[proj["soft_key"]]
    star_label = f"★ {proj['stars']}" if proj["stars"] != "Live" else "LIVE DEMO"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(proj['repo'])}">
  {card_frame(w, h, t)}
  <!-- Top color ribbon strip -->
  <rect x="16" y="1" width="68" height="4.5" rx="2.2" fill="{fg}"/>

  <!-- Icon -->
  <g transform="translate(18, 18)">
    {project_icon_svg(proj["icon"], fg, bg)}
  </g>

  <!-- Title & Tag -->
  <text x="66" y="34" font-family="{FONT_MONO}" font-size="14.5" font-weight="800" fill="{t["text"]}">{esc(proj["repo"])}</text>
  <rect x="318" y="18" width="80" height="20" rx="10" fill="{bg}"/>
  <text x="358" y="31.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{fg}">{esc(proj["tag"])}</text>

  <!-- Two-line Chinese description -->
  <text x="66" y="54" font-family="{FONT_SANS}" font-size="11.8" font-weight="600" fill="{t["text"]}">{esc(proj["desc1"])}</text>
  <text x="20" y="82" font-family="{FONT_SANS}" font-size="11.5" fill="{t["text_muted"]}">{esc(proj["desc2"])}</text>

  <!-- Footer meta bar -->
  <line x1="18" y1="98" x2="398" y2="98" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="3 3"/>
  <circle cx="26" cy="114" r="4" fill="{fg}"/>
  <text x="36" y="118" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" fill="{t["text_muted"]}">{esc(proj["lang"])}</text>

  <rect x="294" y="103" width="104" height="21" rx="10.5" fill="{t["surface_alt"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="346" y="117" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" fill="{t["accent"]}">{esc(star_label)}  ·  ↗</text>
</svg>'''


# ---------------------------------------------------------------------------
# 9. FOOTER RIBBON (846 x 64)
# ---------------------------------------------------------------------------
def gen_footer(mode: str) -> str:
    t = TOKENS[mode]
    w, h = 846, 64
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sakura Garden Footer">
  <rect x="2" y="4" width="{w-4}" height="{h-8}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <rect x="8" y="10" width="{w-16}" height="{h-20}" rx="12" fill="none" stroke="{t["border_strong"]}" stroke-width="1" stroke-dasharray="4 4" opacity="0.6"/>
  {sakura_blossom(38, 32, 8.5, t["petal_1"], t["gold"], 0.92)}
  {sakura_blossom(64, 32, 6, t["petal_2"], t["accent"], 0.8)}
  {sakura_blossom(w - 64, 32, 6, t["petal_2"], t["accent"], 0.8)}
  {sakura_blossom(w - 38, 32, 8.5, t["petal_1"], t["gold"], 0.92)}
  <text x="{w/2:.1f}" y="29" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["text"]}">感谢路过 Angel-Gril 的樱花小花园 · 愿你的每一次构建都一路绿灯</text>
  <text x="{w/2:.1f}" y="46" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{t["text_muted"]}">SAKURA-CREAM PIXEL JOURNAL · ZERO-503 STATIC LIGHT/DARK SVG SYSTEM</text>
</svg>'''


def main() -> None:
    avatar_rects = build_pixel_avatar_rects(44, 54, cell=3, grid_size=32)
    count = 0
    for mode in ("light", "dark"):
        save_svg(f"hero-{mode}.svg", gen_hero(mode, avatar_rects))
        save_svg(f"widget-cat-{mode}.svg", gen_widget_cat(mode))
        save_svg(f"widget-vinyl-{mode}.svg", gen_widget_vinyl(mode))
        save_svg(f"widget-skills-{mode}.svg", gen_widget_skills(mode))
        save_svg(f"widget-mood-{mode}.svg", gen_widget_mood(mode))
        save_svg(f"widget-tea-{mode}.svg", gen_widget_tea(mode))
        save_svg(f"divider-projects-{mode}.svg", gen_divider(mode, "精选原创仓库 · FEATURED PROJECTS"))
        save_svg(f"divider-live-{mode}.svg", gen_divider(mode, "樱花数据看板 · LIVE TELEMETRY"))
        save_svg(f"divider-snake-{mode}.svg", gen_divider(mode, "樱花贪吃蛇 · CONTRIBUTION GARDEN"))
        for proj in PROJECTS:
            save_svg(f"card-{proj['slug']}-{mode}.svg", gen_project_card(mode, proj))
        save_svg(f"footer-{mode}.svg", gen_footer(mode))
        count += 10 + len(PROJECTS)
    print(f"Successfully generated and XML-validated {count} SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
