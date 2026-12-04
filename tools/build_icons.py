"""
Garmin UI Icons, Modular Step-Goal Progress Bars & 54x54 FR165 Launcher Icon
for Cat Fishing Club (3x pixel scale, strictly aligned with master palette).
"""

import os
from pixel_engine import Canvas, draw_debug_label
from palette import PALETTE_DAY
from build_sprites import get_cmap

SCALE = 3


def build_ui_icons(pal=None):
    """8 crisp Garmin UI icons (24x24 / 27x24 display px @ 3x) with clear silhouettes."""
    cmap = get_cmap(pal)
    icons = {}

    # 1. icon_steps — unmistakable pixel running shoe (9x8 art-px -> 27x24 display px @ 3x)
    # Warm orange & cream sneaker pops with high contrast against the deep blue lake!
    c = Canvas(9, 8)
    c.draw_grid([
        ".........",
        "..KKK....",
        ".KTTTK...",
        ".KToTTK..",
        ".KTOooKK.",
        "KTOoooooK",
        "KWWWWWWWK",
        ".KKKKKKK.",
    ], cmap)
    # Crisp shoelace highlights & bright heel collar
    c.set_px(4, 3, cmap["T"])
    c.set_px(5, 4, cmap["T"])
    icons["icon_steps"] = c

    # 2. icon_battery — crisp horizontal battery with charge bars
    c = Canvas(8, 8)
    c.draw_grid([
        "........",
        ".KKKKKK.",
        "KTTTTTTK",
        "KTyTyTTK",
        "KTyTyTTK",
        "KTTTTTTK",
        ".KKKKKK.",
        "........",
    ], cmap)
    # Add battery terminal nub on right
    c.set_px(7, 3, cmap["T"])
    c.set_px(7, 4, cmap["T"])
    icons["icon_battery"] = c

    # 3. icon_heart_rate — classic cozy 16-bit red heart with shine
    c = Canvas(8, 8)
    c.draw_grid([
        "........",
        ".KK..KK.",
        "KTrKKrrK",
        "KrrrrrrK",
        ".KrrrrK.",
        "..KrrK..",
        "...KK...",
        "........",
    ], cmap)
    icons["icon_heart_rate"] = c

    # 4. icon_calories — warm orange/gold pixel flame
    c = Canvas(8, 8)
    c.draw_grid([
        "...KK...",
        "..KooK..",
        ".KoYoKK.",
        "KoYYooK.",
        "KoYYYoK.",
        "KoYTYoK.",
        ".KoooK..",
        "..KKK...",
    ], cmap)
    icons["icon_calories"] = c

    # 5. icon_distance — crisp map/trail pin
    c = Canvas(8, 8)
    c.draw_grid([
        "..KKKK..",
        ".KIIIIK.",
        "KIIKKIIK",
        "KIIKKIIK",
        ".KIIIIK.",
        "..KIIK..",
        "...KK...",
        "..TTTT..",
    ], cmap)
    icons["icon_distance"] = c

    # 6. icon_date — mini calendar with burgundy header
    c = Canvas(8, 8)
    c.draw_grid([
        ".K....K.",
        "KKKKKKKK",
        "KRRRRRRK",
        "KTTTTTTK",
        "KTKTTKTK",
        "KTTTTTTK",
        "KTTTTTTK",
        "KKKKKKKK",
    ], cmap)
    icons["icon_date"] = c

    # 7. icon_alarm — crisp golden pixel bell
    c = Canvas(8, 8)
    c.draw_grid([
        "...KK...",
        "..KYYK..",
        ".KYYYYK.",
        ".KYYYYK.",
        "KYYYYYYK",
        "KKKKKKKK",
        "...YY...",
        "........",
    ], cmap)
    icons["icon_alarm"] = c

    # 8. icon_bluetooth — crisp pixel Bluetooth symbol
    c = Canvas(8, 8)
    c.draw_grid([
        "...KI...",
        "...KII..",
        ".I.KI.I.",
        "..IKI...",
        "..IKI...",
        ".I.KI.I.",
        "...KII..",
        "...KI...",
    ], cmap)
    icons["icon_bluetooth"] = c

    return icons


def build_launcher_icon(pal=None):
    """Exact 54x54 px (18x18 art-px @ 3x) FR165 Garmin launcher icon: cat in blue hat portrait."""
    cmap = get_cmap(pal)
    c = Canvas(18, 18)
    # Soft rounded lake blue badge backdrop
    for y in range(18):
        for x in range(18):
            if (x in (0, 17) and y in (0, 1, 16, 17)) or (x in (1, 16) and y in (0, 17)):
                continue
            if y < 6:
                c.set_px(x, y, cmap["G"])
            elif y < 8:
                c.set_px(x, y, cmap["g"])
            else:
                c.set_px(x, y, cmap["L"] if y < 14 else cmap["D"])
    # Outer crisp dark frame ring
    for x in range(2, 16):
        c.set_px(x, 0, cmap["K"])
        c.set_px(x, 17, cmap["K"])
    for y in range(2, 16):
        c.set_px(0, y, cmap["K"])
        c.set_px(17, y, cmap["K"])
    for px, py in [(1, 1), (16, 1), (1, 16), (16, 16)]:
        c.set_px(px, py, cmap["K"])

    # Close-up cozy cat face wearing blue bucket fishing hat
    portrait = [
        "..KK..KKKK..KK..",
        ".KoK.KBBbbK.KoK.",
        "..KKKBBbbnnKKK..",
        "..KbbYYYYYYnbK..",
        ".KbbbbbbbbnnnnK.",
        "..KKKKKKKKKKKK..",
        "..KOooOdOoooOK..",
        ".KooKooOoooKooK.",
        ".KpoooCpCoooopK.",
        "..KoooCCCooooK..",
        "...KKooooooKK...",
        "....KKKKKKKK....",
    ]
    c.draw_grid(portrait, cmap, ox=1, oy=3)
    return c


def build_progress_bar_assets(pal=None):
    """Modular step-goal progress bar assets (PRD §6.6)."""
    p = pal or PALETTE_DAY
    cmap = get_cmap(pal)
    cmap["V"] = p["ui_track_bg"]
    assets = {}

    # 1. step_goal_track (52x7 art-px -> 156x21 px @ 3x) — empty modular frame
    track = Canvas(52, 7)
    track.draw_hline(1, 0, 50, cmap["K"])
    track.draw_hline(1, 6, 50, cmap["K"])
    track.draw_vline(0, 1, 5, cmap["K"])
    track.draw_vline(51, 1, 5, cmap["K"])
    track.fill_rect(1, 1, 50, 5, cmap["V"])
    # Subtle inner border highlight on bottom/top edge
    track.draw_hline(2, 1, 48, cmap["D"])
    track.draw_hline(2, 5, 48, cmap["M"])
    assets["step_goal_track"] = track

    # 2. step_goal_fill (4x3 art-px -> 12x9 px @ 3x) — stretchable/tileable inner fill unit
    fill = Canvas(4, 3)
    fill.draw_hline(0, 0, 4, cmap["T"])  # bright top sheen
    fill.draw_hline(0, 1, 4, cmap["y"])  # vibrant grass green fill
    fill.draw_hline(0, 2, 4, cmap["g"])  # deeper green lower edge
    assets["step_goal_fill"] = fill

    # 3. step_goal_complete (52x7 art-px -> 156x21 px @ 3x) — full golden state
    comp = track.clone()
    comp.fill_rect(2, 2, 48, 3, cmap["Y"])
    comp.draw_hline(2, 2, 48, cmap["T"])
    comp.draw_hline(2, 4, 48, cmap["o"])
    # Subtle sparkling accents along bar
    for sx in (10, 24, 38):
        comp.set_px(sx, 3, cmap["T"])
    assets["step_goal_complete"] = comp

    # 4. goal_star (9x9 art-px -> 27x27 px @ 3x)
    star = Canvas(9, 9)
    star.draw_grid([
        "....K....",
        "...KYK...",
        "KKKTYTKKK",
        "KYYYYYYYK",
        ".KYYYYYK.",
        "..KYYYK..",
        ".KYKYKYK.",
        ".KK...KK.",
        ".........",
    ], cmap)
    assets["goal_star"] = star

    # 5. goal_badge (13x13 art-px -> 39x39 px @ 3x) — cozy golden angler emblem
    badge = Canvas(13, 13)
    badge.draw_grid([
        "....KKKKK....",
        "..KKYYYYYKK..",
        ".KYYTTTTTYYK.",
        "KYTYYYYYYYTK.",
        "KYTYKKYKKYTK.",
        "KYTYYYYYYYTK.",
        "KYTYKYYYKTYK.",
        "KYTYYKKKYYTK.",
        ".KYYYYYYYYK..",
        "..KKYYYYYKK..",
        "...KRRRRRK...",
        "..KRRK.KRRK..",
        "..KKK...KKK..",
    ], cmap)
    assets["goal_badge"] = badge

    return assets


def export_all_icons_and_bars(root_dir, pal=None):
    icons = build_ui_icons(pal)
    icons["launcher_icon"] = build_launcher_icon(pal)
    bars = build_progress_bar_assets(pal)

    manifest_entries = []
    for folder, items in [("icons", icons), ("progress_bars", bars)]:
        for name, c1 in items.items():
            p1 = os.path.join(root_dir, "assets", "_src_1x", folder, f"{name}.png")
            c1.save_png(p1)
            c3 = c1.scale(SCALE)
            p3 = os.path.join(root_dir, "assets", folder, f"{name}.png")
            sz = c3.save_png(p3)
            manifest_entries.append({
                "category": folder,
                "name": name,
                "path": f"assets/{folder}/{name}.png",
                "w_1x": c1.w,
                "h_1x": c1.h,
                "w_3x": c3.w,
                "h_3x": c3.h,
                "colors": len(c1.unique_colors()),
                "bytes": sz,
            })

    # Render icons_and_ui_overview.png
    sheet = Canvas(720, 420, fill="#101826")
    draw_debug_label(sheet, "CAT FISHING CLUB - GARMIN UI SYMBOLS & PROGRESS BARS (FR165 3X)", 20, 16, "#F5EBD3", scale=2)

    # Row 1: 8 Garmin UI Icons
    draw_debug_label(sheet, "GARMIN UI ICONS (24X24 PX) + LAUNCHER ICON (54X54 PX)", 20, 48, "#B9D0E8", scale=2)
    x = 20
    for nm in ["icon_steps", "icon_battery", "icon_heart_rate", "icon_calories", "icon_distance", "icon_date", "icon_alarm", "icon_bluetooth"]:
        sp = icons[nm].scale(SCALE)
        sheet.fill_rect(x, 70, 62, 54, PALETTE_DAY["water_deep"])
        sheet.draw_rect_outline(x, 70, 62, 54, "#568BD5")
        sheet.blit(sp, x + (62 - sp.w) // 2, 70 + (54 - sp.h) // 2)
        draw_debug_label(sheet, nm.replace("icon_", "")[:8], x + 4, 130, "#F5EBD3", scale=1)
        x += 72

    # Launcher Icon on right
    li = icons["launcher_icon"].scale(SCALE)
    sheet.fill_rect(612, 66, 74, 74, "#1A2940")
    sheet.draw_rect_outline(612, 66, 74, 74, PALETTE_DAY["gold_star"])
    sheet.blit(li, 622, 76)
    draw_debug_label(sheet, "LAUNCHER 54X54", 608, 146, PALETTE_DAY["gold_star"], scale=1)

    # Row 2: Modular Progress Bars (0%, 60%, 100%) + Star & Badge
    draw_debug_label(sheet, "MODULAR STEP-GOAL PROGRESS BAR (EMPTY / 60% TILED / COMPLETE) & REWARDS", 20, 178, "#B9D0E8", scale=2)

    track3 = bars["step_goal_track"].scale(SCALE)
    fill3 = bars["step_goal_fill"].scale(SCALE)
    comp3 = bars["step_goal_complete"].scale(SCALE)

    # Demo 0%
    sheet.fill_rect(20, 204, 210, 56, PALETTE_DAY["water_deep"])
    sheet.blit(track3, 46, 218)
    draw_debug_label(sheet, "0% EMPTY TRACK", 46, 246, "#B9D0E8", scale=1)

    # Demo 60% programmatically tiled fill
    sheet.fill_rect(246, 204, 210, 56, PALETTE_DAY["water_deep"])
    sheet.blit(track3, 272, 218)
    fill_px_w = int(48 * 0.60) * SCALE  # 60% of 48 art-px inner width
    for fx in range(0, fill_px_w, fill3.w):
        rem = min(fill3.w, fill_px_w - fx)
        seg = fill3.crop(0, 0, rem, fill3.h)
        sheet.blit(seg, 272 + 2 * SCALE + fx, 218 + 2 * SCALE)
    draw_debug_label(sheet, "60% DYNAMIC FILL", 272, 246, "#F5EBD3", scale=1)

    # Demo 100% complete
    sheet.fill_rect(472, 204, 224, 56, PALETTE_DAY["water_deep"])
    sheet.blit(comp3, 492, 218)
    sheet.blit(bars["goal_star"].scale(SCALE), 654, 215)
    draw_debug_label(sheet, "100% COMPLETE + STAR", 492, 246, PALETTE_DAY["gold_star"], scale=1)

    # Row 3: Standalone modular elements
    draw_debug_label(sheet, "STANDALONE MODULAR ELEMENTS", 20, 286, "#B9D0E8", scale=2)
    sheet.fill_rect(20, 310, 100, 74, "#1B2E4B")
    sheet.blit(fill3, 62, 342)
    draw_debug_label(sheet, "FILL TILE 12X9", 28, 372, "#F5EBD3", scale=1)

    sheet.fill_rect(136, 310, 100, 74, "#1B2E4B")
    st3 = bars["goal_star"].scale(SCALE)
    sheet.blit(st3, 136 + (100 - st3.w) // 2, 310 + (62 - st3.h) // 2)
    draw_debug_label(sheet, "GOAL STAR 27X27", 142, 372, "#F5EBD3", scale=1)

    sheet.fill_rect(252, 310, 120, 74, "#1B2E4B")
    bg3 = bars["goal_badge"].scale(SCALE)
    sheet.blit(bg3, 252 + (120 - bg3.w) // 2, 310 + (62 - bg3.h) // 2)
    draw_debug_label(sheet, "GOAL BADGE 39X39", 262, 372, "#F5EBD3", scale=1)

    out_path = os.path.join(root_dir, "design", "previews", "icons_and_ui_overview.png")
    sheet.save_png(out_path)
    return manifest_entries, out_path


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    entries, ov = export_all_icons_and_bars(root)
    print(f"Exported {len(entries)} icon & UI bar assets. Overview: {ov}")
