# PRD: Cat Fishing Club

## Garmin Forerunner 165 Pixel-Art Watch Face

**Document status:** Draft\
**Product type:** Garmin Connect IQ Watch Face\
**Target device:** Garmin Forerunner 165\
**Display:** 390 × 390 px circular AMOLED\
**Primary visual reference:** User-provided pixel-art scene showing an
orange cat fishing from a small boat on a blue lake.

---

## 1. Product Overview

### 1.1 Product Name

**Cat Fishing Club**

### 1.2 Product Vision

Create a charming, nostalgic pixel-art watch face that feels like a tiny
scene from a cozy retro fishing game. The centerpiece is an orange cat
peacefully fishing from a small boat on a lake. The watch face combines
an atmospheric animated-looking game environment with clear, glanceable
smartwatch information.

The design should feel playful and handcrafted rather than like a
conventional digital dashboard. The fishing scene is the visual
identity; time and activity information must remain easy to read without
overwhelming it.

### 1.3 Design Direction

- Authentic 16-bit pixel art inspired by classic handheld and SNES-era
  games.
- Cozy outdoor fishing atmosphere.
- Deliberately chunky pixel clusters and crisp edges.
- Muted, slightly nostalgic colors with a bright blue lake.
- Cute character storytelling and small environmental details.
- A calm, cheerful mood rather than a busy arcade aesthetic.

### 1.4 Core Design Principle

**The cat and fishing scene are the hero. The watch data is the
supporting interface.**

---

## 2. Goals and Non-Goals

### 2.1 Goals

1.  Deliver a distinctive pixel-art watch face for Garmin Forerunner 165.
2.  Make the time immediately readable at a glance.
3.  Preserve the charm and composition of the fishing illustration.
4.  Display useful daily metrics such as steps, battery, heart rate, and
    date where supported.
5.  Use reusable, independently exportable art assets.
6.  Keep the implementation efficient for a smartwatch with limited
    memory and rendering resources.
7.  Provide a clean, maintainable Connect IQ project structure.

### 2.2 Non-Goals

- Building a full fishing game.
- Adding touch-based gameplay or complex menus.
- Providing live fishing, weather, or map services.
- Reproducing a copyrighted game, character, or existing artwork.
- Promising continuous animation if it would materially reduce battery
  life.
- Displaying every possible Garmin metric simultaneously.

---

## 3. Target Device and Technical Constraints

### 3.1 Target

- Garmin Forerunner 165.
- Circular AMOLED display.
- Design canvas: 390 × 390 pixels.
- Connect IQ watch face application.

### 3.2 Implementation Notes

- Use Garmin Connect IQ SDK and Monkey C.
- Confirm the exact device API level and supported APIs in the
  installed SDK.
- Use the Forerunner 165 device profile during simulator testing.
- Use supported Garmin system APIs for time, battery, steps, heart
  rate, and other available data.
- Do not assume that every metric is available in every watch state.
- Handle unavailable sensor values gracefully.
- Respect Garmin restrictions for watch-face update frequency and
  background execution.
- Prefer static or infrequently updated artwork. Avoid expensive
  full-screen redraws.
- Validate memory usage, image dimensions, color depth, and resource
  limits using the SDK tools.

### 3.3 Display Safety Area

- Keep essential text and icons comfortably inside the circular
  display boundary.
- Avoid placing small text near the extreme edge of the circle.
- Keep the central fishing scene visually balanced around the time and
  information areas.
- Test the layout on the actual 390 × 390 device profile, not only on
  a rectangular preview.

---

## 4. Visual Design Specification

### 4.1 Main Scene

Create a horizontal pixel-art fishing environment adapted to a circular
watch display.

**Foreground** - A small white fishing boat with a muted red or burgundy
trim. - A brown wooden storage box or boat interior. - A fishing rod
angled upward. - A small fishing float on the water. - Subtle ripples
around the boat.

**Main Character** - A cute orange tabby cat sitting inside the boat. -
The cat wears a small blue fishing hat. - The cat holds or operates a
fishing rod. - The character should have a recognizable silhouette at
small size. - Use a few expressive details: ears, tail, eyes, paws, and
stripes. - Keep the cat charming and readable rather than overly
detailed.

**Background** - Calm blue lake with horizontal pixel highlights. -
Distant grassy shoreline. - Dark green trees and bushes. - A warm
earth-toned bank or rock on one side. - Optional subtle sky strip,
depending on the final circular composition.

**Atmosphere** - Peaceful daytime fishing trip. - Soft nostalgic color
palette. - Small details should reward closer inspection without
competing with the time.

### 4.2 Composition Variants

Prepare at least three layout concepts:

**Layout A --- Full Fishing Scene** - The boat and cat occupy the middle
of the watch face. - The lake fills the lower and middle areas. - Time
appears in a clear upper region or a compact overlay. - Small data
fields are arranged around the scene.

**Layout B --- Scene with Top Time** - Large time at the top. - Cat and
boat centered below. - Date and compact metrics near the lower edge. -
Best option when time readability is the highest priority.

**Layout C --- Minimal Fishing Scene** - Smaller cat and boat
illustration. - More negative space for time and metrics. - Suitable for
users who prefer a cleaner watch face.

Select one primary layout after simulator review. Keep the other
compositions as optional design directions, not separate required
products.

### 4.3 Color Palette

Use a consistent palette with controlled contrast.

Role Suggested color Hex

---

Deep water / shadows Deep blue `#294B8B`
Main lake Lake blue `#568BD5`
Water highlights Pale blue `#8FC7F2`
Shore vegetation Forest green `#244D35`
Grass highlights Muted green `#79A85A`
Cat fur Warm orange `#D9853B`
Cat shadow Burnt orange `#A9562D`
Boat body Warm off-white `#E8E1D1`
Boat trim Muted burgundy `#8C4656`
Wooden details Medium brown `#805039`
Primary text Warm cream `#F5EBD3`
Secondary text Muted pale blue `#B9D0E8`

Colors may be adjusted during implementation to improve AMOLED
readability and visual balance.

---

## 5. Watch Face Information Architecture

### 5.1 Required Information

- Time: hours and minutes.
- Date: weekday and day of month.
- Battery percentage or battery icon.
- Daily step count.

### 5.2 Optional Information

- Heart rate, when available.
- Daily step-goal progress.
- Calories.
- Distance.
- Bluetooth or phone connection status, only if supported and useful.

### 5.3 Information Hierarchy

1.  Time --- highest priority.
2.  Cat fishing illustration --- primary visual feature.
3.  Date --- secondary priority.
4.  Steps and battery --- compact supporting information.
5.  Heart rate and other metrics --- optional.

### 5.4 Time Typography

- Use a bold bitmap-style font.
- Prefer clear, blocky numerals with consistent pixel width.
- Use a colon separator with enough spacing.
- Ensure digits remain legible at actual wrist-viewing distance.
- Avoid decorative fonts that reduce readability.

### 5.5 Suggested Layout

- Time: upper section, centered or slightly above center.
- Date: directly above or below the time in smaller bitmap text.
- Main scene: center of the display.
- Steps: compact lower-left or lower information area, pairing a clear
  running-shoe step icon with a clean horizontal gap (`≥ 6 px` / `2 art-px`)
  before the step count.
- Battery: compact lower-right or upper-right area, pairing the battery
  icon with a clear horizontal gap (`≥ 9 px` / `3 art-px`) before the
  battery percentage so the terminal nub never visually merges into the
  first digit.
- Heart rate: optional small indicator centered below, with a clear
  horizontal gap (`≥ 9 px`) between the heart icon and BPM value.

Do not place data over the cat's face, fishing rod, fishing float, or
other important scene details.

---

## 6. Asset Production Requirements

The art must be produced as a modular asset library, not only as one
flattened screenshot.

### 6.1 Character Sprites

Create separate transparent PNG sprites:

- `cat_idle.png`
- `cat_fishing.png`
- `cat_blink.png`
- `cat_happy.png`
- `cat_sleeping.png`
- `cat_surprised.png`

Character consistency requirements: - Same body proportions and color
palette across poses. - Clearly recognizable orange tabby markings. -
Consistent fishing hat. - Crisp pixel edges. - Transparent background. -
No baked-in text or watch UI.

### 6.2 Fishing Equipment and Boat

Create separate assets:

- `fishing_boat.png`
- `fishing_rod.png`
- `fishing_line.png`
- `fishing_float.png`
- `wooden_box.png`
- `small_fish.png`
- `water_splash.png`

### 6.3 Background Layers

Create independent layers:

- `background_forest.png`
- `background_shoreline.png`
- `background_lake.png`
- `foreground_water_ripples.png`
- `background_sky.png` (optional)

Backgrounds must not include the cat, boat, watch metrics, or clock.

### 6.4 Environmental Details

Create reusable transparent objects:

- `grass_cluster_01.png`
- `grass_cluster_02.png`
- `tree_cluster.png`
- `shore_rock.png`
- `water_ripple_small.png`
- `water_ripple_large.png`
- `floating_leaf.png`
- `cloud_pixel.png`
- `sparkle_pixel.png`

### 6.5 Garmin UI Icons

Create a consistent pixel icon set:

- `icon_steps.png`
- `icon_battery.png`
- `icon_heart_rate.png`
- `icon_calories.png`
- `icon_distance.png`
- `icon_date.png`
- `icon_alarm.png`
- `icon_bluetooth.png`

Icons must remain legible at small sizes and use the same pixel scale as
the scene (`3×` FR165 scale, `24×24 px` standard; `icon_steps` uses a clear
side-profile running shoe silhouette at `27×24 px` in high-contrast warm
orange & cream so it reads unmistakably over the deep-blue lake). Maintain
a clean `6–9 px` horizontal gap between every icon and its numeric value.

### 6.6 Progress Bar Assets

Create modular progress-bar elements:

- `step_goal_track.png`
- `step_goal_fill.png`
- `step_goal_complete.png`
- `goal_star.png`
- `goal_badge.png`

Requirements: - Track and fill must be separate. - The fill must be
stretchable or drawable programmatically. - Do not bake a fixed
percentage into the artwork. - Support empty, partial, and complete
states. - Provide a compact design suitable for the circular screen.

### 6.7 Typography

Create a bitmap-style typography system.

Required glyph coverage: - Digits `0–9`. - Uppercase and lowercase Latin
letters. - Colon, slash, percent, plus, minus, and basic punctuation.

Preferred deliverables: - `cat_fishing_display.ttf` if a usable font can
be generated. - `cat_fishing_small.ttf` if a secondary font is needed. -
`font_specimen.png`. - Character atlas and glyph mapping if using a
bitmap font.

The clock font must prioritize legibility over decorative complexity.

---

## 7. Animation and Character Behavior

Animations are a key enhancement that should make the watch face feel like a tiny living fishing game. Keep them short, charming, and intentionally limited so that the watch face remains readable and battery-conscious.

### 7.1 Animation Target: Short 5 FPS Bursts

- Target animation rate: **5 frames per second (5 FPS)**, equivalent to one frame every 200 milliseconds.
- Use 5 FPS only for short, event-driven animation bursts, not as a continuous always-on animation.
- Suggested burst duration: approximately 0.8–2.0 seconds, depending on the animation.
- Use small sprite-frame changes or localized redraws wherever possible.
- Keep the clock and essential information stable and readable during animation.
- Do not animate the entire background when only the cat, rod, float, or water needs to move.
- The 5 FPS target is a design goal, not a guarantee. Confirm that the Garmin Connect IQ APIs, watch-face execution model, device behavior, and power constraints permit the intended update cadence.
- If the platform does not allow 5 FPS updates in the relevant watch-face state, use the highest supported cadence or a small sequence of discrete visual states. Never attempt to bypass platform restrictions.

### 7.2 Suggested Animation Sequences

**A. Cat Idle / Blink**

- The cat remains seated in the boat.
- Briefly blink its eyes or move its tail.
- Duration: approximately 0.8–1.2 seconds.
- Trigger occasionally when the platform allows an update.

**B. Fishing Float Bob**

- The fishing float moves gently up and down by a few pixels.
- Add one or two small water-ripple frames.
- Duration: approximately 1.0–1.6 seconds.

**C. Fishing Rod Movement**

- The rod tip bends slightly and returns to its resting position.
- Keep the cat's body mostly static.
- Duration: approximately 0.8–1.2 seconds.

**D. Tiny Fish Splash**

- A small fish briefly appears near the float.
- Show a compact splash effect, then return to the normal fishing scene.
- Duration: approximately 0.8–1.2 seconds.
- This is a decorative animation and must not imply that a real fishing event has been detected.

**E. Happy Cat Reaction**

- The cat briefly raises its paws or changes to a happy expression.
- Optionally show a small sparkle or a few bubbles.
- Duration: approximately 1.0–1.6 seconds.
- May be used as a visual reward when the daily step goal is reached, if the relevant goal state is available.

**F. Night / Sleep State**

- Use a static sleepy-cat pose or a very subtle short blink.
- Avoid frequent animation at night.

### 7.3 Animation Triggers

Possible triggers, subject to SDK and platform limitations:

- A brief sequence when the watch face becomes active.
- A limited idle animation when updates are permitted.
- A decorative float or ripple sequence.
- A short reaction when daily step-goal completion is detected.
- A time-of-day scene or pose change.

Do not assume that a watch face can continuously detect screen interaction, exact wrist movement, a real fish catch, or a weather event unless a supported API or data source explicitly provides that information.

### 7.4 Frame and Asset Requirements

For each animated character or object:

- Export individual frames as separate transparent PNG files or as a documented sprite sheet.
- Use consistent canvas dimensions and anchor points across frames.
- Keep the pixel-art scale, palette, and silhouette consistent.
- Name frames sequentially, for example `cat_blink_00.png`, `cat_blink_01.png`, and `cat_blink_02.png`.
- Document the intended frame order, target 5 FPS timing, and total burst duration.
- Keep animation assets small and reuse static background layers.

### 7.5 Battery-Aware Behavior and Fallbacks

- Do not run continuous 5 FPS animation.
- Prefer short bursts with long idle periods.
- Avoid unnecessary full-screen redraws.
- Redraw only the smallest practical region when supported.
- Reuse cached or preloaded resources where appropriate.
- Respect Garmin's watch-face update frequency, low-power behavior, and background execution restrictions.
- Provide a static fallback for low-power states, unsupported update cadences, or unavailable animation execution.
- Test actual battery impact on a physical Forerunner 165; do not infer battery performance from the simulator alone.

The watch face must remain fully functional and visually attractive even when all animation is disabled.

## 8. Functional Requirements

ID Requirement Priority

---

FR-01 Display current time Must
FR-02 Display weekday and date Must
FR-03 Display battery status Must
FR-04 Display daily step count Must
FR-05 Display the cat fishing scene Must
FR-06 Display daily step-goal progress Should
FR-07 Display heart rate when available Could
FR-08 Support configurable data visibility Should
FR-09 Support selectable scene layout or background Could
FR-10 Provide graceful fallback for unavailable data Must
FR-11 Keep text within the circular safe area Must
FR-12 Use battery-conscious rendering Must

---

## 9. User Customization

If supported by the selected Connect IQ implementation, provide simple
settings:

- Show or hide heart rate.
- Show or hide step count.
- Show or hide battery percentage.
- Choose between 12-hour and 24-hour time format, using system
  preferences where appropriate.
- Choose a scene variant: daytime, evening, or night.
- Choose between full-scene and minimal layouts.

Avoid a large settings menu. The watch face should remain simple to
configure.

---

## 10. Project Structure

Suggested Connect IQ project organization:

```text
cat-fishing-club/
├── manifest.xml
├── monkey.jungle
├── source/
│   ├── CatFishingApp.mc
│   ├── CatFishingView.mc
│   ├── DataProvider.mc
│   ├── LayoutRenderer.mc
│   ├── AssetManager.mc
│   └── Settings.mc
├── resources/
│   ├── strings/
│   │   └── strings.xml
│   ├── drawables/
│   │   └── drawables.xml
│   ├── fonts/
│   └── layouts/
├── assets/
│   ├── characters/
│   ├── backgrounds/
│   ├── fishing_objects/
│   ├── environment/
│   ├── icons/
│   ├── progress_bars/
│   └── typography/
├── design/
│   ├── palette.md
│   ├── asset_manifest.md
│   ├── layout_spec.md
│   └── previews/
└── README.md
```

The final structure may be adapted to Garmin Connect IQ resource
conventions. Keep source files, design references, and runtime resources
clearly separated.

---

## 11. Performance and Quality Requirements

- The watch face must launch without errors on the Forerunner 165
  simulator.
- The time must remain readable in all supported layouts.
- The display must not clip essential information at the circular
  edges.
- Avoid unnecessary image duplication.
- Reuse assets where possible.
- Keep sprite dimensions appropriate to their rendered size.
- Avoid expensive per-second scene redraws unless required by the
  platform and justified.
- Handle missing or unavailable sensor values.
- Verify the application with the Connect IQ compiler and simulator.
- Test on physical hardware before release.
- Verify actual battery impact rather than assuming that an animation
  is inexpensive.

---

## 12. Testing and Acceptance Criteria

### Visual Testing

- [ ] Main cat is recognizable at normal watch size.
- [ ] Fishing rod, boat, and fishing float remain visually clear.
- [ ] Pixel edges are crisp and consistent.
- [ ] Colors look balanced on an AMOLED display.
- [ ] Clock numerals are immediately readable.
- [ ] No important content is clipped by the circular boundary.
- [ ] UI does not obscure the character.
- [ ] `icon_steps` reads clearly as a running/step icon at wrist distance.
- [ ] Battery icon, step icon, and heart-rate icon each maintain a clean `6–9 px` gap from their numeric values.

### Animation Testing

- [ ] Short animation bursts target 5 FPS (200 ms per frame) where the platform permits.
- [ ] Animation bursts are brief and event-driven rather than continuously running.
- [ ] Cat, fishing rod, float, and splash animations use consistent frame dimensions and anchor points.
- [ ] Clock and essential metrics remain readable during animation.
- [ ] Static fallback works when animation is unavailable or restricted.
- [ ] Animation behavior and battery impact are tested on a physical Forerunner 165.

### Functional Testing

- [ ] Current time is correct.
- [ ] 12-hour and 24-hour formats work as intended.
- [ ] Date and weekday update correctly.
- [ ] Battery information is displayed correctly.
- [ ] Step count updates when data is available.
- [ ] Optional heart-rate data handles unavailable states gracefully.
- [ ] Progress bar reflects the configured daily goal.
- [ ] Settings persist as expected.

### Device and Performance Testing

- [ ] Builds for Garmin Forerunner 165.
- [ ] Runs in the Forerunner 165 simulator.
- [ ] Runs on a physical Forerunner 165.
- [ ] Uses supported Connect IQ APIs.
- [ ] No excessive redraw or unnecessary background work.
- [ ] Memory and resource usage remain within device limits.

---

## 13. Development Milestones

### Milestone 1 --- Visual Foundation

- Finalize the color palette.
- Create the main cat character.
- Create boat, rod, lake, and shoreline assets.
- Produce three watch-face layout previews.

### Milestone 2 --- Asset Library

- Export separated sprites.
- Create background layers.
- Create Garmin UI icons.
- Create progress-bar assets.
- Prepare typography and glyph mapping.

### Milestone 3 --- Functional Watch Face

- Set up the Connect IQ project.
- Implement time and date.
- Implement battery and step data.
- Render the fishing scene and UI.
- Add settings and fallback states.

### Milestone 4 --- Polish and Optimization

- Test readability.
- Refine circular composition.
- Optimize assets and redraw behavior.
- Test on simulator and physical hardware.

### Milestone 5 --- Release Preparation

- Create store screenshots.
- Write app description.
- Verify device compatibility.
- Prepare final build and documentation.

---

## 14. Final Deliverables

The completed project must include:

1.  A working Garmin Connect IQ watch-face project for Forerunner 165.
2.  A complete pixel-art cat character sprite collection.
3.  Separate boat, fishing rod, fishing float, and fish assets.
4.  Layered lake, shoreline, and forest backgrounds.
5.  A reusable environmental object library.
6.  A pixel-art Garmin icon pack.
7.  Modular daily step-goal progress bars.
8.  A readable bitmap-style typography system or documented font
    alternative.
9.  At least one polished 390 × 390 circular watch-face composition.
10. Source code, asset documentation, and setup instructions.

## 15. Final Creative Direction

The final result should look like a screenshot from a charming retro
fishing game:

A little orange cat wearing a blue fishing hat sits in a tiny white
boat, quietly fishing on a bright blue lake. A small float bobs on the
water, trees and grass line the distant shore, and tiny environmental
details bring the scene to life.

The watch face should feel peaceful, funny, nostalgic, and personal.

**The desired feeling: a tiny cozy fishing adventure that lives on your
wrist.**
