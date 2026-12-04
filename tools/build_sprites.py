"""
Handcrafted pixel-art sprite generator for Cat Fishing Club (Garmin FR165).
All sprites are authored on an authentic 1x pixel grid (130x130 scene canvas)
and exported at 3x nearest-neighbor scale (390x390 FR165 native), plus 1x source.
"""

import os
from pixel_engine import Canvas, draw_debug_label
from palette import PALETTE_DAY, PALETTE_EVENING, PALETTE_NIGHT

SCALE = 3


def get_cmap(pal=None):
    p = pal or PALETTE_DAY
    return {
        "K": p["ink_dark"],
        "0": p["black_aod"],
        # Sky
        "S": p["sky_upper"],
        "s": p["sky_horizon"],
        # Water
        "D": p["water_deep"],
        "M": p["water_mid"],
        "L": p["water_lake"],
        "H": p["water_shallow"],
        "I": p["water_highlight"],
        "F": p["water_foam"],
        # Forest & Shore
        "P": p["pine_shadow"],
        "G": p["forest_green"],
        "g": p["leaf_mid"],
        "y": p["grass_highlight"],
        "E": p["shore_bank"],
        "e": p["shore_rock_dark"],
        # Cat
        "O": p["cat_light"],
        "o": p["cat_fur"],
        "d": p["cat_shadow"],
        "C": p["cat_cream"],
        "p": p["cat_blush"],
        # Hat
        "B": p["hat_light"],
        "b": p["hat_blue"],
        "n": p["hat_dark"],
        # Boat & Wood
        "W": p["boat_body"],
        "w": p["boat_shadow"],
        "R": p["boat_trim"],
        "u": p["wood_light"],
        "U": p["wood_mid"],
        "k": p["wood_dark"],
        # Accents
        "r": p["float_red"],
        "Y": p["gold_star"],
        "T": p["text_primary"],
    }


# ---------------------------------------------------------------------------
# 1. CHARACTER SPRITES (Unified 26 x 24 art-px canvas -> 78 x 72 px @ 3x)
#    Original cozy orange tabby cat in blue bucket fishing hat.
# ---------------------------------------------------------------------------

def _make_cat_base(pal=None, tail_pose=0, eyes="open", paws="fishing", hat_dip=0, emote=None):
    """Build a 26x24 pixel-art orange tabby cat sprite with consistent proportions."""
    cmap = get_cmap(pal)
    c = Canvas(26, 24)

    # --- Fluffy Curled Tail (x=1..7, y=9..20) ---
    if tail_pose == 0:  # Classic upright curl
        tail = [
            "..KK......",
            ".KddK.....",
            ".KooK.....",
            "..KoK.....",
            "..KooK....",
            "...KooK...",
            "....KooK..",
            ".....KooK.",
            "......KooK",
            ".......Koo",
        ]
        c.draw_grid(tail, cmap, ox=1, oy=10)
    elif tail_pose == 1:  # Gentle sway left
        tail = [
            ".KK.......",
            "KddK......",
            "KooK......",
            ".KooK.....",
            "..KooK....",
            "...KooK...",
            "....KooK..",
            ".....KooK.",
            "......KooK",
            ".......Koo",
        ]
        c.draw_grid(tail, cmap, ox=0, oy=10)
    else:  # Gentle sway right/up
        tail = [
            "...KK.....",
            "..KddK....",
            "..KooK....",
            "..KooK....",
            "...KooK...",
            "...KooK...",
            "....KooK..",
            ".....KooK.",
            "......KooK",
            ".......Koo",
        ]
        c.draw_grid(tail, cmap, ox=1, oy=9)

    # --- Seated Body (x=7..19, y=14..22) ---
    body = [
        "..KKKKKKKKKKK..",
        ".KddooOoooCCCK.",
        "KdoooOoooCCCCCK",
        "KddooooOoCCCCCK",
        "KdoooOooOCCCCCK",
        "KddooooOoCCCCK.",
        "KdoooOoooCCCCK.",
        ".KddooooOoooK..",
        "..KKKKKKKKKK...",
    ]
    c.draw_grid(body, cmap, ox=6, oy=14)

    # --- Head (x=9..21, y=7..15) ---
    head = [
        "..KKKKKKKKK..",
        ".KOooOdOoooK.",
        "KOOooOdOoooOK",
        "KooOoooooOooK",
        "KpooOCCCooopK",
        "KoooCCCCCoooK",
        ".KoooCCCoooK.",
        "..KKKKKKKKK..",
    ]
    c.draw_grid(head, cmap, ox=8, oy=7)

    # --- Cute Whiskers (subtle crisp side ticks) ---
    c.set_px(7, 11, cmap["K"])
    c.set_px(7, 13, cmap["K"])
    c.set_px(21, 11, cmap["K"])
    c.set_px(21, 13, cmap["K"])

    # --- Facial Expression (Eyes & Mouth) ---
    # Nose at (15, 11)
    c.set_px(15, 11, cmap["p"])
    if eyes == "open":
        # Bright crisp dark eyes centered symmetrically on orange fur
        c.set_px(12, 10, cmap["K"])
        c.set_px(12, 11, cmap["K"])
        c.set_px(18, 10, cmap["K"])
        c.set_px(18, 11, cmap["K"])
        # Cute ':3' cat mouth
        c.set_px(14, 12, cmap["K"])
        c.set_px(15, 12, cmap["K"])
        c.set_px(16, 12, cmap["K"])
    elif eyes == "half_blink":
        c.set_px(12, 11, cmap["K"])
        c.set_px(13, 11, cmap["d"])
        c.set_px(18, 11, cmap["K"])
        c.set_px(17, 11, cmap["d"])
        c.set_px(14, 12, cmap["K"])
        c.set_px(16, 12, cmap["K"])
    elif eyes == "blink":
        # Peaceful closed eyes '-'
        c.draw_hline(11, 11, 2, cmap["K"])
        c.draw_hline(17, 11, 2, cmap["K"])
        c.set_px(14, 12, cmap["K"])
        c.set_px(16, 12, cmap["K"])
    elif eyes == "happy":
        # Joyful '^ ^' curved eyes + open happy smile
        c.set_px(11, 11, cmap["K"])
        c.set_px(12, 10, cmap["K"])
        c.set_px(13, 11, cmap["K"])
        c.set_px(17, 11, cmap["K"])
        c.set_px(18, 10, cmap["K"])
        c.set_px(19, 11, cmap["K"])
        c.set_px(14, 12, cmap["K"])
        c.set_px(15, 12, cmap["p"])
        c.set_px(16, 12, cmap["K"])
    elif eyes == "sleeping":
        # Sleepy 'u u' closed eyes + tiny relaxed mouth
        c.set_px(11, 10, cmap["K"])
        c.set_px(12, 11, cmap["K"])
        c.set_px(13, 10, cmap["K"])
        c.set_px(17, 10, cmap["K"])
        c.set_px(18, 11, cmap["K"])
        c.set_px(19, 10, cmap["K"])
        c.set_px(15, 12, cmap["d"])
    elif eyes == "surprised":
        # Wide startled eyes with white highlight + little 'o' mouth
        c.fill_rect(11, 9, 2, 2, cmap["K"])
        c.set_px(11, 9, cmap["T"])
        c.fill_rect(17, 9, 2, 2, cmap["K"])
        c.set_px(17, 9, cmap["T"])
        c.set_px(15, 12, cmap["K"])
        c.set_px(15, 13, cmap["p"])

    # --- Cozy Blue Bucket Fishing Hat + Peeking Tabby Ears ---
    hat = [
        "..KK..KKKKKK..KK..",
        ".KoK.KBBBBbbK.KoK.",
        ".KoKKBBbbbbbnKKoK.",
        "..KKKBBbbbbnnKKK..",
        "..KbbYYYYYYYYnbK..",
        ".KKbbbbbbbbnnnnKK.",
        "KbbbbbbbbbbbbnnnnK",
        ".KKKKKKKKKKKKKKKK.",
    ]
    c.draw_grid(hat, cmap, ox=6, oy=1 + hat_dip)

    # --- Paws ---
    if paws == "fishing":
        # Paws reaching forward-right to grip fishing rod handle
        paw_grid = [
            ".KKK.",
            "KoCCK",
            "KooCK",
            ".KKK.",
        ]
        c.draw_grid(paw_grid, cmap, ox=17, oy=16)
    elif paws == "idle":
        # Relaxed paws tucked neatly in front
        paw_grid = [
            ".KKK.",
            "KCCCK",
            ".KKK.",
        ]
        c.draw_grid(paw_grid, cmap, ox=16, oy=18)
    elif paws == "happy_up":
        # Both paws raised excitedly!
        paw_l = [
            ".KK.",
            "KCCK",
            "KooK",
            ".KK.",
        ]
        c.draw_grid(paw_l, cmap, ox=7, oy=13)
        c.draw_grid(paw_l, cmap, ox=19, oy=13)
    elif paws == "happy_high":
        paw_l = [
            ".KK.",
            "KCCK",
            "KooK",
            ".KK.",
        ]
        c.draw_grid(paw_l, cmap, ox=7, oy=12)
        c.draw_grid(paw_l, cmap, ox=19, oy=12)

    # --- Small Optional Emotes (inside canvas, zero clipping) ---
    if emote == "surprised":
        # Crisp '!' above right of hat
        c.fill_rect(23, 2, 2, 4, cmap["Y"])
        c.fill_rect(23, 7, 2, 2, cmap["Y"])
        c.set_px(22, 2, cmap["K"])
        c.set_px(22, 3, cmap["K"])
        c.set_px(22, 4, cmap["K"])
        c.set_px(22, 5, cmap["K"])
        c.set_px(22, 7, cmap["K"])
    elif emote == "zzz":
        # Tiny Z pixel above hat
        z_pat = [
            "TTT",
            "..T",
            ".T.",
            "TTT",
        ]
        c.draw_grid(z_pat, cmap, ox=21, oy=1)
    elif emote == "sparkle":
        sp = [
            ".Y.",
            "YTY",
            ".Y.",
        ]
        c.draw_grid(sp, cmap, ox=22, oy=2)
        c.set_px(4, 5, cmap["Y"])
    elif emote == "sparkle2":
        sp = [
            ".T.",
            "TYT",
            ".T.",
        ]
        c.draw_grid(sp, cmap, ox=21, oy=1)
        sp2 = [
            ".Y.",
            "YTY",
            ".Y.",
        ]
        c.draw_grid(sp2, cmap, ox=2, oy=4)

    return c


def build_character_sprites(pal=None):
    return {
        # 6 core poses (PRD §6.1)
        "cat_idle":       _make_cat_base(pal, tail_pose=0, eyes="open",      paws="idle"),
        "cat_fishing":    _make_cat_base(pal, tail_pose=0, eyes="open",      paws="fishing"),
        "cat_blink":      _make_cat_base(pal, tail_pose=0, eyes="blink",     paws="fishing"),
        "cat_happy":      _make_cat_base(pal, tail_pose=2, eyes="happy",     paws="happy_up", emote="sparkle"),
        "cat_sleeping":   _make_cat_base(pal, tail_pose=1, eyes="sleeping",  paws="idle", hat_dip=1, emote="zzz"),
        "cat_surprised":  _make_cat_base(pal, tail_pose=2, eyes="surprised", paws="fishing", emote="surprised"),
        # 5 FPS animation sequences (PRD §7.2 & §7.4)
        "cat_blink_00":   _make_cat_base(pal, tail_pose=0, eyes="open",       paws="fishing"),
        "cat_blink_01":   _make_cat_base(pal, tail_pose=0, eyes="half_blink", paws="fishing"),
        "cat_blink_02":   _make_cat_base(pal, tail_pose=0, eyes="blink",      paws="fishing"),
        "cat_happy_00":   _make_cat_base(pal, tail_pose=0, eyes="open",       paws="fishing"),
        "cat_happy_01":   _make_cat_base(pal, tail_pose=2, eyes="happy",      paws="happy_up",   emote="sparkle"),
        "cat_happy_02":   _make_cat_base(pal, tail_pose=1, eyes="happy",      paws="happy_high", emote="sparkle2"),
        "cat_happy_03":   _make_cat_base(pal, tail_pose=2, eyes="happy",      paws="happy_up",   emote="sparkle"),
        "cat_tail_00":    _make_cat_base(pal, tail_pose=0, eyes="open",       paws="fishing"),
        "cat_tail_01":    _make_cat_base(pal, tail_pose=1, eyes="open",       paws="fishing"),
        "cat_tail_02":    _make_cat_base(pal, tail_pose=2, eyes="open",       paws="fishing"),
    }


# ---------------------------------------------------------------------------
# 2. BOAT & FISHING EQUIPMENT (assets/fishing_objects/)
# ---------------------------------------------------------------------------

def build_fishing_boat(pal=None):
    """Original cozy classic lakeside rowboat with burgundy trim & tucked wooden oar (52x18)."""
    cmap = get_cmap(pal)
    c = Canvas(52, 18)

    # Tucked wooden oar resting over left stern
    c.draw_line(1, 3, 13, 6, cmap["k"])
    c.draw_line(2, 2, 13, 5, cmap["u"])
    c.fill_rect(0, 2, 4, 3, cmap["U"])
    c.draw_rect_outline(0, 2, 4, 3, cmap["k"])

    # Classic rowboat hull (curved prow on right, wooden interior rim)
    boat_grid = [
        "....KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK...",
        "...KuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuKK...",
        "..KWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWK...",
        "..KRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRK....",
        "...KWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWK.....",
        "...KWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWK......",
        "....KWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWK.......",
        "....KwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwK........",
        ".....KwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwK.........",
        "......KRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRK..........",
        ".......KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK...........",
    ]
    c.draw_grid(boat_grid, cmap, ox=0, oy=5)

    # Little brass mooring ring & decorative wood rib at bow
    c.set_px(44, 9, cmap["Y"])
    c.set_px(10, 9, cmap["R"])
    c.set_px(12, 9, cmap["R"])
    c.set_px(14, 9, cmap["R"])
    return c


def build_wooden_box(pal=None):
    """Cozy wooden tackle crate sitting inside the boat (16x10)."""
    cmap = get_cmap(pal)
    c = Canvas(16, 10)
    box = [
        ".KKKKKKKKKKKKKK.",
        "KuuuuuuuuuuuuuuK",
        "KUUUUUUUUUUUUUUK",
        "KkkkkkkYYkkkkkkK",
        "KUUUkUUYYUUkUUUK",
        "KUUUkUUUUUUkUUUK",
        "KUUUkUUUUUUkUUUK",
        "KUUUkUUUUUUkUUUK",
        "KkkkkkkkkkkkkkkK",
        ".KKKKKKKKKKKKKK.",
    ]
    c.draw_grid(box, cmap, ox=0, oy=0)
    return c


def build_fishing_rod(pal=None, bend=0):
    """Angled bamboo/wooden fishing rod with compact silver reel (24x30)."""
    cmap = get_cmap(pal)
    c = Canvas(24, 30)

    # Rod butt & grip near (2, 26) curving up-right
    # Control points shift slightly at tip for 5 FPS bend burst
    tip_x = 21 + (1 if bend == 2 else 0)
    tip_y = 2 + bend * 2

    # Base shaft (solid)
    c.draw_line(2, 27, 13, 12, cmap["k"])
    c.draw_line(3, 27, 14, 12, cmap["U"])
    c.draw_line(3, 26, 13, 12, cmap["u"])

    # Upper flexible rod section
    mid_x, mid_y = 14, 12
    c.draw_line(mid_x - 1, mid_y, tip_x - 1, tip_y, cmap["k"])
    c.draw_line(mid_x, mid_y, tip_x, tip_y, cmap["u"])
    # Guide rings along rod
    c.set_px(11, 16, cmap["W"])
    c.set_px(16, 9 + (bend // 2), cmap["W"])
    c.set_px(tip_x, tip_y, cmap["F"])

    # Compact silver fishing reel at handle
    reel = [
        ".KKK.",
        "KWwWK",
        "KwwWK",
        ".KKK.",
    ]
    c.draw_grid(reel, cmap, ox=0, oy=21)
    c.set_px(4, 22, cmap["Y"])  # reel crank knob
    return c


def build_fishing_line(pal=None, droop=0):
    """Crisp 1-art-px fishing line descending from rod tip to bobber (20x42)."""
    cmap = get_cmap(pal)
    c = Canvas(20, 42)
    # Gentle catenary curve from (1, 1) down to (17, 39)
    pts = [
        (1, 1 + droop),
        (6, 12 + droop),
        (12, 25 + droop // 2),
        (17, 39),
    ]
    for i in range(len(pts) - 1):
        c.draw_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], cmap["F"])
    return c


def build_fishing_float(pal=None, bob_frame=0):
    """Cute red-and-cream bobber with dark water shadow & ripple rings (16x12)."""
    cmap = get_cmap(pal)
    c = Canvas(16, 12)
    dy = [0, 1, 2, 1][bob_frame % 4]

    # Water shadow ring
    if bob_frame in (0, 3):
        c.draw_hline(4, 8, 8, cmap["D"])
        c.draw_hline(3, 9, 10, cmap["K"])
        c.draw_hline(5, 10, 6, cmap["D"])
        c.draw_hline(2, 9, 1, cmap["I"])
        c.draw_hline(13, 9, 1, cmap["I"])
    elif bob_frame == 1:
        c.draw_hline(3, 8, 10, cmap["D"])
        c.draw_hline(2, 9, 12, cmap["K"])
        c.draw_hline(4, 10, 8, cmap["D"])
        c.draw_hline(1, 9, 2, cmap["F"])
        c.draw_hline(13, 9, 2, cmap["F"])
    else:  # Frame 2 deepest dip + widest bright ring
        c.draw_hline(2, 8, 12, cmap["I"])
        c.draw_hline(1, 9, 14, cmap["K"])
        c.draw_hline(3, 10, 10, cmap["F"])
        c.draw_hline(5, 11, 6, cmap["I"])

    # Classic round bobber body (shifts down by dy)
    bobber = [
        "..KK..",
        "..rK..",
        ".KrrK.",
        "KrrrWK",
        "KWWWWK",
        "KwwwwK",
        ".KKKK.",
    ]
    c.draw_grid(bobber, cmap, ox=5, oy=2 + dy)
    # Clip below waterline y=9 so dipping looks submerged!
    if dy >= 1:
        c.draw_hline(5, 9, 6, cmap["K"])
    if dy >= 2:
        c.draw_hline(5, 8, 6, cmap["I"])
    return c


def build_small_fish(pal=None):
    """Adorable leaping little pixel sunfish (13x9)."""
    cmap = get_cmap(pal)
    c = Canvas(13, 9)
    fish = [
        ".....KKKK....",
        "....KYYYYK...",
        ".KKKYYHHHYK..",
        "KHHKHHHHKHHK.",
        "KHHKHHIIHHHK.",
        "KHHKHHHHHHYK.",
        ".KKKIIFFFFK..",
        "....KKKKKK...",
        ".............",
    ]
    c.draw_grid(fish, cmap, ox=0, oy=0)
    return c


def build_water_splash(pal=None, frame=0):
    """Compact 5 FPS pixel splash burst (18x14)."""
    cmap = get_cmap(pal)
    c = Canvas(18, 14)
    if frame == 0:
        grid = [
            "..................","..................","..................","..................","..................","..................","..................",".......F..F.......","......FI..IF......",".....FIIFFIIF.....","....IIFFFFFFII....","...I..IIFFII..I...","..................","..................",
        ]
    elif frame == 1:
        grid = [
            "..................","..................","..................",".....F......F.....","....I........I....",".......F..F.......","...F..FI..IF..F...","..I...IIFFII...I..",".....FIIFFIIF.....","....IIFFFFFFII....","..I..I.IIII.I..I..","..................","..................","..................",
        ]
    else:
        grid = [
            "..................","....I........I....","..................","..I............I..",".......I..I.......","..................",".I....I....I....I.","..................","....I..I..I..I....","..I...IIIIII...I..",".....I......I.....","..................","..................","..................",
        ]
    c.draw_grid(grid, cmap, ox=0, oy=0)
    return c


def build_fishing_object_sprites(pal=None):
    return {
        "fishing_boat":          build_fishing_boat(pal),
        "wooden_box":            build_wooden_box(pal),
        "fishing_rod":           build_fishing_rod(pal, bend=0),
        "fishing_rod_bend_00":   build_fishing_rod(pal, bend=0),
        "fishing_rod_bend_01":   build_fishing_rod(pal, bend=1),
        "fishing_rod_bend_02":   build_fishing_rod(pal, bend=2),
        "fishing_line":          build_fishing_line(pal, droop=0),
        "fishing_float":         build_fishing_float(pal, bob_frame=0),
        "fishing_float_bob_00":  build_fishing_float(pal, bob_frame=0),
        "fishing_float_bob_01":  build_fishing_float(pal, bob_frame=1),
        "fishing_float_bob_02":  build_fishing_float(pal, bob_frame=2),
        "fishing_float_bob_03":  build_fishing_float(pal, bob_frame=3),
        "small_fish":            build_small_fish(pal),
        "water_splash":          build_water_splash(pal, frame=1),
        "water_splash_00":       build_water_splash(pal, frame=0),
        "water_splash_01":       build_water_splash(pal, frame=1),
        "water_splash_02":       build_water_splash(pal, frame=2),
    }


# ---------------------------------------------------------------------------
# 3. BACKGROUND LAYERS (assets/backgrounds/) — 130 art-px wide bands
# ---------------------------------------------------------------------------

def build_background_sky(pal=None):
    """Peaceful upper sky strip with soft pixel dither (130x36)."""
    p = pal or PALETTE_DAY
    c = Canvas(130, 36)
    for y in range(36):
        for x in range(130):
            if y < 16:
                c.set_px(x, y, p["sky_upper"])
            elif y < 22:
                col = p["sky_horizon"] if (x + y) % 2 == 0 and y >= 19 else p["sky_upper"]
                if y == 18 and x % 4 == 0:
                    col = p["sky_horizon"]
                c.set_px(x, y, col)
            else:
                c.set_px(x, y, p["sky_horizon"])
    return c


def build_background_forest(pal=None):
    """Layered pine & oak treeline silhouette with warm trunks (130x36)."""
    p = pal or PALETTE_DAY
    c = Canvas(130, 36)

    # Silhouetted organic canopy mounds across the horizon
    # Left-to-right tree crown heights (y top of pine_shadow)
    for x in range(130):
        # Smooth organic hills + jagged pine tops
        mound1 = int(7 + 4 * ((x - 24) / 26.0) ** 2) if x < 54 else 16
        mound2 = int(6 + 5 * ((x - 66) / 24.0) ** 2) if 36 < x < 98 else 16
        mound3 = int(10 + 4 * ((x - 106) / 22.0) ** 2) if x > 82 else 18
        top = min(mound1, mound2, mound3, 18)
        # Pixel pine serration
        if x % 3 == 0:
            top = max(2, top - 2)
        elif x % 5 == 0:
            top = max(3, top - 1)
        # Right-side gentle clearing for warm bank
        if x > 106:
            top = max(top, 14 + (x - 106) // 3)

        for y in range(top, 36):
            c.set_px(x, y, p["pine_shadow"])

    # Mid-tone forest_green rounded bush & tree canopies
    canopies = [
        (18, 22, 16, 11),
        (42, 24, 18, 10),
        (68, 20, 19, 12),
        (92, 24, 15, 10),
        (6, 25, 11, 9),
    ]
    for cx, cy, rx, ry in canopies:
        for y in range(max(0, cy - ry), min(36, cy + ry + 1)):
            for x in range(max(0, cx - rx), min(130, cx + rx + 1)):
                nx = (x - cx) / float(rx)
                ny = (y - cy) / float(ry)
                if nx * nx + ny * ny <= 1.0:
                    c.set_px(x, y, p["forest_green"])
                    # Subtle sunlit upper-left leaf tufts
                    if ny < -0.35 and (x + y) % 3 == 0:
                        c.set_px(x, y, p["leaf_mid"])

    # Subtle dark wooden trunks peeking in deep woods (framed clear of clock & rod tip)
    for tx, tw in [(14, 4), (30, 3), (92, 3)]:
        c.fill_rect(tx, 10, tw, 24, p["wood_dark"])
        c.draw_vline(tx + 1, 11, 22, p["wood_mid"])

    # Tiny atmospheric leaf flecks in dark woods
    for fx, fy in [(52, 12), (55, 14), (86, 15), (99, 17), (103, 19)]:
        c.set_px(fx, fy, p["forest_green"])
    return c


def build_background_shoreline(pal=None):
    """Grassy shoreline, reeds, right-hand warm bank & rocky water edge (130x18)."""
    p = pal or PALETTE_DAY
    c = Canvas(130, 18)

    # Warm sunlit earth bank sloping up on right side (x = 96..129)
    for x in range(96, 130):
        bank_top = max(0, 12 - (x - 96) // 2)
        for y in range(bank_top, 14):
            c.set_px(x, y, p["shore_bank"])
            if y == bank_top:
                c.set_px(x, y, p["shore_bank"])
            elif y >= 11 and (x + y) % 2 == 0:
                c.set_px(x, y, p["shore_rock_dark"])

    # Sunlit grass strip & crisp individual pixel grass blades across full shore
    for x in range(130):
        blade_h = 3 + ((x * 7 + (x // 3) * 5) % 4)
        if x % 4 == 0:
            blade_h += 1
        top_y = 11 - blade_h
        for y in range(top_y, 14):
            if y < 10:
                c.set_px(x, y, p["grass_highlight"])
            elif y < 12:
                c.set_px(x, y, p["grass_highlight"] if (x + y) % 2 == 0 else p["leaf_mid"])
            else:
                c.set_px(x, y, p["leaf_mid"])

    # Dark textured shoreline mudbank & pebbles at y=14..16
    for x in range(130):
        c.set_px(x, 14, p["shore_rock_dark"] if x % 3 != 0 else p["wood_dark"])
        c.set_px(x, 15, p["wood_dark"] if (x // 2) % 2 == 0 else p["shore_rock_dark"])
        c.set_px(x, 16, p["ink_dark"] if x % 4 == 0 else p["wood_dark"])
        # Occasional mossy green overhang
        if x % 7 == 0:
            c.set_px(x, 14, p["forest_green"])
    return c


def build_background_lake(pal=None):
    """Calm 4-band blue retro lake with crisp horizontal shimmer dashes (130x78)."""
    p = pal or PALETTE_DAY
    c = Canvas(130, 78)

    # Smooth horizontal water bands (lighter near shore -> deeper cobalt at bottom for UI contrast!)
    for y in range(78):
        if y < 4:
            base = p["water_highlight"]
        elif y < 9:
            base = p["water_shallow"]
        elif y < 31:
            base = p["water_lake"]
        elif y < 48:
            base = p["water_mid"]
        else:
            base = p["water_deep"]
        c.draw_hline(0, y, 130, base)

    # Crisp retro horizontal water highlights & transition dashes
    dashes = [
        # Near-shore pale glints
        (8, 2, 18, "water_foam"), (44, 2, 14, "water_foam"), (88, 2, 22, "water_foam"),
        (4, 5, 22, "water_highlight"), (38, 5, 16, "water_highlight"), (72, 5, 26, "water_highlight"), (110, 5, 12, "water_highlight"),
        (16, 7, 14, "water_highlight"), (56, 7, 20, "water_highlight"), (96, 7, 16, "water_highlight"),
        # Mid-lake sparkles
        (6, 12, 12, "water_highlight"), (28, 12, 6, "water_foam"), (84, 11, 14, "water_highlight"), (106, 12, 8, "water_highlight"),
        (14, 16, 10, "water_shallow"), (92, 16, 16, "water_shallow"), (114, 15, 6, "water_highlight"),
        (4, 21, 14, "water_shallow"), (100, 22, 12, "water_shallow"),
        # Transition dashes into mid-depth
        (10, 29, 18, "water_mid"), (48, 30, 22, "water_mid"), (88, 29, 16, "water_mid"),
        (22, 32, 14, "water_lake"), (76, 33, 18, "water_lake"), (108, 32, 12, "water_lake"),
        (8, 37, 10, "water_lake"), (96, 39, 12, "water_lake"),
        # Deep water calm subtle ripples (low contrast so bottom UI stays crisp!)
        (16, 47, 16, "water_deep"), (62, 47, 20, "water_deep"), (100, 47, 14, "water_deep"),
        (28, 50, 12, "water_mid"), (84, 51, 14, "water_mid"),
        (18, 60, 10, "water_mid"), (98, 62, 10, "water_mid"),
        (42, 70, 14, "water_mid"),
    ]
    for dx, dy, dlen, col_key in dashes:
        c.draw_hline(dx, dy, dlen, p[col_key])
    return c


def build_foreground_water_ripples(pal=None):
    """Boat shadow and gentle ripples directly underneath the hull (60x8)."""
    p = pal or PALETTE_DAY
    c = Canvas(60, 8)
    c.draw_hline(6, 1, 46, p["ink_dark"])
    c.draw_hline(2, 2, 52, p["water_deep"])
    c.draw_hline(8, 3, 40, p["ink_dark"])
    c.draw_hline(14, 4, 28, p["water_deep"])
    # Subtle pale highlights flanking the boat wake
    c.draw_hline(0, 1, 4, p["water_highlight"])
    c.draw_hline(54, 1, 5, p["water_highlight"])
    c.draw_hline(4, 4, 5, p["water_shallow"])
    c.draw_hline(48, 4, 6, p["water_shallow"])
    c.draw_hline(20, 6, 14, p["water_deep"])
    return c


def build_background_layers(pal=None):
    return {
        "background_sky":           build_background_sky(pal),
        "background_forest":        build_background_forest(pal),
        "background_shoreline":     build_background_shoreline(pal),
        "background_lake":          build_background_lake(pal),
        "foreground_water_ripples": build_foreground_water_ripples(pal),
    }


# ---------------------------------------------------------------------------
# 4. ENVIRONMENTAL DETAILS (assets/environment/)
# ---------------------------------------------------------------------------

def build_environment_sprites(pal=None):
    cmap = get_cmap(pal)
    sprites = {}

    # grass_cluster_01 (11x7)
    c = Canvas(11, 7)
    c.draw_grid([
        "..y...y....",
        ".yy..yy..y.",
        ".yg.yyg.yy.",
        "yyg.ygg.yg.",
        "ygggggggyg.",
        "GGGGGGGGGG.",
        ".GGGGGGGG..",
    ], cmap)
    sprites["grass_cluster_01"] = c

    # grass_cluster_02 (9x6)
    c = Canvas(9, 6)
    c.draw_grid([
        ".y...y...",
        "yy..yy.y.",
        "yg.yygyy.",
        "gggggggg.",
        "GGGGGGGG.",
        ".GGGGGG..",
    ], cmap)
    sprites["grass_cluster_02"] = c

    # tree_cluster (20x22)
    c = Canvas(20, 22)
    c.draw_grid([
        ".........GG.........",
        "........GggG........",
        ".......GggggG.......",
        "......PGggggGP......",
        ".....PPGggggGPP.....",
        "......PGggggGP......",
        ".....PGggggggGP.....",
        "....PPGggggggGPP....",
        "...PPGGggggggGGPP...",
        "....PGGggggggGGP....",
        "...PGGGggggggGGGP...",
        "..PPGGGggggggGGGPP..",
        ".PPPGGGGggggGGGGPPP.",
        "..PPGGGGGGGGGGGGPP..",
        "...PPPPGGGGGGPPPP...",
        "........kUUk........",
        "........kUUk........",
        "........kUUk........",
        "........kUUk........",
        ".......kkUUkk.......",
        ".......kkkkkk.......",
        "....................",
    ], cmap)
    sprites["tree_cluster"] = c

    # shore_rock (14x9)
    c = Canvas(14, 9)
    c.draw_grid([
        "....KKKKKK....",
        "..KKEEEEEEKK..",
        ".KEEEEEEEEeeK.",
        "KEEEEEEEeeeeeK",
        "KEEEEEeeeeeeeK",
        "KEeeEeeeeeeeeK",
        "KeeeeeeeeeeeeK",
        ".KKKKKKKKKKKK.",
        "..............",
    ], cmap)
    sprites["shore_rock"] = c

    # water_ripple_small (12x4)
    c = Canvas(12, 4)
    c.draw_grid([
        "...IIIIII...",
        ".II......II.",
        "...FF..FF...",
        "............",
    ], cmap)
    sprites["water_ripple_small"] = c

    # water_ripple_large (20x5)
    c = Canvas(20, 5)
    c.draw_grid([
        "....IIIIIIIIIIII....",
        ".III............III.",
        "...FFFF......FFFF...",
        "......IIIIIIII......",
        "....................",
    ], cmap)
    sprites["water_ripple_large"] = c

    # floating_leaf (9x5)
    c = Canvas(9, 5)
    c.draw_grid([
        "..KKKK...",
        ".KyyggKK.",
        "KyygggggK",
        ".KKgggKK.",
        "...DDD...",
    ], cmap)
    sprites["floating_leaf"] = c

    # cloud_pixel (22x9)
    c = Canvas(22, 9)
    c.draw_grid([
        ".......FFFFFF.........",
        ".....FFFFFFFFFF.......",
        "....FFFFFFFFFFFF......",
        "..FFFFFFFFFFFFFFFFF...",
        ".FFFFFFFFFFFFFFFFFFF..",
        "FFFFFFFFFFFFFFFFFFFFF.",
        ".IIIIIIIIIIIIIIIIIIII.",
        "...IIIIIIIIIIIIIIII...",
        "......................",
    ], cmap)
    sprites["cloud_pixel"] = c

    # sparkle_pixel (7x7)
    c = Canvas(7, 7)
    c.draw_grid([
        "...Y...",
        "...Y...",
        "..YTY..",
        "YYTWTYY",
        "..YTY..",
        "...Y...",
        "...Y...",
    ], cmap)
    sprites["sparkle_pixel"] = c

    return sprites


def export_all_sprites(root_dir, pal=None):
    """Export 3x production PNGs to assets/<category>/ and 1x originals to assets/_src_1x/."""
    groups = {
        "characters":      build_character_sprites(pal),
        "fishing_objects": build_fishing_object_sprites(pal),
        "backgrounds":     build_background_layers(pal),
        "environment":     build_environment_sprites(pal),
    }

    manifest_entries = []
    for folder, items in groups.items():
        for name, canvas_1x in items.items():
            # Save 1x clean art source
            p1 = os.path.join(root_dir, "assets", "_src_1x", folder, f"{name}.png")
            canvas_1x.save_png(p1)
            # Save 3x FR165 native PNG
            c3 = canvas_1x.scale(SCALE)
            p3 = os.path.join(root_dir, "assets", folder, f"{name}.png")
            byte_size = c3.save_png(p3)
            manifest_entries.append({
                "category": folder,
                "name": name,
                "path": f"assets/{folder}/{name}.png",
                "w_1x": canvas_1x.w,
                "h_1x": canvas_1x.h,
                "w_3x": c3.w,
                "h_3x": c3.h,
                "colors": len(canvas_1x.unique_colors()),
                "bytes": byte_size,
            })

    # Export Evening & Night background layer PNG variants for PRD §9 scene themes
    for theme_name, theme_pal in [("evening", PALETTE_EVENING), ("night", PALETTE_NIGHT)]:
        bg_theme = build_background_layers(theme_pal)
        for name, canvas_1x in bg_theme.items():
            p1 = os.path.join(root_dir, "assets", "_src_1x", "backgrounds", theme_name, f"{name}.png")
            canvas_1x.save_png(p1)
            c3 = canvas_1x.scale(SCALE)
            p3 = os.path.join(root_dir, "assets", "backgrounds", theme_name, f"{name}.png")
            byte_size = c3.save_png(p3)
            manifest_entries.append({
                "category": f"backgrounds/{theme_name}",
                "name": f"{theme_name}_{name}",
                "path": f"assets/backgrounds/{theme_name}/{name}.png",
                "w_1x": canvas_1x.w,
                "h_1x": canvas_1x.h,
                "w_3x": c3.w,
                "h_3x": c3.h,
                "colors": len(canvas_1x.unique_colors()),
                "bytes": byte_size,
            })

    # Render spritesheet_overview.png for visual QA!
    sheet = Canvas(820, 680, fill="#101826")
    draw_debug_label(sheet, "CAT FISHING CLUB - SPRITE LIBRARY OVERVIEW (3X FR165 SCALE)", 20, 14, "#F5EBD3", scale=2)

    # Row 1: Character poses
    draw_debug_label(sheet, "CHARACTER POSES (78X72 PX)", 20, 42, "#B9D0E8", scale=2)
    x = 20
    for pose in ["cat_idle", "cat_fishing", "cat_blink", "cat_happy", "cat_sleeping", "cat_surprised"]:
        sp = groups["characters"][pose].scale(SCALE)
        sheet.fill_rect(x, 60, sp.w + 8, sp.h + 8, "#1B2E4B")
        sheet.draw_rect_outline(x, 60, sp.w + 8, sp.h + 8, "#33527D")
        sheet.blit(sp, x + 4, 64)
        draw_debug_label(sheet, pose.replace("cat_", ""), x + 4, 60 + sp.h + 12, "#F5EBD3", scale=1)
        x += sp.w + 20

    # Row 2: Boat & Fishing Objects
    draw_debug_label(sheet, "BOAT & FISHING GEAR", 20, 164, "#B9D0E8", scale=2)
    x = 20
    for obj in ["fishing_boat", "wooden_box", "fishing_rod", "fishing_float", "small_fish", "water_splash"]:
        sp = groups["fishing_objects"][obj].scale(SCALE)
        box_w = max(sp.w + 10, 64)
        box_h = 104
        sheet.fill_rect(x, 182, box_w, box_h, "#1B2E4B")
        sheet.draw_rect_outline(x, 182, box_w, box_h, "#33527D")
        sheet.blit(sp, x + (box_w - sp.w) // 2, 182 + (box_h - sp.h) // 2)
        draw_debug_label(sheet, obj.replace("fishing_", ""), x + 4, 182 + box_h + 6, "#F5EBD3", scale=1)
        x += box_w + 14

    # Row 3: 5 FPS Animation Burst Strip
    draw_debug_label(sheet, "5 FPS ANIMATION BURSTS (BLINK / FLOAT BOB / SPLASH / ROD BEND)", 20, 308, "#B9D0E8", scale=2)
    anim_items = [
        ("characters", "cat_blink_00"), ("characters", "cat_blink_01"), ("characters", "cat_blink_02"),
        ("fishing_objects", "fishing_float_bob_00"), ("fishing_objects", "fishing_float_bob_01"),
        ("fishing_objects", "fishing_float_bob_02"), ("fishing_objects", "fishing_float_bob_03"),
        ("fishing_objects", "water_splash_00"), ("fishing_objects", "water_splash_01"), ("fishing_objects", "water_splash_02"),
    ]
    x = 20
    for grp, nm in anim_items:
        sp = groups[grp][nm].scale(2)  # 2x preview to fit all frames side-by-side
        bw = sp.w + 8
        bh = 62
        sheet.fill_rect(x, 326, bw, bh, "#294B8B")
        sheet.draw_rect_outline(x, 326, bw, bh, "#568BD5")
        sheet.blit(sp, x + 4, 326 + (bh - sp.h) // 2)
        x += bw + 8

    # Row 4: Environmental Props
    draw_debug_label(sheet, "ENVIRONMENTAL PROPS", 20, 408, "#B9D0E8", scale=2)
    x = 20
    for nm, cv in groups["environment"].items():
        sp = cv.scale(SCALE)
        bw = max(sp.w + 10, 56)
        bh = 76
        sheet.fill_rect(x, 426, bw, bh, "#1B2E4B")
        sheet.draw_rect_outline(x, 426, bw, bh, "#33527D")
        sheet.blit(sp, x + (bw - sp.w) // 2, 426 + (bh - sp.h) // 2)
        draw_debug_label(sheet, nm[:10], x + 2, 426 + bh + 6, "#F5EBD3", scale=1)
        x += bw + 10

    # Row 5: Composed Background Layers preview (at 1.5x -> 195px wide)
    draw_debug_label(sheet, "LAYERED BACKGROUND PREVIEW (SKY + FOREST + SHORE + LAKE)", 20, 524, "#B9D0E8", scale=2)
    bg_comp = Canvas(130, 120)
    bg_comp.blit(groups["backgrounds"]["background_sky"], 0, 0)
    bg_comp.blit(groups["backgrounds"]["background_forest"], 0, 14)
    bg_comp.blit(groups["backgrounds"]["background_shoreline"], 0, 40)
    bg_comp.blit(groups["backgrounds"]["background_lake"], 0, 56)
    sheet.blit(bg_comp, 20, 544)
    sheet.draw_rect_outline(19, 543, 132, 122, "#568BD5")

    # Composed hero scene (boat + box + cat + rod + line + float) right next to it!
    hero = bg_comp.clone()
    hero.blit(groups["backgrounds"]["foreground_water_ripples"], 18, 76)
    hero.blit(groups["fishing_objects"]["wooden_box"], 31, 61)
    hero.blit(groups["characters"]["cat_fishing"], 41, 49)
    hero.blit(groups["fishing_objects"]["fishing_boat"], 21, 62)
    hero.blit(groups["fishing_objects"]["fishing_rod"], 59, 41)
    hero.blit(groups["fishing_objects"]["fishing_line"], 79, 42)
    hero.blit(groups["fishing_objects"]["fishing_float"], 88, 76)
    sheet.blit(hero, 174, 544)
    sheet.draw_rect_outline(173, 543, 132, 122, "#F2C94C")
    draw_debug_label(sheet, "1X SCENE COMPOSITION CHECK", 322, 560, "#F2C94C", scale=2)
    draw_debug_label(sheet, "CLEAN SILHOUETTE & ORIGINAL DESIGN", 322, 582, "#B9D0E8", scale=1)
    draw_debug_label(sheet, "ALL SPRITES <= 16 COLORS FOR FR165", 322, 594, "#B9D0E8", scale=1)

    overview_path = os.path.join(root_dir, "design", "previews", "spritesheet_overview.png")
    sheet.save_png(overview_path)
    return manifest_entries, overview_path


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    entries, ov = export_all_sprites(root)
    print(f"Exported {len(entries)} sprites. Overview: {ov}")
    max_col = max(e["colors"] for e in entries)
    print(f"Max colors in any sprite: {max_col}")
