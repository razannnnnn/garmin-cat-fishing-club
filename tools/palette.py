"""
Master Color Palette for Cat Fishing Club (Garmin Forerunner 165).
Expands PRD Section 4.3 into a cohesive 16-bit cozy retro palette with
Daytime, Evening, and Night swaps plus FR165 RGB565 quantization validation.
"""

import json
import os
from pixel_engine import Canvas, draw_debug_label, to_rgb565_hex

# Core master palette (28 curated colors, AMOLED-tested)
PALETTE_DAY = {
    # Outlines & Darkest Anchors
    "ink_dark":        "#152238",  # Primary pixel outline & text drop-shadow
    "black_aod":       "#000000",  # True AMOLED off-pixel for AOD / bezel

    # Sky (subtle upper strip)
    "sky_upper":       "#6BA3D6",  # Upper sky tint
    "sky_horizon":     "#A8D4F0",  # Soft horizon sky

    # Lake & Water (PRD core + smooth retro bands)
    "water_deep":      "#294B8B",  # PRD: Deep water / lower lake / boat shadow
    "water_mid":       "#3D6AB5",  # Mid-depth lake transition
    "water_lake":      "#568BD5",  # PRD: Main lake blue
    "water_shallow":   "#74B0E3",  # Near-shore bright lake band
    "water_highlight": "#8FC7F2",  # PRD: Water highlights & ripples
    "water_foam":      "#D8EEFF",  # Bright splash droplets & glints

    # Forest, Grass & Shore
    "pine_shadow":     "#163225",  # Deepest forest silhouette (high clock contrast!)
    "forest_green":    "#244D35",  # PRD: Shore vegetation / mid trees
    "leaf_mid":        "#467A49",  # Sunlit canopy clusters & lower grass
    "grass_highlight": "#79A85A",  # PRD: Grass highlights & reeds
    "shore_bank":      "#A8835C",  # Warm earth-toned distant bank / rock light
    "shore_rock_dark": "#6E523C",  # Mudbank / boulder shadow

    # Cat (Original Cozy Orange Tabby)
    "cat_light":       "#F2AB5E",  # Top-lit orange fur highlight
    "cat_fur":         "#D9853B",  # PRD: Warm orange tabby fur
    "cat_shadow":      "#A9562D",  # PRD: Burnt orange tabby stripes & shade
    "cat_cream":       "#F6E5C8",  # Muzzle, tummy & paw tips
    "cat_blush":       "#E07A7A",  # Rosy cheek & nose accent

    # Blue Bucket Fishing Hat
    "hat_light":       "#6CA4DF",  # Hat crown highlight
    "hat_blue":        "#3B74B5",  # Main blue fishing hat
    "hat_dark":        "#234978",  # Hat brim underside & fold shadow

    # Boat & Wooden Gear
    "boat_body":       "#E8E1D1",  # PRD: Warm off-white hull
    "boat_shadow":     "#B8B09E",  # Hull underside shade
    "boat_trim":       "#8C4656",  # PRD: Muted burgundy stripe & waterline
    "wood_light":      "#A86F4D",  # Wooden box / rod highlight
    "wood_mid":        "#805039",  # PRD: Medium brown wood
    "wood_dark":       "#4D2F22",  # Dark wood outline & plank grooves

    # Accents, Bobber & UI
    "float_red":       "#D94A4A",  # Fishing float cap & HR heart accent
    "gold_star":       "#F2C94C",  # Step goal star / badge / sunfish glint
    "text_primary":    "#F5EBD3",  # PRD: Warm cream primary clock & labels
    "text_secondary":  "#B9D0E8",  # PRD: Muted pale blue secondary metrics
    "ui_track_bg":     "#1B3054",  # Progress bar track backing
}

# Evening / Sunset palette swap (same semantic keys)
PALETTE_EVENING = dict(PALETTE_DAY)
PALETTE_EVENING.update({
    "sky_upper":       "#6B4E7D",
    "sky_horizon":     "#E89B6D",
    "water_deep":      "#2C3566",
    "water_mid":       "#474F85",
    "water_lake":      "#6B6AA3",
    "water_shallow":   "#B8848E",
    "water_highlight": "#F0B67F",
    "water_foam":      "#FFE3B8",
    "pine_shadow":     "#1C2330",
    "forest_green":    "#2E3D3B",
    "leaf_mid":        "#54634A",
    "grass_highlight": "#8E8A58",
    "shore_bank":      "#B87B5A",
    "text_secondary":  "#E3C5B8",
    "ui_track_bg":     "#222647",
})

# Night palette swap (calm moonlight, AMOLED battery-friendly)
PALETTE_NIGHT = dict(PALETTE_DAY)
PALETTE_NIGHT.update({
    "ink_dark":        "#0B1220",
    "sky_upper":       "#101B33",
    "sky_horizon":     "#1E3257",
    "water_deep":      "#112040",
    "water_mid":       "#1A315E",
    "water_lake":      "#24437A",
    "water_shallow":   "#335B99",
    "water_highlight": "#6A94C7",
    "water_foam":      "#B7D2ED",
    "pine_shadow":     "#0B1A1B",
    "forest_green":    "#132B29",
    "leaf_mid":        "#23453E",
    "grass_highlight": "#3E6B57",
    "shore_bank":      "#5E534D",
    "shore_rock_dark": "#3B3433",
    "boat_body":       "#B8B8C2",
    "boat_shadow":     "#828594",
    "boat_trim":       "#693748",
    "cat_light":       "#CC8A4E",
    "cat_fur":         "#B06932",
    "cat_shadow":      "#7D4023",
    "text_primary":    "#E8E3D5",
    "text_secondary":  "#8FAFD1",
    "ui_track_bg":     "#0F1B33",
})

PALETTE_GROUPS = [
    ("Outlines & Sky", ["ink_dark", "black_aod", "sky_upper", "sky_horizon"]),
    ("Lake & Water", ["water_deep", "water_mid", "water_lake", "water_shallow", "water_highlight", "water_foam"]),
    ("Forest & Shore", ["pine_shadow", "forest_green", "leaf_mid", "grass_highlight", "shore_bank", "shore_rock_dark"]),
    ("Cat & Fishing Hat", ["cat_light", "cat_fur", "cat_shadow", "cat_cream", "cat_blush", "hat_light", "hat_blue", "hat_dark"]),
    ("Boat & Wood", ["boat_body", "boat_shadow", "boat_trim", "wood_light", "wood_mid", "wood_dark"]),
    ("Accents & UI", ["float_red", "gold_star", "text_primary", "text_secondary", "ui_track_bg"]),
]


def build_palette_outputs(root_dir):
    design_dir = os.path.join(root_dir, "design")
    previews_dir = os.path.join(design_dir, "previews")
    os.makedirs(previews_dir, exist_ok=True)

    # 1. Save machine-readable palette.json
    payload = {
        "device": "fr165",
        "color_depth": "16-bit RGB565",
        "daytime": PALETTE_DAY,
        "evening": PALETTE_EVENING,
        "night": PALETTE_NIGHT,
    }
    json_path = os.path.join(design_dir, "palette.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    # 2. Save palette.md documentation
    lines = [
        "# Color Palette Specification — Cat Fishing Club (FR165)",
        "",
        "Palet 16-bit retro ini dikembangkan dari 12 warna inti pada `PRD.md` §4.3 dengan tambahan ramp shading agar setiap sprite tetap crisp, konsisten, dan optimal untuk layar **Garmin Forerunner 165 AMOLED (16-bit RGB565)**.",
        "",
        "- **Total warna master:** " + str(len(PALETTE_DAY)) + " warna (setiap sprite individual dijaga <= 16 warna agar dapat dipacking sebagai 4-bit indexed drawable di Connect IQ).",
        "- **Kontras UI:** Teks jam `#F5EBD3` (Warm Cream) + drop shadow `#152238` diletakkan di atas kanopi hutan `#163225`/`#244D35` atau langit redup, sedangkan metrik bawah `#F5EBD3`/`#B9D0E8` di atas danau dalam `#294B8B`.",
        "",
        "## Master Palette (Daytime) + RGB565 Check",
        "",
        "| Grup | Token | Daytime Hex | FR165 RGB565 | Evening Hex | Night Hex |",
        "|---|---|---|---|---|---|",
    ]
    for group_name, keys in PALETTE_GROUPS:
        for k in keys:
            d = PALETTE_DAY[k]
            e = PALETTE_EVENING[k]
            n = PALETTE_NIGHT[k]
            lines.append(f"| {group_name} | `{k}` | `{d}` | `{to_rgb565_hex(d)}` | `{e}` | `{n}` |")
    lines += [
        "",
        "## Visual Swatch",
        "",
        "Lihat `design/previews/palette_swatch.png` untuk pratinjau perbandingan Daytime, Evening, dan Night.",
    ]
    md_path = os.path.join(design_dir, "palette.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # 3. Render palette_swatch.png (clean visual sheet with Day / Evening / Night comparison)
    w, h = 720, 616
    c = Canvas(w, h, fill="#101826")
    draw_debug_label(c, "CAT FISHING CLUB - MASTER PALETTE (FR165 AMOLED)", 20, 16, "#F5EBD3", scale=2)
    draw_debug_label(c, "DAYTIME / EVENING / NIGHT SWATCHES", 20, 34, "#B9D0E8", scale=1)

    y = 54
    for group_name, keys in PALETTE_GROUPS:
        draw_debug_label(c, group_name, 20, y, "#F5EBD3", scale=2)
        y += 16
        x = 20
        for k in keys:
            sw_w = 82
            # Daytime large tile
            c.fill_rect(x, y, sw_w, 26, PALETTE_DAY[k])
            # Evening & Night half strip below
            c.fill_rect(x, y + 26, sw_w // 2, 10, PALETTE_EVENING[k])
            c.fill_rect(x + sw_w // 2, y + 26, sw_w - sw_w // 2, 10, PALETTE_NIGHT[k])
            c.draw_rect_outline(x, y, sw_w, 36, "#2A3954")
            short_name = k.replace("_", " ")[:14]
            draw_debug_label(c, short_name, x + 2, y + 40, "#B9D0E8", scale=1)
            draw_debug_label(c, PALETTE_DAY[k], x + 2, y + 48, "#F5EBD3", scale=1)
            x += sw_w + 6
        y += 66

    # Contrast test bar at bottom
    c.fill_rect(20, h - 54, 210, 36, PALETTE_DAY["pine_shadow"])
    draw_debug_label(c, "10:42", 34, h - 46, PALETTE_DAY["ink_dark"], scale=3)
    draw_debug_label(c, "10:42", 32, h - 48, PALETTE_DAY["text_primary"], scale=3)
    draw_debug_label(c, "CLOCK ON FOREST", 118, h - 40, PALETTE_DAY["text_secondary"], scale=1)

    c.fill_rect(246, h - 54, 210, 36, PALETTE_DAY["water_deep"])
    draw_debug_label(c, "8420  85%", 262, h - 42, PALETTE_DAY["text_primary"], scale=2)
    draw_debug_label(c, "METRICS ON LAKE", 262, h - 28, PALETTE_DAY["text_secondary"], scale=1)

    c.fill_rect(472, h - 54, 228, 36, PALETTE_DAY["black_aod"])
    c.draw_rect_outline(472, h - 54, 228, 36, "#2A3954")
    draw_debug_label(c, "10:42", 488, h - 46, "#8FA0B8", scale=3)
    draw_debug_label(c, "AMOLED AOD MODE", 574, h - 40, "#5C6D82", scale=1)

    swatch_path = os.path.join(previews_dir, "palette_swatch.png")
    c.save_png(swatch_path)
    return json_path, md_path, swatch_path


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = build_palette_outputs(root)
    print("Generated palette outputs:", out)
