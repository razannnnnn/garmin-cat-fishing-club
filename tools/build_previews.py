"""
Renders full 390x390 circular Garmin Forerunner 165 watch face previews:
  - Layout A (Full Fishing Scene)
  - Layout B (Scene with Top Time — Primary Recommended)
  - Layout C (Minimal Fishing Scene)
  - AMOLED AOD (Always-On Display Low-Power)
  - Time-of-day palette variants (Daytime, Evening, Night)
  - Side-by-side showcase gallery + design/asset_manifest.md
"""

import os
from pixel_engine import Canvas, draw_debug_label
from palette import PALETTE_DAY, PALETTE_EVENING, PALETTE_NIGHT
from build_sprites import (
    SCALE,
    build_character_sprites,
    build_fishing_object_sprites,
    build_background_layers,
    build_environment_sprites,
    export_all_sprites,
)
from build_fonts import CLOCK_SCALE, DISPLAY_GLYPHS, SMALL_GLYPHS, render_bitmap_text, measure_bitmap_text
from build_icons import build_ui_icons, build_progress_bar_assets, export_all_icons_and_bars


def _draw_watch_bezel(canvas_390, show_safe_guide=False):
    """Apply FR165 390x390 circular mask + subtle physical watch bezel ring."""
    canvas_390.apply_circle_mask(195, 195, 194, outside_color="#000000")
    canvas_390.draw_circle_outline(195, 195, 194, "#242C3A")
    if show_safe_guide:
        canvas_390.draw_circle_outline(195, 195, 168, "#F2C94C", dashed=True)


def _draw_progress_bar(canvas_390, bars, x, y, ratio=0.72):
    track = bars["step_goal_track"].scale(SCALE)
    if ratio >= 1.0:
        comp = bars["step_goal_complete"].scale(SCALE)
        canvas_390.blit(comp, x, y)
        return track.w
    canvas_390.blit(track, x, y)
    fill = bars["step_goal_fill"].scale(SCALE)
    inner_w = int(48 * max(0.0, min(1.0, ratio))) * SCALE
    for fx in range(0, inner_w, fill.w):
        rem = min(fill.w, inner_w - fx)
        canvas_390.blit(fill.crop(0, 0, rem, fill.h), x + 2 * SCALE + fx, y + 2 * SCALE)
    return track.w


def _compose_scene_1x(pal, layout="B", pose="cat_fishing", show_fish=False):
    """Compose the 130x130 art-px scene layer before scaling 3x to 390x390."""
    bg = build_background_layers(pal)
    chars = build_character_sprites(pal)
    objs = build_fishing_object_sprites(pal)
    env = build_environment_sprites(pal)

    c = Canvas(130, 130, fill=pal["water_deep"])

    if layout == "B":
        # Layout B (Recommended): Rich forest top backing for crisp clock + centered lake scene
        c.blit(bg["background_sky"], 0, 0)
        c.blit(env["cloud_pixel"], 16, 4)
        c.blit(env["cloud_pixel"], 92, 6)
        c.blit(bg["background_forest"], 0, 12)
        c.blit(bg["background_shoreline"], 0, 38)
        c.blit(bg["background_lake"], 0, 54)
        # Environmental accents
        c.blit(env["floating_leaf"], 14, 72)
        c.blit(env["water_ripple_small"], 104, 66)
        c.blit(env["shore_rock"], 102, 46)
        # Hero boat & cat
        bx, by = 22, 62
        c.blit(bg["foreground_water_ripples"], bx - 3, by + 14)
        c.blit(objs["wooden_box"], bx + 10, by - 1)
        c.blit(chars[pose], bx + 20, by - 13)
        c.blit(objs["fishing_boat"], bx, by)
        c.blit(objs["fishing_rod"], bx + 38, by - 21)
        c.blit(objs["fishing_line"], bx + 58, by - 20)
        c.blit(objs["fishing_float"], bx + 67, by + 14)
        if show_fish:
            c.blit(objs["water_splash"], bx + 66, by + 6)
            c.blit(objs["small_fish"], bx + 78, by + 3)

    elif layout == "A":
        # Layout A (Full Scene): Higher open sky & deeper lush lake panorama
        c.blit(bg["background_sky"], 0, 0)
        c.blit(env["cloud_pixel"], 18, 8)
        c.blit(env["cloud_pixel"], 88, 12)
        c.blit(bg["background_forest"], 0, 22)
        c.blit(bg["background_shoreline"], 0, 48)
        c.blit(bg["background_lake"], 0, 64)
        c.blit(env["shore_rock"], 104, 56)
        c.blit(env["floating_leaf"], 12, 82)
        bx, by = 20, 72
        c.blit(bg["foreground_water_ripples"], bx - 3, by + 14)
        c.blit(objs["wooden_box"], bx + 10, by - 1)
        c.blit(chars[pose], bx + 20, by - 13)
        c.blit(objs["fishing_boat"], bx, by)
        c.blit(objs["fishing_rod"], bx + 38, by - 21)
        c.blit(objs["fishing_line"], bx + 58, by - 20)
        c.blit(objs["fishing_float"], bx + 67, by + 14)

    elif layout == "C":
        # Layout C (Minimal): Calm open sky + distant thin treeline + serene boat below
        c.fill_rect(0, 0, 130, 56, pal["sky_upper"])
        c.blit(bg["background_sky"], 0, 22)
        c.blit(env["cloud_pixel"], 14, 16)
        c.blit(env["cloud_pixel"], 94, 24)
        c.blit(bg["background_shoreline"], 0, 46)
        c.blit(bg["background_lake"], 0, 62)
        bx, by = 24, 70
        c.blit(bg["foreground_water_ripples"], bx - 3, by + 14)
        c.blit(objs["wooden_box"], bx + 10, by - 1)
        c.blit(chars[pose], bx + 20, by - 13)
        c.blit(objs["fishing_boat"], bx, by)
        c.blit(objs["fishing_rod"], bx + 38, by - 21)
        c.blit(objs["fishing_line"], bx + 58, by - 20)
        c.blit(objs["fishing_float"], bx + 67, by + 14)

    return c


def render_layout_preview(layout="B", pal=None, time_str="10:42", date_str="JUM 04 DES",
                          steps_str="8,420", bat_str="85%", hr_str="68", goal_ratio=0.76,
                          pose="cat_fishing", show_fish=False, show_safe_guide=False):
    p = pal or PALETTE_DAY
    icons = build_ui_icons(p)
    bars = build_progress_bar_assets(p)

    scene_1x = _compose_scene_1x(p, layout=layout, pose=pose, show_fish=show_fish)
    c = scene_1x.scale(SCALE)  # 390 x 390 FR165 native!

    if layout == "B":
        # Full Date (Hari + Tanggal + Bulan) centered at y=34 — warm cream for crisp sky contrast
        dw = measure_bitmap_text(date_str, SMALL_GLYPHS, scale=SCALE)
        render_bitmap_text(c, date_str, (390 - dw) // 2, 34, SMALL_GLYPHS,
                           color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
        # Bold 40x60 px Clock (y=60..120, width 192 px — clear above rod tip & safely inside circle)
        tw = measure_bitmap_text(time_str, DISPLAY_GLYPHS, scale=CLOCK_SCALE, letter_spacing=1)
        render_bitmap_text(c, time_str, (390 - tw) // 2, 60, DISPLAY_GLYPHS,
                           color=p["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=p["ink_dark"])
        # Modular step-goal progress bar (y=276 — comfortably inside r=168 safe zone)
        bar_w = _draw_progress_bar(c, bars, (390 - 156) // 2, 276, ratio=goal_ratio)
        if goal_ratio >= 1.0:
            c.blit(bars["goal_star"].scale(SCALE), (390 + bar_w) // 2 + 6, 273)

        # Bottom Row 1: Steps (left) & Battery (right) at y=304
        # Enforced spacing: 6 px (2 art-px) after steps shoe, 9 px (3 art-px) after battery icon
        ic_steps = icons["icon_steps"].scale(SCALE)
        ic_bat = icons["icon_battery"].scale(SCALE)
        c.blit(ic_steps, 74, 304)
        render_bitmap_text(c, steps_str, 74 + ic_steps.w + 6, 306, SMALL_GLYPHS,
                           color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
        c.blit(ic_bat, 224, 304)
        render_bitmap_text(c, bat_str, 224 + ic_bat.w + 9, 306, SMALL_GLYPHS,
                           color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

        # Bottom Row 2: Optional Heart Rate centered at y=332 (9 px icon-to-text gap)
        ic_hr = icons["icon_heart_rate"].scale(SCALE)
        hr_w = measure_bitmap_text(hr_str, SMALL_GLYPHS, scale=SCALE)
        total_hr = ic_hr.w + 9 + hr_w
        hx = (390 - total_hr) // 2
        c.blit(ic_hr, hx, 331)
        render_bitmap_text(c, hr_str, hx + ic_hr.w + 9, 333, SMALL_GLYPHS,
                           color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

    elif layout == "A":
        # Bold 40x60 px Clock higher up (y=46..106)
        tw = measure_bitmap_text(time_str, DISPLAY_GLYPHS, scale=CLOCK_SCALE, letter_spacing=1)
        render_bitmap_text(c, time_str, (390 - tw) // 2, 46, DISPLAY_GLYPHS,
                           color=p["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=p["ink_dark"])
        # Full Date directly beneath clock over forest canopy (y=112..133)
        dw = measure_bitmap_text(date_str, SMALL_GLYPHS, scale=SCALE)
        render_bitmap_text(c, date_str, (390 - dw) // 2, 112, SMALL_GLYPHS,
                           color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])
        # Compact bottom metrics strip (y=320) with consistent 6-9 px icon-to-value gap
        ic_steps = icons["icon_steps"].scale(SCALE)
        ic_bat = icons["icon_battery"].scale(SCALE)
        c.blit(ic_steps, 78, 318)
        render_bitmap_text(c, steps_str, 78 + ic_steps.w + 6, 320, SMALL_GLYPHS,
                           color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
        c.blit(ic_bat, 224, 318)
        render_bitmap_text(c, bat_str, 224 + ic_bat.w + 9, 320, SMALL_GLYPHS,
                           color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

    elif layout == "C":
        # Minimal spacious top full date & bold 40x60 px clock
        dw = measure_bitmap_text(date_str, SMALL_GLYPHS, scale=SCALE)
        render_bitmap_text(c, date_str, (390 - dw) // 2, 42, SMALL_GLYPHS,
                           color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
        tw = measure_bitmap_text(time_str, DISPLAY_GLYPHS, scale=CLOCK_SCALE, letter_spacing=1)
        render_bitmap_text(c, time_str, (390 - tw) // 2, 68, DISPLAY_GLYPHS,
                           color=p["text_primary"], scale=CLOCK_SCALE, letter_spacing=1, shadow_color=p["ink_dark"])
        # Minimal single-line bottom metrics with consistent 6-9 px icon-to-value gap
        ic_steps = icons["icon_steps"].scale(SCALE)
        ic_bat = icons["icon_battery"].scale(SCALE)
        c.blit(ic_steps, 80, 312)
        render_bitmap_text(c, steps_str, 80 + ic_steps.w + 6, 314, SMALL_GLYPHS,
                           color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
        c.blit(ic_bat, 224, 312)
        render_bitmap_text(c, bat_str, 224 + ic_bat.w + 9, 314, SMALL_GLYPHS,
                           color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

    _draw_watch_bezel(c, show_safe_guide=show_safe_guide)
    return c


def render_aod_preview(time_str="10:42", date_str="JUM 04 DES"):
    """AMOLED Always-On Display (AOD) low-power state (< 10% lit pixels, pure #000000)."""
    c = Canvas(390, 390, fill="#000000")
    dw = measure_bitmap_text(date_str, SMALL_GLYPHS, scale=SCALE)
    render_bitmap_text(c, date_str, (390 - dw) // 2, 108, SMALL_GLYPHS, color="#566B85", scale=SCALE)
    tw = measure_bitmap_text(time_str, DISPLAY_GLYPHS, scale=CLOCK_SCALE, letter_spacing=1)
    render_bitmap_text(c, time_str, (390 - tw) // 2, 142, DISPLAY_GLYPHS, color="#8DA5C4", scale=CLOCK_SCALE, letter_spacing=1)

    # Subtle minimal pixel bobber accent below clock (keeps lit pixel ratio well under 10%)
    bobber_mini = Canvas(10, 7)
    bobber_mini.draw_grid([
        "....r.....",
        "...rrr....",
        "..rrrrr...",
        "..WWWWW...",
        ".i.....i..",
        "...iii....",
        "..........",
    ], {"r": "#8F3D3D", "W": "#7E8B99", "i": "#3E5875"})
    b3 = bobber_mini.scale(SCALE)
    c.blit(b3, (390 - b3.w) // 2, 228)

    _draw_watch_bezel(c, show_safe_guide=False)
    return c


def build_all_previews_and_manifest(root_dir):
    previews_dir = os.path.join(root_dir, "design", "previews")
    os.makedirs(previews_dir, exist_ok=True)

    # Individual 390x390 circular previews
    la = render_layout_preview("A", PALETTE_DAY)
    lb = render_layout_preview("B", PALETTE_DAY)
    lb_guide = render_layout_preview("B", PALETTE_DAY, show_safe_guide=True)
    lc = render_layout_preview("C", PALETTE_DAY)
    laod = render_aod_preview()

    # Palette & celebration showcase previews (ID & EN date samples)
    lb_eve = render_layout_preview("B", PALETTE_EVENING, time_str="18:15", date_str="FRI 04 DEC", steps_str="9,640", bat_str="62%", hr_str="72", goal_ratio=0.96, show_fish=True)
    lb_night = render_layout_preview("B", PALETTE_NIGHT, time_str="22:30", date_str="JUM 04 DES", steps_str="10,240", bat_str="54%", hr_str="58", goal_ratio=1.0, pose="cat_sleeping")

    la.save_png(os.path.join(previews_dir, "layout_a_full_scene.png"))
    lb.save_png(os.path.join(previews_dir, "layout_b_top_time.png"))
    lb_guide.save_png(os.path.join(previews_dir, "layout_b_safe_zone.png"))
    lc.save_png(os.path.join(previews_dir, "layout_c_minimal.png"))
    laod.save_png(os.path.join(previews_dir, "layout_aod_lowpower.png"))
    lb_eve.save_png(os.path.join(previews_dir, "theme_evening_splash.png"))
    lb_night.save_png(os.path.join(previews_dir, "theme_night_sleep.png"))

    # Combined 2x2 Layout Comparison Gallery (A, B, C, AOD)
    gal = Canvas(840, 880, fill="#0D131F")
    draw_debug_label(gal, "CAT FISHING CLUB - FR165 390X390 LAYOUT CONCEPTS", 24, 16, "#F5EBD3", scale=2)
    tiles = [
        (la,       "LAYOUT A: FULL SCENE",           20,  52),
        (lb,       "LAYOUT B: TOP TIME (PRIMARY)",  430,  52),
        (lc,       "LAYOUT C: MINIMAL SCENE",        20, 466),
        (laod,     "AMOLED AOD (LOW-POWER)",        430, 466),
    ]
    for img, caption, x, y in tiles:
        gal.blit(img, x, y)
        draw_debug_label(gal, caption, x + 10, y + 394, "#B9D0E8", scale=1)
    gal_path = os.path.join(previews_dir, "layouts_comparison.png")
    gal.save_png(gal_path)

    # Combined 3-Theme Strip (Day / Evening+Splash / Night+Sleep)
    themes = Canvas(1230, 456, fill="#0D131F")
    draw_debug_label(themes, "CAT FISHING CLUB - DAYTIME / EVENING (SPLASH) / NIGHT (SLEEP) ON FR165", 24, 16, "#F5EBD3", scale=2)
    for img, cap, x in [
        (lb,       "DAYTIME - FISHING IDLE",        20),
        (lb_eve,   "EVENING - FISH SPLASH BURST",  420),
        (lb_night, "NIGHT - SLEEPING + 100% GOAL", 820),
    ]:
        themes.blit(img, x, 46)
        draw_debug_label(themes, cap, x + 10, 440, "#F5EBD3", scale=1)
    themes_path = os.path.join(previews_dir, "themes_comparison.png")
    themes.save_png(themes_path)

    # Collect full asset manifest metadata
    sprite_entries, _ = export_all_sprites(root_dir, PALETTE_DAY)
    icon_entries, _ = export_all_icons_and_bars(root_dir, PALETTE_DAY)
    all_entries = sprite_entries + icon_entries

    total_png_bytes = sum(e["bytes"] for e in all_entries)
    aod_ratio = laod.lit_pixel_ratio() * 100.0

    # Write design/asset_manifest.md
    lines = [
        "# Asset Manifest — Cat Fishing Club (Garmin Forerunner 165)",
        "",
        f"- **Target Device:** Garmin Forerunner 165 (`fr165` / `fr165m`, `390 × 390` circular AMOLED)",
        "- **Art Scale:** `130 × 130` art-px grid scaled **`3×`** nearest-neighbor (source `1×` archived in `assets/_src_1x/`)",
        f"- **Total Exported PNG Assets:** {len(all_entries)} modular sprites/icons + 2 Garmin BMFont packs (`.fnt` + `.png`)",
        f"- **Total PNG Disk Size:** {total_png_bytes:,} bytes (~{total_png_bytes / 1024:.1f} KB)",
        f"- **AMOLED AOD Lit Pixel Ratio:** `{aod_ratio:.2f}%` (aman di bawah batas burn-in 10%!)",
        "",
        "## Scene Anchor Coordinates (Layout B — Primary)",
        "",
        "| Asset | Art Coord (`1×`) | FR165 Coord (`3×`) | Notes |",
        "|---|---|---|---|",
        "| `background_sky` | `(0, 0)` | `(0, 0)` | Full width top sky strip |",
        "| `background_forest` | `(0, 12)` | `(0, 36)` | Dark forest canopy behind top clock |",
        "| `background_shoreline` | `(0, 38)` | `(0, 114)` | Grassy shoreline & warm right bank |",
        "| `background_lake` | `(0, 54)` | `(0, 162)` | Layered blue lake down to bottom |",
        "| `foreground_water_ripples` | `(19, 76)` | `(57, 228)` | Boat wake & shadow |",
        "| `wooden_box` | `(32, 61)` | `(96, 183)` | Tackle box inside boat |",
        "| `cat_*` (all poses/frames) | `(42, 49)` | `(126, 147)` | Unified `78×72` canvas & anchor |",
        "| `fishing_boat` | `(22, 62)` | `(66, 186)` | Hull rendered over lower cat & box |",
        "| `fishing_rod*` | `(60, 41)` | `(180, 123)` | Angled bamboo rod + bend frames |",
        "| `fishing_line` | `(80, 42)` | `(240, 126)` | Connects rod tip cleanly to bobber |",
        "| `fishing_float*` | `(89, 76)` | `(267, 228)` | Bobbing red/cream float |",
        "| `water_splash*` | `(88, 68)` | `(264, 204)` | Optional fish-splash burst |",
        "| `small_fish` | `(100, 65)` | `(300, 195)` | Optional leaping sunfish |",
        "",
        "## 5 FPS Animation Burst Sequences (200 ms/frame)",
        "",
        "| Sequence | Frames | Duration | Trigger |",
        "|---|---|---|---|",
        "| Cat Blink | `cat_blink_00 -> 01 -> 02 -> 01 -> 00` | 1.0 s | Occasional high-power idle |",
        "| Cat Tail Sway | `cat_tail_00 -> 01 -> 00 -> 02 -> 00` | 1.0 s | Subtle idle movement |",
        "| Float Bob | `fishing_float_bob_00 -> 01 -> 02 -> 03 -> 00` | 1.0 s | Decorative water bob |",
        "| Rod Bend | `fishing_rod_bend_00 -> 01 -> 02 -> 01 -> 00` | 1.0 s | Synced with float dip |",
        "| Tiny Splash | `water_splash_00 -> 01 -> 02` (+ `small_fish`) | 0.8 s | Occasional decorative splash |",
        "| Happy Goal | `cat_happy_00 -> 01 -> 02 -> 03 -> 00` | 1.0 s | Daily step goal reached |",
        "",
        "## Complete Asset Inventory",
        "",
        "| Category | Asset | Path | `1×` Grid | `3×` FR165 (`px`) | Colors | PNG Size |",
        "|---|---|---|---|---|---|---|",
    ]
    for e in all_entries:
        lines.append(
            f"| {e['category']} | `{e['name']}` | `{e['path']}` | `{e['w_1x']}×{e['h_1x']}` | `{e['w_3x']}×{e['h_3x']}` | {e['colors']} | {e['bytes']} B |"
        )
    lines += [
        "",
        "## Typography Assets",
        "- `assets/typography/cat_fishing_display.fnt` + `.png` (mirrored to `resources/fonts/`)",
        "- `assets/typography/cat_fishing_small.fnt` + `.png` (mirrored to `resources/fonts/`)",
        "- `assets/typography/font_specimen.png` & `assets/typography/glyph_map.md`",
    ]
    manifest_path = os.path.join(root_dir, "design", "asset_manifest.md")
    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    return gal_path, themes_path, manifest_path, aod_ratio


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    gal, th, man, aod = build_all_previews_and_manifest(root)
    print(f"Previews generated:\n  {gal}\n  {th}\nManifest: {man}\nAOD lit ratio: {aod:.2f}%")
