"""
Generates panoramic 4-bit indexed background layers, family-sized fonts, and
device-family resource qualifiers for all 3 installed Garmin AMOLED families:
  - round-390x390 (default resources/)     : 14 watches (FR165, Venu 3S, VA5/6, ...)
  - round-416x416 (resources-round-416x416):  6 watches (FR265, Epix 2, Fenix 8 43mm, Venu 2)
  - round-454x454 (resources-round-454x454):  8 watches (FR965, FR970, Fenix 8 47mm, Venu 3)
"""

import os
from pixel_engine import Canvas, draw_debug_label
from palette import PALETTE_DAY, PALETTE_EVENING, PALETTE_NIGHT
from build_sprites import SCALE
from build_fonts import DISPLAY_GLYPHS, SMALL_GLYPHS, export_bmfont, render_bitmap_text, measure_bitmap_text
from build_icons import build_ui_icons, build_progress_bar_assets
from build_drawables_xml import inspect_png_palette
from build_previews import _compose_scene_1x


def _build_wide_sky(pal, art_w, art_h=44):
    c = Canvas(art_w, art_h)
    mid = art_h - 16
    for y in range(art_h):
        for x in range(art_w):
            if y < mid:
                c.set_px(x, y, pal["sky_upper"])
            elif y < mid + 6:
                col = pal["sky_horizon"] if (x + y) % 2 == 0 and y >= mid + 3 else pal["sky_upper"]
                if y == mid + 2 and x % 4 == 0:
                    col = pal["sky_horizon"]
                c.set_px(x, y, col)
            else:
                c.set_px(x, y, pal["sky_horizon"])
    return c


def _build_wide_forest(pal, art_w, art_h=38):
    c = Canvas(art_w, art_h)
    pad = (art_w - 130) // 2
    for x in range(art_w):
        ux = x - pad
        mound1 = int(7 + 4 * ((ux - 24) / 26.0) ** 2) if ux < 54 else 16
        mound2 = int(6 + 5 * ((ux - 66) / 24.0) ** 2) if 36 < ux < 98 else 16
        mound3 = int(10 + 4 * ((ux - 106) / 22.0) ** 2) if ux > 82 else 18
        top = min(mound1, mound2, mound3, 18)
        if ux < 0:
            top = min(top, 11 + (abs(ux) % 4))
        if x % 3 == 0:
            top = max(2, top - 2)
        elif x % 5 == 0:
            top = max(3, top - 1)
        if ux > 106:
            top = max(top, 14 + (ux - 106) // 3)
        for y in range(top, art_h):
            c.set_px(x, y, pal["pine_shadow"])

    canopies = [
        (-8 + pad, 24, 14, 10),
        (18 + pad, 22, 16, 11),
        (42 + pad, 24, 18, 10),
        (68 + pad, 20, 19, 12),
        (92 + pad, 24, 15, 10),
        (6 + pad, 25, 11, 9),
    ]
    for cx, cy, rx, ry in canopies:
        for y in range(max(0, cy - ry), min(art_h, cy + ry + 1)):
            for x in range(max(0, cx - rx), min(art_w, cx + rx + 1)):
                nx = (x - cx) / float(rx)
                ny = (y - cy) / float(ry)
                if nx * nx + ny * ny <= 1.0:
                    c.set_px(x, y, pal["forest_green"])
                    if ny < -0.35 and (x + y) % 3 == 0:
                        c.set_px(x, y, pal["leaf_mid"])

    for tx, tw in [(14 + pad, 4), (30 + pad, 3), (92 + pad, 3)]:
        c.fill_rect(tx, 10, tw, art_h - 12, pal["wood_dark"])
        c.draw_vline(tx + 1, 11, art_h - 14, pal["wood_mid"])
    return c


def _build_wide_shoreline(pal, art_w):
    c = Canvas(art_w, 18)
    pad = (art_w - 130) // 2
    bank_start = 96 + pad
    for x in range(bank_start, art_w):
        bank_top = max(0, 12 - (x - bank_start) // 2)
        for y in range(bank_top, 14):
            c.set_px(x, y, pal["shore_bank"])
            if y >= 11 and (x + y) % 2 == 0:
                c.set_px(x, y, pal["shore_rock_dark"])

    for x in range(art_w):
        blade_h = 3 + ((x * 7 + (x // 3) * 5) % 4)
        if x % 4 == 0:
            blade_h += 1
        top_y = 11 - blade_h
        for y in range(top_y, 14):
            if y < 10:
                c.set_px(x, y, pal["grass_highlight"])
            elif y < 12:
                c.set_px(x, y, pal["grass_highlight"] if (x + y) % 2 == 0 else pal["leaf_mid"])
            else:
                c.set_px(x, y, pal["leaf_mid"])

    for x in range(art_w):
        c.set_px(x, 14, pal["shore_rock_dark"] if x % 3 != 0 else pal["wood_dark"])
        c.set_px(x, 15, pal["wood_dark"] if (x // 2) % 2 == 0 else pal["shore_rock_dark"])
        c.set_px(x, 16, pal["ink_dark"] if x % 4 == 0 else pal["wood_dark"])
        if x % 7 == 0:
            c.set_px(x, 14, pal["forest_green"])
    return c


def _build_wide_lake(pal, art_w, art_h):
    c = Canvas(art_w, art_h)
    pad = (art_w - 130) // 2
    for y in range(art_h):
        if y < 4:
            base = pal["water_highlight"]
        elif y < 9:
            base = pal["water_shallow"]
        elif y < 31:
            base = pal["water_lake"]
        elif y < 48:
            base = pal["water_mid"]
        else:
            base = pal["water_deep"]
        c.draw_hline(0, y, art_w, base)

    dashes = [
        (8, 2, 18, "water_foam"), (44, 2, 14, "water_foam"), (88, 2, 22, "water_foam"),
        (4, 5, 22, "water_highlight"), (38, 5, 16, "water_highlight"), (72, 5, 26, "water_highlight"), (110, 5, 16, "water_highlight"),
        (16, 7, 14, "water_highlight"), (56, 7, 20, "water_highlight"), (96, 7, 16, "water_highlight"),
        (6, 12, 12, "water_highlight"), (28, 12, 6, "water_foam"), (84, 11, 14, "water_highlight"), (106, 12, 10, "water_highlight"),
        (14, 16, 10, "water_shallow"), (92, 16, 16, "water_shallow"), (114, 15, 8, "water_highlight"),
        (4, 21, 14, "water_shallow"), (100, 22, 14, "water_shallow"),
        (10, 29, 18, "water_mid"), (48, 30, 22, "water_mid"), (88, 29, 16, "water_mid"),
        (22, 32, 14, "water_lake"), (76, 33, 18, "water_lake"), (108, 32, 14, "water_lake"),
        (16, 47, 16, "water_deep"), (62, 47, 20, "water_deep"), (100, 47, 16, "water_deep"),
        (28, 50, 12, "water_mid"), (84, 51, 14, "water_mid"),
        (18, 60, 10, "water_mid"), (98, 62, 10, "water_mid"),
        (42, 72, 14, "water_mid"), (24, 82, 12, "water_mid"), (86, 86, 14, "water_mid"),
    ]
    for dx, dy, dlen, col_key in dashes:
        if dy < art_h:
            c.draw_hline(dx + pad, dy, dlen, pal[col_key])
    return c


def _write_family_drawables_xml(res_dir, entries):
    lines = ["<drawables>"]
    for bmp_id, rel_filename, abs_path in entries:
        colors, has_trans = inspect_png_palette(abs_path)
        disable_tr = "false" if has_trans else "true"
        lines.append(f'    <bitmap id="{bmp_id}" filename="{rel_filename}" dithering="none">')
        lines.append(f'        <palette disableTransparency="{disable_tr}">')
        for hx in colors:
            lines.append(f"            <color>{hx}</color>")
        lines.append("        </palette>")
        lines.append("    </bitmap>")
    lines.append("</drawables>")
    xml_path = os.path.join(res_dir, "drawables", "drawables.xml")
    os.makedirs(os.path.dirname(xml_path), exist_ok=True)
    with open(xml_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return xml_path


def build_multidevice_resources(root_dir):
    # Family specs: (folder_name, art_w, sky_h, lake_h, clock_scale)
    families = [
        ("resources-round-416x416", 140, 42, 86, None),  # 420 px wide @ 3x, reuses 4x (40x60) clock
        ("resources-round-454x454", 152, 48, 96, 5),     # 456 px wide @ 3x, 5x (50x75) bold clock!
    ]
    themes = [
        ("Day", PALETTE_DAY),
        ("Eve", PALETTE_EVENING),
        ("Night", PALETTE_NIGHT),
    ]

    for folder, art_w, sky_h, lake_h, clock_scale in families:
        res_dir = os.path.join(root_dir, folder)
        bg_dir = os.path.join(res_dir, "drawables", "bg")
        os.makedirs(bg_dir, exist_ok=True)
        entries = []

        for t_prefix, pal in themes:
            layers = [
                (f"Bg{t_prefix}Sky",    f"bg/{t_prefix.lower()}_sky.png",   _build_wide_sky(pal, art_w, sky_h)),
                (f"Bg{t_prefix}Forest", f"bg/{t_prefix.lower()}_forest.png", _build_wide_forest(pal, art_w)),
                (f"Bg{t_prefix}Shore",  f"bg/{t_prefix.lower()}_shore.png", _build_wide_shoreline(pal, art_w)),
                (f"Bg{t_prefix}Lake",   f"bg/{t_prefix.lower()}_lake.png",  _build_wide_lake(pal, art_w, lake_h)),
            ]
            for bmp_id, rel_fn, c1 in layers:
                out_p = os.path.join(res_dir, "drawables", rel_fn.replace("/", os.sep))
                c1.scale(SCALE).save_png(out_p)
                entries.append((bmp_id, rel_fn, out_p))

        _write_family_drawables_xml(res_dir, entries)

        if clock_scale is not None:
            fdir = os.path.join(res_dir, "fonts")
            export_bmfont("cat_fishing_display", DISPLAY_GLYPHS, [fdir], scale=clock_scale, letter_spacing=1, line_pad=1)
            with open(os.path.join(fdir, "fonts.xml"), "w", encoding="utf-8") as f:
                f.write('<fonts>\n    <font id="FontClock" filename="cat_fishing_display.fnt" filter="0123456789: " />\n</fonts>\n')

    # Render side-by-side multi-device preview (390 vs 416 vs 454) for visual QA!
    preview_path = _render_multidevice_preview(root_dir)
    return preview_path


def _render_family_watch(size, art_w, sky_h, lake_h, clock_scale, pal=None):
    p = pal or PALETTE_DAY
    icons = build_ui_icons(p)
    bars = build_progress_bar_assets(p)
    cx = size // 2
    dx = (size - 390) // 2
    dy = (size - 390) // 2
    bg_x = (size - art_w * SCALE) // 2

    c = Canvas(size, size, fill=p["water_deep"])
    c.blit(_build_wide_sky(p, art_w, sky_h).scale(SCALE), bg_x, 0)
    c.blit(_build_wide_forest(p, art_w).scale(SCALE), bg_x, 36 + dy)
    c.blit(_build_wide_shoreline(p, art_w).scale(SCALE), bg_x, 114 + dy)
    c.blit(_build_wide_lake(p, art_w, lake_h).scale(SCALE), bg_x, 162 + dy)

    # Reuse hero scene sprites positioned cleanly around center
    from build_sprites import build_character_sprites, build_fishing_object_sprites, build_background_layers, build_environment_sprites
    chars = build_character_sprites(p)
    objs = build_fishing_object_sprites(p)
    bgs = build_background_layers(p)
    env = build_environment_sprites(p)

    c.blit(env["cloud_pixel"].scale(SCALE), 48 + dx, 12 + dy // 2)
    c.blit(env["cloud_pixel"].scale(SCALE), 276 + dx, 18 + dy // 2)
    c.blit(env["floating_leaf"].scale(SCALE), 42 + dx, 216 + dy)
    c.blit(env["water_ripple_small"].scale(SCALE), 312 + dx, 198 + dy)
    c.blit(env["shore_rock"].scale(SCALE), 306 + dx, 138 + dy)

    bx, by = 66 + dx, 186 + dy
    c.blit(bgs["foreground_water_ripples"].scale(SCALE), bx - 9, by + 42)
    c.blit(objs["wooden_box"].scale(SCALE), bx + 30, by - 3)
    c.blit(chars["cat_fishing"].scale(SCALE), bx + 60, by - 39)
    c.blit(objs["fishing_boat"].scale(SCALE), bx, by)
    c.blit(objs["fishing_rod_bend_00"].scale(SCALE), bx + 114, by - 63)
    c.blit(objs["fishing_line"].scale(SCALE), bx + 174, by - 60)
    c.blit(objs["fishing_float_bob_00"].scale(SCALE), bx + 201, by + 42)

    # Date & Clock
    date_y = 34 + (dy // 2 if clock_scale == 4 else 6)
    clock_y = 60 + (dy // 2 if clock_scale == 4 else 8)
    dw = measure_bitmap_text("JUM 04 DES", SMALL_GLYPHS, scale=SCALE)
    render_bitmap_text(c, "JUM 04 DES", cx - dw // 2, date_y, SMALL_GLYPHS, color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
    tw = measure_bitmap_text("10:42", DISPLAY_GLYPHS, scale=clock_scale, letter_spacing=1)
    render_bitmap_text(c, "10:42", cx - tw // 2, clock_y, DISPLAY_GLYPHS, color=p["text_primary"], scale=clock_scale, letter_spacing=1, shadow_color=p["ink_dark"])

    # Progress bar & Metrics
    bar_x = cx - 78
    bar_y = 276 + dy
    c.blit(bars["step_goal_track"].scale(SCALE), bar_x, bar_y)
    fill3 = bars["step_goal_fill"].scale(SCALE)
    for fx in range(0, int(48 * 0.76) * SCALE, fill3.w):
        rem = min(fill3.w, int(48 * 0.76) * SCALE - fx)
        c.blit(fill3.crop(0, 0, rem, fill3.h), bar_x + 6 + fx, bar_y + 6)

    y_row = 304 + dy
    steps_x = cx - 121
    bat_x = cx + 29
    c.blit(icons["icon_steps"].scale(SCALE), steps_x, y_row)
    render_bitmap_text(c, "8,420", steps_x + 27 + 6, y_row + 2, SMALL_GLYPHS, color=p["text_primary"], scale=SCALE, shadow_color=p["ink_dark"])
    c.blit(icons["icon_battery"].scale(SCALE), bat_x, y_row)
    render_bitmap_text(c, "85%", bat_x + 24 + 9, y_row + 2, SMALL_GLYPHS, color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

    hr_w = measure_bitmap_text("68", SMALL_GLYPHS, scale=SCALE)
    hx = cx - (24 + 9 + hr_w) // 2
    c.blit(icons["icon_heart_rate"].scale(SCALE), hx, 331 + dy)
    render_bitmap_text(c, "68", hx + 24 + 9, 333 + dy, SMALL_GLYPHS, color=p["text_secondary"], scale=SCALE, shadow_color=p["ink_dark"])

    c.apply_circle_mask(cx, size // 2, size // 2 - 1, outside_color="#000000")
    c.draw_circle_outline(cx, size // 2, size // 2 - 1, "#2A3446")
    return c


def _render_multidevice_preview(root_dir):
    w390 = _render_family_watch(390, 130, 36, 78, 4)
    w416 = _render_family_watch(416, 140, 42, 86, 4)
    w454 = _render_family_watch(454, 152, 48, 96, 5)

    gal = Canvas(1340, 530, fill="#0D131F")
    draw_debug_label(gal, "CAT FISHING CLUB - ALL 28 GARMIN AMOLED WATCH FAMILIES (390 / 416 / 454 PX)", 24, 16, "#F5EBD3", scale=2)
    gal.blit(w390, 20, 82)
    draw_debug_label(gal, "ROUND-390X390 (14 WATCHES: FR165/VENU3S/VA5)", 20, 492, "#B9D0E8", scale=1)
    gal.blit(w416, 434, 68)
    draw_debug_label(gal, "ROUND-416X416 (6 WATCHES: FR265/EPIX2/FENIX8-43)", 434, 492, "#B9D0E8", scale=1)
    gal.blit(w454, 872, 48)
    draw_debug_label(gal, "ROUND-454X454 (8 WATCHES: FR965/FR970/FENIX8-47/VENU3)", 872, 510, "#B9D0E8", scale=1)

    out = os.path.join(root_dir, "design", "previews", "multidevice_comparison.png")
    gal.save_png(out)
    return out


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p = build_multidevice_resources(root)
    print("Generated multi-device family resources & preview:", p)
