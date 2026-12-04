"""
Custom Pixel Bitmap Font & Garmin Connect IQ BMFont (.fnt + .png) generator
for Cat Fishing Club (Garmin Forerunner 165, 3x pixel scale).

Generates:
  - cat_fishing_display (.fnt + .png) : bold 30x45 px tabular clock numerals (0-9, :)
  - cat_fishing_small   (.fnt + .png) : crisp 15x21 px UI font (0-9, A-Z, a-z, punctuation)
  - font_specimen.png                 : visual QA specimen & contrast sheet
  - glyph_map.md                      : glyph metric reference
"""

import os
from pixel_engine import Canvas, draw_debug_label
from palette import PALETTE_DAY

SCALE = 3
CLOCK_SCALE = 4  # 10x15 art-px @ 4x = 40x60 display px (bold, glanceable, fits safely inside 390x390)

# ---------------------------------------------------------------------------
# 1. DISPLAY CLOCK FONT — 10x15 art-px (30x45 display px @ 3x)
#    Chunky chamfered 16-bit retro numerals with tabular fixed advance.
# ---------------------------------------------------------------------------
DISPLAY_GLYPHS = {
    "0": [
        ".########.",
        "##########",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "##########",
        ".########.",
    ],
    "1": [
        "....###...",
        "...####...",
        "..#####...",
        ".######...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        "....###...",
        ".########.",
        ".########.",
    ],
    "2": [
        ".########.",
        "##########",
        "###....###",
        ".......###",
        ".......###",
        "......####",
        "....#####.",
        "..######..",
        ".#####....",
        "####......",
        "###.......",
        "###.......",
        "###.......",
        "##########",
        "##########",
    ],
    "3": [
        ".########.",
        "##########",
        "###....###",
        ".......###",
        ".......###",
        ".......###",
        "...######.",
        "...######.",
        ".......###",
        ".......###",
        ".......###",
        ".......###",
        "###....###",
        "##########",
        ".########.",
    ],
    "4": [
        ".....####.",
        "....#####.",
        "...######.",
        "..#######.",
        ".####.###.",
        "####..###.",
        "###...###.",
        "###...###.",
        "##########",
        "##########",
        "......###.",
        "......###.",
        "......###.",
        "......###.",
        "......###.",
    ],
    "5": [
        "##########",
        "##########",
        "###.......",
        "###.......",
        "###.......",
        "#########.",
        "##########",
        ".......###",
        ".......###",
        ".......###",
        ".......###",
        ".......###",
        "###....###",
        "##########",
        ".########.",
    ],
    "6": [
        ".########.",
        "##########",
        "###....###",
        "###.......",
        "###.......",
        "#########.",
        "##########",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "##########",
        ".########.",
    ],
    "7": [
        "##########",
        "##########",
        "###....###",
        ".......###",
        "......###.",
        ".....###..",
        ".....###..",
        "....###...",
        "....###...",
        "...###....",
        "...###....",
        "...###....",
        "...###....",
        "...###....",
        "...###....",
    ],
    "8": [
        ".########.",
        "##########",
        "###....###",
        "###....###",
        "###....###",
        ".########.",
        ".########.",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "##########",
        ".########.",
    ],
    "9": [
        ".########.",
        "##########",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "###....###",
        "##########",
        ".#########",
        ".......###",
        ".......###",
        ".......###",
        "###....###",
        "##########",
        ".########.",
    ],
    ":": [
        "....",
        "....",
        "....",
        ".##.",
        "####",
        "####",
        ".##.",
        "....",
        "....",
        ".##.",
        "####",
        "####",
        ".##.",
        "....",
        "....",
    ],
    " ": [
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
        "....",
    ],
}

# ---------------------------------------------------------------------------
# 2. SMALL UI FONT — 5x7 art-px (15x21 display px @ 3x)
#    Full PRD §6.7 coverage: 0-9, A-Z, a-z, punctuation.
# ---------------------------------------------------------------------------
SMALL_GLYPHS = {
    "0": [".###.", "#..##", "#.###", "##..#", "#...#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"],
    "3": [".###.", "#...#", "....#", "..##.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "####.", "#...#", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "a": [".....", ".....", ".###.", "....#", ".####", "#...#", ".####"],
    "b": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    "c": [".....", ".....", ".###.", "#....", "#....", "#...#", ".###."],
    "d": ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"],
    "e": [".....", ".....", ".###.", "#...#", "#####", "#....", ".###."],
    "f": ["..##.", ".#...", "####.", ".#...", ".#...", ".#...", ".#..."],
    "g": [".....", ".....", ".####", "#...#", ".####", "....#", ".###."],
    "h": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "i": ["..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."],
    "j": ["...#.", ".....", "..##.", "...#.", "...#.", "#..#.", ".##.."],
    "k": ["#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."],
    "l": [".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "m": [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#...#", "#...#"],
    "n": [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    "p": [".....", ".....", "####.", "#...#", "####.", "#....", "#...."],
    "q": [".....", ".....", ".####", "#...#", ".####", "....#", "....#"],
    "r": [".....", ".....", "#.##.", "##...", "#....", "#....", "#...."],
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
    "t": [".#...", ".#...", "####.", ".#...", ".#...", ".#..#", "..##."],
    "u": [".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####"],
    "v": [".....", ".....", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."],
    "x": [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    "y": [".....", ".....", "#...#", "#...#", ".####", "....#", ".###."],
    "z": [".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"],
    ":": ["..", "..", ".#", "..", "..", ".#", ".."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    "%": ["##..#", "##.#.", "..#..", ".#...", ".#.##", "#..##", "....."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    ".": ["..", "..", "..", "..", "..", "##", "##"],
    ",": ["...", "...", "...", "...", ".##", ".#.", "#.."],
    "!": [".#.", ".#.", ".#.", ".#.", ".#.", "...", ".#."],
    "?": [".###.", "#...#", "....#", "..##.", "..#..", ".....", "..#.."],
    "'": [".#.", ".#.", "...", "...", "...", "...", "..."],
    "(": ["..#", ".#.", "#..", "#..", "#..", ".#.", "..#"],
    ")": ["#..", ".#.", "..#", "..#", "..#", ".#.", "#.."],
    "°": [".##.", "#..#", ".##.", "....", "....", "....", "...."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}


def render_bitmap_text(canvas, text, x, y, glyphs, color="#F5EBD3", scale=1, letter_spacing=1, shadow_color=None):
    """Render pixel text onto a Canvas using our custom bitmap font dictionary."""
    if shadow_color is not None:
        render_bitmap_text(canvas, text, x + scale, y + scale, glyphs, color=shadow_color, scale=scale, letter_spacing=letter_spacing, shadow_color=None)
    cx = x
    for ch in text:
        pat = glyphs.get(ch)
        if pat is None:
            pat = glyphs.get(ch.upper(), glyphs[" "])
        gw = len(pat[0])
        for gy, row in enumerate(pat):
            for gx, bit in enumerate(row):
                if bit == "#":
                    canvas.fill_rect(cx + gx * scale, y + gy * scale, scale, scale, color)
        cx += (gw + letter_spacing) * scale
    return cx - x


def measure_bitmap_text(text, glyphs, scale=1, letter_spacing=1):
    if not text:
        return 0
    total = 0
    for i, ch in enumerate(text):
        pat = glyphs.get(ch) or glyphs.get(ch.upper(), glyphs[" "])
        total += len(pat[0]) * scale
        if i < len(text) - 1:
            total += letter_spacing * scale
    return total


def export_bmfont(name, glyphs, out_dirs, scale=SCALE, letter_spacing=1, line_pad=1):
    """Export Garmin Connect IQ compatible BMFont (.fnt + .png white-on-transparent atlas)."""
    # Compute atlas layout (grid packing with 2px padding between glyphs)
    pad = 2
    max_h_1x = max(len(g) for g in glyphs.values())
    line_h = (max_h_1x + line_pad) * scale
    base_h = max_h_1x * scale

    atlas_w = 256 if len(glyphs) <= 20 else 512
    cx, cy = pad, pad
    row_h = max_h_1x * scale
    placements = []

    for ch, pat in glyphs.items():
        gw = len(pat[0]) * scale
        gh = len(pat) * scale
        if cx + gw + pad > atlas_w:
            cx = pad
            cy += row_h + pad
        placements.append((ch, pat, cx, cy, gw, gh))
        cx += gw + pad

    atlas_h = cy + row_h + pad
    # Round up to neat height
    atlas = Canvas(atlas_w, atlas_h)
    char_lines = []

    for ch, pat, px, py, gw, gh in placements:
        for gy, row in enumerate(pat):
            for gx, bit in enumerate(row):
                if bit == "#":
                    atlas.fill_rect(px + gx * scale, py + gy * scale, scale, scale, "#FFFFFF")
        xadv = gw + letter_spacing * scale
        char_lines.append(
            f"char id={ord(ch):<4d} x={px:<4d} y={py:<4d} width={gw:<4d} height={gh:<4d} "
            f"xoffset=0    yoffset=0    xadvance={xadv:<4d} page=0  chnl=15"
        )

    png_filename = f"{name}.png"
    fnt_lines = [
        f'info face="{name}" size={base_h} bold=0 italic=0 charset="" unicode=1 stretchH=100 smooth=0 aa=0 padding=0,0,0,0 spacing=1,1 outline=0',
        f"common lineHeight={line_h} base={base_h} scaleW={atlas_w} scaleH={atlas_h} pages=1 packed=0 alphaChnl=1 redChnl=0 greenChnl=0 blueChnl=0",
        f'page id=0 file="{png_filename}"',
        f"chars count={len(char_lines)}",
        *char_lines,
        "kernings count=0",
    ]
    fnt_text = "\n".join(fnt_lines) + "\n"

    saved_paths = []
    for d in out_dirs:
        os.makedirs(d, exist_ok=True)
        p_png = os.path.join(d, png_filename)
        p_fnt = os.path.join(d, f"{name}.fnt")
        atlas.save_png(p_png)
        with open(p_fnt, "w", encoding="utf-8") as f:
            f.write(fnt_text)
        saved_paths.append((p_fnt, p_png))
    return saved_paths, atlas_w, atlas_h, line_h


def build_fonts_and_specimen(root_dir):
    typo_dir = os.path.join(root_dir, "assets", "typography")
    res_font_dir = os.path.join(root_dir, "resources", "fonts")
    os.makedirs(typo_dir, exist_ok=True)

    _, dw, dh, dlh = export_bmfont("cat_fishing_display", DISPLAY_GLYPHS, [typo_dir, res_font_dir], scale=CLOCK_SCALE, letter_spacing=1, line_pad=1)
    _, sw, sh, slh = export_bmfont("cat_fishing_small", SMALL_GLYPHS, [typo_dir, res_font_dir], scale=SCALE, letter_spacing=1, line_pad=1)

    # Render font_specimen.png
    spec = Canvas(820, 640, fill="#101826")
    draw_debug_label(spec, "CAT FISHING CLUB - PIXEL TYPOGRAPHY SPECIMEN (CLOCK 4X / UI 3X)", 20, 16, "#F5EBD3", scale=2)

    # Display Clock section
    draw_debug_label(spec, "1. CAT_FISHING_DISPLAY (40X60 PX TABULAR CLOCK NUMERALS)", 20, 46, "#B9D0E8", scale=2)
    spec.fill_rect(20, 66, 780, 88, PALETTE_DAY["pine_shadow"])
    spec.draw_rect_outline(20, 66, 780, 88, "#2E5A42")
    render_bitmap_text(spec, "0123456789:", 34, 80, DISPLAY_GLYPHS, color=PALETTE_DAY["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=PALETTE_DAY["ink_dark"])
    # Live time mockup pill
    spec.fill_rect(544, 74, 244, 72, PALETTE_DAY["forest_green"])
    render_bitmap_text(spec, "10:42", 570, 80, DISPLAY_GLYPHS, color=PALETTE_DAY["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=PALETTE_DAY["ink_dark"])

    # Small UI Font section
    draw_debug_label(spec, "2. CAT_FISHING_SMALL (15X21 PX DATE & METRICS FONT)", 20, 172, "#B9D0E8", scale=2)
    spec.fill_rect(20, 192, 780, 210, "#17263D")
    spec.draw_rect_outline(20, 192, 780, 210, "#2F4E75")
    render_bitmap_text(spec, "ABCDEFGHIJKLM", 34, 208, SMALL_GLYPHS, color=PALETTE_DAY["text_primary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "NOPQRSTUVWXYZ", 34, 238, SMALL_GLYPHS, color=PALETTE_DAY["text_primary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "abcdefghijklm", 34, 270, SMALL_GLYPHS, color=PALETTE_DAY["text_secondary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "nopqrstuvwxyz", 34, 300, SMALL_GLYPHS, color=PALETTE_DAY["text_secondary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "0123456789 :/%+-.,!?()", 34, 332, SMALL_GLYPHS, color=PALETTE_DAY["gold_star"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "JUM 04 DES  8,420  85%  68", 34, 366, SMALL_GLYPHS, color=PALETTE_DAY["text_primary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])

    # Contrast test cards
    draw_debug_label(spec, "3. FR165 AMOLED CONTRAST & READABILITY CHECK", 20, 422, "#B9D0E8", scale=2)

    # Card A: Forest canopy
    spec.fill_rect(20, 442, 248, 176, PALETTE_DAY["pine_shadow"])
    spec.draw_rect_outline(20, 442, 248, 176, "#315B43")
    render_bitmap_text(spec, "JUM 04 DES", 62, 456, SMALL_GLYPHS, color=PALETTE_DAY["text_primary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "10:42", 48, 492, DISPLAY_GLYPHS, color=PALETTE_DAY["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=PALETTE_DAY["ink_dark"])
    draw_debug_label(spec, "CLOCK 60PX + FULL DATE", 68, 592, "#B9D0E8", scale=1)

    # Card B: Deep Lake
    spec.fill_rect(286, 442, 248, 176, PALETTE_DAY["water_deep"])
    spec.draw_rect_outline(286, 442, 248, 176, "#568BD5")
    render_bitmap_text(spec, "8,420", 336, 472, SMALL_GLYPHS, color=PALETTE_DAY["text_primary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    render_bitmap_text(spec, "85%  68", 336, 512, SMALL_GLYPHS, color=PALETTE_DAY["text_secondary"], scale=SCALE, shadow_color=PALETTE_DAY["ink_dark"])
    draw_debug_label(spec, "METRICS ON DEEP LAKE", 332, 592, "#B9D0E8", scale=1)

    # Card C: AMOLED AOD
    spec.fill_rect(552, 442, 248, 176, "#000000")
    spec.draw_rect_outline(552, 442, 248, 176, "#2C3B54")
    render_bitmap_text(spec, "JUM 04 DES", 594, 456, SMALL_GLYPHS, color="#5C708A", scale=SCALE)
    render_bitmap_text(spec, "10:42", 580, 492, DISPLAY_GLYPHS, color="#8FA6C4", scale=CLOCK_SCALE, letter_spacing=1)
    draw_debug_label(spec, "AMOLED AOD LOW-POWER", 596, 592, "#5C708A", scale=1)

    spec_path = os.path.join(typo_dir, "font_specimen.png")
    spec.save_png(spec_path)

    # Write glyph_map.md
    md = [
        "# Pixel Typography & Garmin BMFont Spec — Cat Fishing Club",
        "",
        "Kedua font diekspor langsung dalam format **AngelCode BMFont (`.fnt` + `.png`)** yang dikompilasi secara native oleh Garmin Connect IQ `monkeyc` untuk Forerunner 165 (`390 × 390`).",
        "",
        "## 1. `cat_fishing_display` (Clock Numerals)",
        f"- **Atlas:** `cat_fishing_display.png` (`{dw} × {dh} px`, white-on-transparent untuk pewarnaan dinamis `dc.setColor`)",
        f"- **Line Height:** `{dlh} px` (glyph angka `40 × 60 px` @ 4×, tabular fixed advance `44 px`, colon `20 px`, total `10:42` = `192 px`)",
        f"- **Glyphs ({len(DISPLAY_GLYPHS)}):** `0 1 2 3 4 5 6 7 8 9 :` + spasi",
        "- **Drop Shadow Runtime:** Gambar teks dua kali — `(x+3, y+3)` dengan warna `#152238`, lalu `(x, y)` dengan warna `#F5EBD3`.",
        "",
        "## 2. `cat_fishing_small` (Date & Metrics)",
        f"- **Atlas:** `cat_fishing_small.png` (`{sw} × {sh} px`, white-on-transparent)",
        f"- **Line Height:** `{slh} px` (glyph `15 × 21 px` @ 3×, letter spacing `3 px`)",
        f"- **Glyphs ({len(SMALL_GLYPHS)}):** `0–9`, `A–Z`, `a–z`, `: / % + - . , ! ? ' ( ) °` + spasi",
        "",
        "## Contoh Deklarasi `resources/fonts/fonts.xml`",
        "```xml",
        "<fonts>",
        '    <font id="FontClock" filename="cat_fishing_display.fnt" filter="0123456789: " />',
        '    <font id="FontSmall" filename="cat_fishing_small.fnt" />',
        "</fonts>",
        "```",
        "",
        "Lihat `assets/typography/font_specimen.png` untuk pratinjau lengkap.",
    ]
    with open(os.path.join(typo_dir, "glyph_map.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    return spec_path


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sp = build_fonts_and_specimen(root)
    print("Generated fonts & specimen:", sp)
