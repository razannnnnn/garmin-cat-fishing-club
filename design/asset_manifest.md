# Asset Manifest — Cat Fishing Club (Garmin Forerunner 165)

- **Target Device:** Garmin Forerunner 165 (`fr165` / `fr165m`, `390 × 390` circular AMOLED)
- **Art Scale:** `130 × 130` art-px grid scaled **`3×`** nearest-neighbor (source `1×` archived in `assets/_src_1x/`)
- **Total Exported PNG Assets:** 71 modular sprites/icons + 2 Garmin BMFont packs (`.fnt` + `.png`)
- **Total PNG Disk Size:** 25,511 bytes (~24.9 KB)
- **AMOLED AOD Lit Pixel Ratio:** `5.65%` (aman di bawah batas burn-in 10%!)

## Scene Anchor Coordinates (Layout B — Primary)

| Asset | Art Coord (`1×`) | FR165 Coord (`3×`) | Notes |
|---|---|---|---|
| `background_sky` | `(0, 0)` | `(0, 0)` | Full width top sky strip |
| `background_forest` | `(0, 12)` | `(0, 36)` | Dark forest canopy behind top clock |
| `background_shoreline` | `(0, 38)` | `(0, 114)` | Grassy shoreline & warm right bank |
| `background_lake` | `(0, 54)` | `(0, 162)` | Layered blue lake down to bottom |
| `foreground_water_ripples` | `(19, 76)` | `(57, 228)` | Boat wake & shadow |
| `wooden_box` | `(32, 61)` | `(96, 183)` | Tackle box inside boat |
| `cat_*` (all poses/frames) | `(42, 49)` | `(126, 147)` | Unified `78×72` canvas & anchor |
| `fishing_boat` | `(22, 62)` | `(66, 186)` | Hull rendered over lower cat & box |
| `fishing_rod*` | `(60, 41)` | `(180, 123)` | Angled bamboo rod + bend frames |
| `fishing_line` | `(80, 42)` | `(240, 126)` | Connects rod tip cleanly to bobber |
| `fishing_float*` | `(89, 76)` | `(267, 228)` | Bobbing red/cream float |
| `water_splash*` | `(88, 68)` | `(264, 204)` | Optional fish-splash burst |
| `small_fish` | `(100, 65)` | `(300, 195)` | Optional leaping sunfish |

## 5 FPS Animation Burst Sequences (200 ms/frame)

| Sequence | Frames | Duration | Trigger |
|---|---|---|---|
| Cat Blink | `cat_blink_00 -> 01 -> 02 -> 01 -> 00` | 1.0 s | Occasional high-power idle |
| Cat Tail Sway | `cat_tail_00 -> 01 -> 00 -> 02 -> 00` | 1.0 s | Subtle idle movement |
| Float Bob | `fishing_float_bob_00 -> 01 -> 02 -> 03 -> 00` | 1.0 s | Decorative water bob |
| Rod Bend | `fishing_rod_bend_00 -> 01 -> 02 -> 01 -> 00` | 1.0 s | Synced with float dip |
| Tiny Splash | `water_splash_00 -> 01 -> 02` (+ `small_fish`) | 0.8 s | Occasional decorative splash |
| Happy Goal | `cat_happy_00 -> 01 -> 02 -> 03 -> 00` | 1.0 s | Daily step goal reached |

## Complete Asset Inventory

| Category | Asset | Path | `1×` Grid | `3×` FR165 (`px`) | Colors | PNG Size |
|---|---|---|---|---|---|---|
| characters | `cat_idle` | `assets/characters/cat_idle.png` | `26×24` | `78×72` | 10 | 475 B |
| characters | `cat_fishing` | `assets/characters/cat_fishing.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_blink` | `assets/characters/cat_blink.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_happy` | `assets/characters/cat_happy.png` | `26×24` | `78×72` | 11 | 494 B |
| characters | `cat_sleeping` | `assets/characters/cat_sleeping.png` | `26×24` | `78×72` | 11 | 483 B |
| characters | `cat_surprised` | `assets/characters/cat_surprised.png` | `26×24` | `78×72` | 11 | 477 B |
| characters | `cat_blink_00` | `assets/characters/cat_blink_00.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_blink_01` | `assets/characters/cat_blink_01.png` | `26×24` | `78×72` | 10 | 478 B |
| characters | `cat_blink_02` | `assets/characters/cat_blink_02.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_happy_00` | `assets/characters/cat_happy_00.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_happy_01` | `assets/characters/cat_happy_01.png` | `26×24` | `78×72` | 11 | 494 B |
| characters | `cat_happy_02` | `assets/characters/cat_happy_02.png` | `26×24` | `78×72` | 11 | 516 B |
| characters | `cat_happy_03` | `assets/characters/cat_happy_03.png` | `26×24` | `78×72` | 11 | 494 B |
| characters | `cat_tail_00` | `assets/characters/cat_tail_00.png` | `26×24` | `78×72` | 10 | 473 B |
| characters | `cat_tail_01` | `assets/characters/cat_tail_01.png` | `26×24` | `78×72` | 10 | 490 B |
| characters | `cat_tail_02` | `assets/characters/cat_tail_02.png` | `26×24` | `78×72` | 10 | 469 B |
| fishing_objects | `fishing_boat` | `assets/fishing_objects/fishing_boat.png` | `52×18` | `156×54` | 8 | 318 B |
| fishing_objects | `wooden_box` | `assets/fishing_objects/wooden_box.png` | `16×10` | `48×30` | 5 | 185 B |
| fishing_objects | `fishing_rod` | `assets/fishing_objects/fishing_rod.png` | `24×30` | `72×90` | 8 | 295 B |
| fishing_objects | `fishing_rod_bend_00` | `assets/fishing_objects/fishing_rod_bend_00.png` | `24×30` | `72×90` | 8 | 295 B |
| fishing_objects | `fishing_rod_bend_01` | `assets/fishing_objects/fishing_rod_bend_01.png` | `24×30` | `72×90` | 8 | 291 B |
| fishing_objects | `fishing_rod_bend_02` | `assets/fishing_objects/fishing_rod_bend_02.png` | `24×30` | `72×90` | 8 | 290 B |
| fishing_objects | `fishing_line` | `assets/fishing_objects/fishing_line.png` | `20×42` | `60×126` | 1 | 211 B |
| fishing_objects | `fishing_float` | `assets/fishing_objects/fishing_float.png` | `16×12` | `48×36` | 6 | 203 B |
| fishing_objects | `fishing_float_bob_00` | `assets/fishing_objects/fishing_float_bob_00.png` | `16×12` | `48×36` | 6 | 203 B |
| fishing_objects | `fishing_float_bob_01` | `assets/fishing_objects/fishing_float_bob_01.png` | `16×12` | `48×36` | 6 | 197 B |
| fishing_objects | `fishing_float_bob_02` | `assets/fishing_objects/fishing_float_bob_02.png` | `16×12` | `48×36` | 5 | 185 B |
| fishing_objects | `fishing_float_bob_03` | `assets/fishing_objects/fishing_float_bob_03.png` | `16×12` | `48×36` | 6 | 198 B |
| fishing_objects | `small_fish` | `assets/fishing_objects/small_fish.png` | `13×9` | `39×27` | 5 | 179 B |
| fishing_objects | `water_splash` | `assets/fishing_objects/water_splash.png` | `18×14` | `54×42` | 2 | 194 B |
| fishing_objects | `water_splash_00` | `assets/fishing_objects/water_splash_00.png` | `18×14` | `54×42` | 2 | 156 B |
| fishing_objects | `water_splash_01` | `assets/fishing_objects/water_splash_01.png` | `18×14` | `54×42` | 2 | 194 B |
| fishing_objects | `water_splash_02` | `assets/fishing_objects/water_splash_02.png` | `18×14` | `54×42` | 1 | 168 B |
| backgrounds | `background_sky` | `assets/backgrounds/background_sky.png` | `130×36` | `390×108` | 2 | 465 B |
| backgrounds | `background_forest` | `assets/backgrounds/background_forest.png` | `130×36` | `390×108` | 5 | 1161 B |
| backgrounds | `background_shoreline` | `assets/backgrounds/background_shoreline.png` | `130×18` | `390×54` | 7 | 555 B |
| backgrounds | `background_lake` | `assets/backgrounds/background_lake.png` | `130×78` | `390×234` | 6 | 1075 B |
| backgrounds | `foreground_water_ripples` | `assets/backgrounds/foreground_water_ripples.png` | `60×8` | `180×24` | 4 | 202 B |
| environment | `grass_cluster_01` | `assets/environment/grass_cluster_01.png` | `11×7` | `33×21` | 3 | 154 B |
| environment | `grass_cluster_02` | `assets/environment/grass_cluster_02.png` | `9×6` | `27×18` | 3 | 134 B |
| environment | `tree_cluster` | `assets/environment/tree_cluster.png` | `20×22` | `60×66` | 5 | 297 B |
| environment | `shore_rock` | `assets/environment/shore_rock.png` | `14×9` | `42×27` | 3 | 170 B |
| environment | `water_ripple_small` | `assets/environment/water_ripple_small.png` | `12×4` | `36×12` | 2 | 108 B |
| environment | `water_ripple_large` | `assets/environment/water_ripple_large.png` | `20×5` | `60×15` | 2 | 132 B |
| environment | `floating_leaf` | `assets/environment/floating_leaf.png` | `9×5` | `27×15` | 4 | 132 B |
| environment | `cloud_pixel` | `assets/environment/cloud_pixel.png` | `22×9` | `66×27` | 2 | 162 B |
| environment | `sparkle_pixel` | `assets/environment/sparkle_pixel.png` | `7×7` | `21×21` | 3 | 121 B |
| backgrounds/evening | `evening_background_sky` | `assets/backgrounds/evening/background_sky.png` | `130×36` | `390×108` | 2 | 465 B |
| backgrounds/evening | `evening_background_forest` | `assets/backgrounds/evening/background_forest.png` | `130×36` | `390×108` | 5 | 1160 B |
| backgrounds/evening | `evening_background_shoreline` | `assets/backgrounds/evening/background_shoreline.png` | `130×18` | `390×54` | 7 | 560 B |
| backgrounds/evening | `evening_background_lake` | `assets/backgrounds/evening/background_lake.png` | `130×78` | `390×234` | 6 | 1072 B |
| backgrounds/evening | `evening_foreground_water_ripples` | `assets/backgrounds/evening/foreground_water_ripples.png` | `60×8` | `180×24` | 4 | 200 B |
| backgrounds/night | `night_background_sky` | `assets/backgrounds/night/background_sky.png` | `130×36` | `390×108` | 2 | 465 B |
| backgrounds/night | `night_background_forest` | `assets/backgrounds/night/background_forest.png` | `130×36` | `390×108` | 5 | 1159 B |
| backgrounds/night | `night_background_shoreline` | `assets/backgrounds/night/background_shoreline.png` | `130×18` | `390×54` | 7 | 554 B |
| backgrounds/night | `night_background_lake` | `assets/backgrounds/night/background_lake.png` | `130×78` | `390×234` | 6 | 1078 B |
| backgrounds/night | `night_foreground_water_ripples` | `assets/backgrounds/night/foreground_water_ripples.png` | `60×8` | `180×24` | 4 | 199 B |
| icons | `icon_steps` | `assets/icons/icon_steps.png` | `9×8` | `27×24` | 5 | 143 B |
| icons | `icon_battery` | `assets/icons/icon_battery.png` | `8×8` | `24×24` | 3 | 117 B |
| icons | `icon_heart_rate` | `assets/icons/icon_heart_rate.png` | `8×8` | `24×24` | 3 | 134 B |
| icons | `icon_calories` | `assets/icons/icon_calories.png` | `8×8` | `24×24` | 4 | 150 B |
| icons | `icon_distance` | `assets/icons/icon_distance.png` | `8×8` | `24×24` | 3 | 138 B |
| icons | `icon_date` | `assets/icons/icon_date.png` | `8×8` | `24×24` | 3 | 125 B |
| icons | `icon_alarm` | `assets/icons/icon_alarm.png` | `8×8` | `24×24` | 2 | 129 B |
| icons | `icon_bluetooth` | `assets/icons/icon_bluetooth.png` | `8×8` | `24×24` | 2 | 124 B |
| icons | `launcher_icon` | `assets/icons/launcher_icon.png` | `18×18` | `54×54` | 14 | 361 B |
| progress_bars | `step_goal_track` | `assets/progress_bars/step_goal_track.png` | `52×7` | `156×21` | 4 | 174 B |
| progress_bars | `step_goal_fill` | `assets/progress_bars/step_goal_fill.png` | `4×3` | `12×9` | 3 | 93 B |
| progress_bars | `step_goal_complete` | `assets/progress_bars/step_goal_complete.png` | `52×7` | `156×21` | 7 | 206 B |
| progress_bars | `goal_star` | `assets/progress_bars/goal_star.png` | `9×9` | `27×27` | 3 | 154 B |
| progress_bars | `goal_badge` | `assets/progress_bars/goal_badge.png` | `13×13` | `39×39` | 4 | 213 B |

## Typography Assets
- `assets/typography/cat_fishing_display.fnt` + `.png` (mirrored to `resources/fonts/`)
- `assets/typography/cat_fishing_small.fnt` + `.png` (mirrored to `resources/fonts/`)
- `assets/typography/font_specimen.png` & `assets/typography/glyph_map.md`
