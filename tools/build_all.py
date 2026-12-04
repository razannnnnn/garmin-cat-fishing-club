"""One-command asset pipeline rebuild for Cat Fishing Club (Garmin FR165)."""

import os
from palette import build_palette_outputs
from build_fonts import build_fonts_and_specimen
from build_previews import build_all_previews_and_manifest
from build_drawables_xml import build_drawables_xml
from build_multidevice import build_multidevice_resources

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    build_palette_outputs(root)
    build_fonts_and_specimen(root)
    gal, th, man, aod = build_all_previews_and_manifest(root)
    dxml, dcnt = build_drawables_xml(root)
    multi = build_multidevice_resources(root)
    print("All Cat Fishing Club multi-device assets rebuilt successfully!")
    print(f"  Layouts preview : {gal}")
    print(f"  Themes preview  : {th}")
    print(f"  Multi-device    : {multi}")
    print(f"  Asset manifest  : {man}")
    print(f"  Drawables XML   : {dxml} ({dcnt} indexed bitmaps)")
    print(f"  AOD lit pixels  : {aod:.2f}%")
