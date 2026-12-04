"""
Generates memory-optimized resources/drawables/drawables.xml for Garmin FR165
with exact per-bitmap <palette> blocks (4-bit indexed, dithering="none")
directly from the production PNGs in assets/.
"""

import os
import struct
import zlib

DRAWABLES = [
    ("LauncherIcon", "assets/icons/launcher_icon.png"),
    # Daytime backgrounds
    ("BgDaySky", "assets/backgrounds/background_sky.png"),
    ("BgDayForest", "assets/backgrounds/background_forest.png"),
    ("BgDayShore", "assets/backgrounds/background_shoreline.png"),
    ("BgDayLake", "assets/backgrounds/background_lake.png"),
    ("BgDayRipples", "assets/backgrounds/foreground_water_ripples.png"),
    # Evening backgrounds
    ("BgEveSky", "assets/backgrounds/evening/background_sky.png"),
    ("BgEveForest", "assets/backgrounds/evening/background_forest.png"),
    ("BgEveShore", "assets/backgrounds/evening/background_shoreline.png"),
    ("BgEveLake", "assets/backgrounds/evening/background_lake.png"),
    ("BgEveRipples", "assets/backgrounds/evening/foreground_water_ripples.png"),
    # Night backgrounds
    ("BgNightSky", "assets/backgrounds/night/background_sky.png"),
    ("BgNightForest", "assets/backgrounds/night/background_forest.png"),
    ("BgNightShore", "assets/backgrounds/night/background_shoreline.png"),
    ("BgNightLake", "assets/backgrounds/night/background_lake.png"),
    ("BgNightRipples", "assets/backgrounds/night/foreground_water_ripples.png"),
    # Environment accents
    ("EnvCloud", "assets/environment/cloud_pixel.png"),
    ("EnvRock", "assets/environment/shore_rock.png"),
    ("EnvLeaf", "assets/environment/floating_leaf.png"),
    ("EnvRippleSmall", "assets/environment/water_ripple_small.png"),
    # Boat & fishing gear + 5 FPS frames
    ("ObjBoat", "assets/fishing_objects/fishing_boat.png"),
    ("ObjBox", "assets/fishing_objects/wooden_box.png"),
    ("ObjLine", "assets/fishing_objects/fishing_line.png"),
    ("ObjFish", "assets/fishing_objects/small_fish.png"),
    ("ObjRod0", "assets/fishing_objects/fishing_rod_bend_00.png"),
    ("ObjRod1", "assets/fishing_objects/fishing_rod_bend_01.png"),
    ("ObjRod2", "assets/fishing_objects/fishing_rod_bend_02.png"),
    ("ObjFloat0", "assets/fishing_objects/fishing_float_bob_00.png"),
    ("ObjFloat1", "assets/fishing_objects/fishing_float_bob_01.png"),
    ("ObjFloat2", "assets/fishing_objects/fishing_float_bob_02.png"),
    ("ObjFloat3", "assets/fishing_objects/fishing_float_bob_03.png"),
    ("ObjSplash0", "assets/fishing_objects/water_splash_00.png"),
    ("ObjSplash1", "assets/fishing_objects/water_splash_01.png"),
    ("ObjSplash2", "assets/fishing_objects/water_splash_02.png"),
    # Character poses + 5 FPS frames
    ("CatFishing", "assets/characters/cat_fishing.png"),
    ("CatSleeping", "assets/characters/cat_sleeping.png"),
    ("CatSurprised", "assets/characters/cat_surprised.png"),
    ("CatBlink1", "assets/characters/cat_blink_01.png"),
    ("CatBlink2", "assets/characters/cat_blink_02.png"),
    ("CatTail1", "assets/characters/cat_tail_01.png"),
    ("CatTail2", "assets/characters/cat_tail_02.png"),
    ("CatHappy1", "assets/characters/cat_happy_01.png"),
    ("CatHappy2", "assets/characters/cat_happy_02.png"),
    ("CatHappy3", "assets/characters/cat_happy_03.png"),
    # UI icons & modular progress bar
    ("IconSteps", "assets/icons/icon_steps.png"),
    ("IconBattery", "assets/icons/icon_battery.png"),
    ("IconHeartRate", "assets/icons/icon_heart_rate.png"),
    ("BarTrack", "assets/progress_bars/step_goal_track.png"),
    ("BarFill", "assets/progress_bars/step_goal_fill.png"),
    ("BarComplete", "assets/progress_bars/step_goal_complete.png"),
    ("GoalStar", "assets/progress_bars/goal_star.png"),
]


def inspect_png_palette(path):
    """Read RGBA PNG (filter 0, produced by pixel_engine.py) -> (sorted_hex_list, has_alpha)."""
    with open(path, "rb") as f:
        data = f.read()
    pos = 8
    w = h = 0
    idat = bytearray()
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            w, h = struct.unpack(">II", chunk[:8])
        elif ctype == b"IDAT":
            idat.extend(chunk)
    raw = zlib.decompress(bytes(idat))
    colors = set()
    has_trans = False
    stride = 1 + w * 4
    for y in range(h):
        row = y * stride + 1
        for x in range(w):
            i = row + x * 4
            r, g, b, a = raw[i], raw[i + 1], raw[i + 2], raw[i + 3]
            if a == 0:
                has_trans = True
            else:
                colors.add(f"{r:02X}{g:02X}{b:02X}")
    return sorted(colors), has_trans


def build_drawables_xml(root_dir):
    lines = ["<drawables>"]
    for bmp_id, rel_path in DRAWABLES:
        abs_path = os.path.join(root_dir, rel_path.replace("/", os.sep))
        colors, has_trans = inspect_png_palette(abs_path)
        xml_rel = "../../" + rel_path
        disable_tr = "false" if has_trans else "true"
        lines.append(f'    <bitmap id="{bmp_id}" filename="{xml_rel}" dithering="none">')
        lines.append(f'        <palette disableTransparency="{disable_tr}">')
        for hx in colors:
            lines.append(f"            <color>{hx}</color>")
        lines.append("        </palette>")
        lines.append("    </bitmap>")
    lines.append("</drawables>")
    out_path = os.path.join(root_dir, "resources", "drawables", "drawables.xml")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return out_path, len(DRAWABLES)


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p, n = build_drawables_xml(root)
    print(f"Generated {p} with {n} indexed-palette bitmaps.")
