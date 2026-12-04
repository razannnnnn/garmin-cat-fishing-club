# Arsitektur & Struktur Folder — Cat Fishing Club (Garmin FR165)

```text
Garmin-Cat-Fishing-Club/
├── manifest.xml                  # Manifest Connect IQ (target fr165 & fr165m, API 5.2)
├── monkey.jungle                 # Konfigurasi build Connect IQ & resource paths
├── README.md                     # Panduan cepat build, unit test, dan simulator FR165
├── PRD.md                        # Product Requirements Document
├── source/                       # Kode Monkey C (Ponytail: 5 file ramping, tanpa bloat)
│   ├── CatFishingApp.mc          # Entry point Application.AppBase + getSettingsView()
│   ├── CatFishingSettings.mc     # Menu Settings on-watch (WatchUi.Menu2 + ToggleMenuItem)
│   ├── CatFishingView.mc         # WatchUi.WatchFace: render layout A/B/C, AOD, burst 5 FPS
│   ├── DataSnapshot.mc           # Pure logic & data provider (time, date, steps, HR, battery, theme, AOD shift)
│   └── SceneResources.mc         # Lazy-loading cache font & bitmap 4-bit per tema aktif
├── tests/
│   └── WatchFaceTests.mc         # Unit tests (:test) untuk seluruh logika non-trivial DataSnapshot
├── resources/                    # Resource dasar (round-390x390, EN, fonts, settings)
│   ├── drawables/drawables.xml   # 51 bitmap 4-bit indexed (dithering="none")
│   ├── fonts/                    # FontClock 40x60 (4x) & FontSmall 15x21 (3x)
│   ├── settings/                 # properties.xml & settings.xml
│   └── strings/strings.xml       # English strings
├── resources-ind/                # Lokalisasi native Connect IQ Bahasa Indonesia
├── resources-round-416x416/      # Override background panoramik 420px (FR265, Epix 2, Fenix 8 43mm, Venu 2)
├── resources-round-454x454/      # Override background panoramik 456px + FontClock 50x75 (5x) (FR965/970, Fenix 8 47mm, Venu 3)
├── assets/                       # Library aset pixel-art modular (3x FR165 + _src_1x)
│   ├── backgrounds/              # Daytime + evening/ + night/
│   ├── characters/               # 6 pose + frame animasi 5 FPS
│   ├── environment/              # Props alam transparan
│   ├── fishing_objects/          # Perahu, kotak kayu, joran, tali, pelampung, ikan, splash
│   ├── icons/                    # 8 ikon Garmin UI + launcher_icon 54x54
│   ├── progress_bars/            # Track, fill tile, complete, star, badge
│   ├── typography/               # BMFont + font_specimen.png + glyph_map.md
│   └── _src_1x/                  # Arsip sumber pixel-art 1x (130x130 grid)
├── design/                       # Dokumentasi desain, palet, manifest aset & preview 390x390
│   ├── layout_spec.md
│   ├── palette.md / palette.json
│   ├── asset_manifest.md
│   └── previews/
├── docs/                         # Dokumentasi teknis & algoritma pemrograman
│   ├── PROGRAMMING_PLAN.md
│   └── ARCHITECTURE.md
├── tools/                        # Pipeline generator aset pixel-art (pure Python)
│   ├── build_all.py
│   ├── build_drawables_xml.py    # Ekstrak palet persis per PNG -> 4-bit drawables.xml
│   ├── pixel_engine.py
│   ├── palette.py
│   ├── build_sprites.py
│   ├── build_fonts.py
│   └── build_icons.py
└── bin/                          # Output build terkompilasi (.prg & .iq untuk fr165/fr165m)
```

---

## Ringkasan Aliran Data (Runtime)

1. `CatFishingApp` membuat `CatFishingView` dan meneruskan `onSettingsChanged()` agar perubahan pengaturan langsung me-refresh tema/layout.
2. `CatFishingView.onLayout()` menginisialisasi `SceneResources` dan memuat font serta sprite inti sekali saja (menghindari alokasi ulang per frame).
3. Pada setiap `onUpdate(dc)`:
   - Cek mode AMOLED (`DISPLAY_MODE_OFF` / `LOW_POWER` / `_isSleeping`).
   - Mode **AOD**: render hanya teks redup + mini bobber dengan pixel-shift anti burn-in.
   - Mode **Active**: ambil snapshot dari `DataSnapshot.collect()`, pastikan layer background tema aktif ter-load via `SceneResources.ensureTheme()`, lalu gambar scene + progress bar + metrik dengan jarak ikon-ke-nilai `6–9 px`.
4. `onExitSleep()` memulai burst animasi 5 FPS singkat (maks 1.0 detik, non-aktif di mode malam) dan `onEnterSleep()` langsung menghentikan timer.

---

## Strategi Memori FR165 (Batas 128 KB RAM)

- Semua sprite berdimensi rapat (*tightly cropped*) dengan **≤ 11 warna** dan dipacking tanpa dithering (`dithering="none"`) + `<palette>` eksplisit di `resources/drawables/drawables.xml`.
- Layer background `Daytime`, `Evening`, dan `Night` **tidak dimuat bersamaan**; hanya tema aktif yang ada di `SceneResources`.
- Frame animasi opsional (`blink`, `bob`, `splash`, `happy`) memanfaatkan referensi bitmap di Graphics Pool FR165 (API 5.2) sehingga heap aplikasi tetap sangat lega.
