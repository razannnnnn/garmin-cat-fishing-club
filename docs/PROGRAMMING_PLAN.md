# Programming & Algorithm Plan — Cat Fishing Club (Garmin FR165)

Dokumen ini merancang arsitektur, algoritma runtime, disiplin **Ponytail (`full`)**, referensi API **Garmin Connect IQ (via Context7 MCP + SDK 9.3.0)**, dan strategi verifikasi **REA MCP** untuk watch face **Cat Fishing Club** pada **Garmin Forerunner 165 (`fr165` / `fr165m`)**.

---

## 1. Filosofi Ponytail (`full` mode) dalam Implementasi

Prinsip Ponytail yang diterapkan secara konkret di proyek ini:

1. **Solusi terkecil yang menyelesaikan seluruh kebutuhan PRD:**
   - Menggabungkan logika data, formatting, dan pembacaan `Application.Properties` ke modul murni `DataSnapshot.mc` (tanpa class wrapper `Settings.mc` atau `LayoutRenderer.mc` berlapis yang hanya meneruskan nilai).
   - Total hanya **4 file sumber produksi** (`CatFishingApp.mc`, `DataSnapshot.mc`, `SceneResources.mc`, `CatFishingView.mc`) + **1 file unit test** (`tests/WatchFaceTests.mc`).
2. **Memakai fitur platform secara langsung:**
   - Menggunakan `WatchUi.loadResource` (`BitmapReference` di Graphics Pool pada API 5.2), `Application.Properties.getValue`, `ActivityMonitor.getInfo()`, `System.getSystemStats()`, dan `dc.drawBitmap` langsung tanpa off-screen `BufferedBitmap` penuh yang berisiko memicu OOM di heap 128 KB.
3. **Yang sengaja di-skip (YAGNI):**
   - Tidak ada custom layout XML engine dinamis (koordinat FR165 `390×390` sudah terkunci di `design/layout_spec.md`).
   - Tidak ada animasi loop kontinu (melanggar aturan baterai PRD §7.5 & sleep mode Connect IQ).
   - Tidak ada multi-resolution qualifier selain `fr165`/`fr165m` dulu (ditandai komentar `shortcut:` di kode).
4. **Tidak pernah memotong keamanan & keandalan:**
   - Validasi null/unavailable pada semua sensor (`steps`, `stepGoal`, `currentHeartRate`, `battery`, `Properties`).
   - Perlindungan AMOLED burn-in (mode AOD `< 10%` piksel + pixel-shift per menit).
   - Self-check unit test `(:test)` untuk seluruh logika pemformatan, clamping progress bar, routing tema, dan fallback sensor.

---

## 2. Referensi API Resmi (Context7 MCP `/websites/developer_garmin_connect-iq`)

| Area | API Connect IQ Terverifikasi | Perilaku di FR165 (API 5.2) |
|---|---|---|
| Lifecycle & Sleep | `WatchUi.WatchFace` (`onEnterSleep`, `onExitSleep`, `onUpdate`) | Timer & animasi hanya boleh berjalan antara `onExitSleep` dan `onEnterSleep`; saat sleep update maksimal 1×/menit |
| AMOLED Burn-In | `DeviceSettings has :requiresBurnInProtection`, `System.getDisplayMode()` (`DISPLAY_MODE_HIGH_POWER`, `LOW_POWER`, `OFF`) | Wajib latar `#000000`, <10% piksel menyala, dan geser posisi saat low-power |
| Bitmap Packing | `drawables.xml` dengan `dithering="none"` + `<palette disableTransparency="...">` | Menekan bit-depth ke 4-bit (≤16 warna) & menyimpan bitmap di Graphics Pool (`BitmapReference`) |
| Activity & HR | `ActivityMonitor.getInfo()` (`steps`, `stepGoal`), `Activity.getActivityInfo().currentHeartRate`, `ActivityMonitor.getHeartRateHistory(1, true)` | Semua field bisa `null` atau `INVALID_HR_SAMPLE`; wajib fallback aman |
| Settings | `Application.Properties.getValue(key)` + `AppBase.onSettingsChanged()` | Membaca pengaturan pengguna secara langsung tanpa boilerplate penyimpanan manual |
| Unit Testing | Anotasi `(:test)` + `Toybox.Test` (`Test.assertEqual`, `Test.assert`) | Kompilasi & verifikasi logika inti lewat flag `--unit-test` |

---

## 3. Algoritma Inti Watch Face

### 3.1 Display Mode & State Machine

```mermaid
stateDiagram-v2
    [*] --> HighPower: onShow / onExitSleep
    HighPower --> BurstAnim: Day/Evening or GoalReached (200ms x 5 ticks)
    BurstAnim --> HighPowerIdle: tick >= 5 (timer.stop)
    HighPower --> LowPowerAOD: onEnterSleep / DISPLAY_MODE_LOW_POWER
    BurstAnim --> LowPowerAOD: onEnterSleep (timer.stop segera!)
    LowPowerAOD --> HighPower: onExitSleep / DISPLAY_MODE_HIGH_POWER
    LowPowerAOD --> ScreenOff: DISPLAY_MODE_OFF
    ScreenOff --> LowPowerAOD: wake
```

### 3.2 Algoritma Render `onUpdate(dc)` — `O(1)` per Frame

1. **Cek `DISPLAY_MODE_OFF`:** Jika `System has :getDisplayMode` mengembalikan `DISPLAY_MODE_OFF`, langsung `return` tanpa draw.
2. **Deteksi Mode AMOLED AOD:**
   - `isLowPower = _isSleeping || (System has :getDisplayMode && System.getDisplayMode() == System.DISPLAY_MODE_LOW_POWER)`.
   - Jika `isLowPower` dan perangkat punya `requiresBurnInProtection`:
     - Panggil `_drawAod(dc, clockTime)`:
       - Clear `#000000`.
       - Hitung pergeseran burn-in deterministik dari `clockTime.min`: `shiftX = ((min % 5) - 2) * 3` (`-6..+6 px`), `shiftY = (((min / 5) % 3) - 1) * 3` (`-3..+3 px`).
       - Gambar tanggal redup (`#566B85`), jam redup (`#8DA5C4`), dan siluet pelampung mini (`~3.72%` piksel menyala).
       - `return`.
3. **Kumpulkan Data (`DataSnapshot.collect()`):**
   - Ambil `clockTime`, `Gregorian.info`, `System.getSystemStats().battery`, `ActivityMonitor.getInfo()` (`steps`, `stepGoal`), dan HR dengan 2-level fallback (`currentHeartRate` → `getHeartRateHistory` → `null`).
   - Resolusi tema aktif: jika setting `Theme == 0 (Auto)`: jam `06..16` → Daytime, `17..19` → Evening, `20..05` → Night.
   - Pastikan `SceneResources.ensureTheme(themeId)` hanya memuat 4 layer background milik tema aktif (membebaskan tema lain).
4. **Render Berlapis (Back-to-Front, tanpa Overdraw Berlebih):**
   - **L0–L2 Background:** `sky` → `forest` (khusus Layout A/B) → `shoreline` → `lake` + aksen lingkungan (`cloud`, `rock`, `leaf`).
   - **L3 Hero Scene:** `ripples` → `wooden_box` → `cat` (pose aktif / frame animasi) → `fishing_boat` → `fishing_rod` (frame bend) → `fishing_line` → `fishing_float` (frame bob) → opsional `water_splash` + `small_fish`.
   - **L4 UI Overlay (strictly inside `r ≤ 168 px`):**
     - Jam (`FontClock`) & Tanggal (`FontSmall`) dengan drop-shadow 3 px `#152238`.
     - Progress Bar Modular (Layout B): gambar `step_goal_track`, lalu tile/clip `step_goal_fill` selebar `floor(48 * ratio) * 3 px` (atau `step_goal_complete` + `goal_star` saat `ratio >= 1.0`).
     - Baris metrik bawah dengan jarak terjaga:
       - `icon_steps` (`27×24`) + **`6 px` gap** + `stepsText`
       - `icon_battery` (`24×24`) + **`9 px` gap** + `batteryText`
       - `icon_heart_rate` (`24×24`) + **`9 px` gap** + `hrText` (disembunyikan jika setting mati atau sensor N/A)

### 3.3 Algoritma Animasi Burst 5 FPS (Battery-Conscious)

- Interval timer: **`200 ms`** (`5 FPS`), durasi **`6 tick` (`1.2 detik`)**, lalu jeda istirahat **`3.5 detik`** (`IDLE_COOLDOWN_MS`) saat layar tetap aktif di high-power mode.
- Dipicu otomatis pada `onShow()` dan `onExitSleep()`, menghormati toggle `EnableAnimations`:
  - Jika `EnableAnimations == false` atau `theme == NIGHT` → **tidak menyalakan timer** (pose statis `cat_sleeping` saat malam, hemat baterai sesuai PRD §7.2F).
  - Jika `goalRatio >= 1.0` → menyisipkan burst `ANIM_HAPPY` (`cat_happy_00..03`).
  - Rotasi 4 burst bergantian: `ANIM_BOB` (pelampung + joran melentur), `ANIM_BLINK` (kucing berkedip), `ANIM_SPLASH` (percikan air + ikan melompat + kucing kaget), dan `ANIM_TAIL` (ekor kucing bergoyang).
- `onEnterSleep()` & `onHide()` selalu memanggil `_stopAnim()` (menghentikan `_animTimer` dan `_idleTimer`) agar nol konsumsi timer di sleep/AOD mode.

### 3.4 App Settings & Lokalisasi EN/ID (On-Watch `Menu2` + Garmin Connect Mobile)

- **On-Watch (`CatFishingSettings.mc` via `AppBase.getSettingsView()`):** Menu `WatchUi.Menu2` (otomatis bilingual EN/ID) yang dapat dibuka langsung dari jam (**Customize Watch Face**) atau simulator (**Settings → Trigger App Settings**) untuk mengatur Layout, Theme, Time Format, **Language (Auto / English / Indonesia)**, toggle 5 FPS Animations, Show Steps, Show Battery, dan Show Heart Rate.
- **Native Connect IQ Indonesian (`resources-ind/strings/strings.xml`):** Mendukung lokalisasi otomatis sistem Garmin `ind`, ditambah opsi manual `Language` untuk tanggal lengkap `Hari Tanggal Bulan` (`JUM 04 DES` / `FRI 04 DEC`) dan label menu.
- **Phone (`resources/settings/settings.xml` + `properties.xml`):** Membaca & menulis key `Application.Properties` yang sama sehingga pengaturan jam dan HP selalu sinkron.

---

## 4. Rencana Verifikasi Build & REA MCP

1. **Kompilasi Ketat (`monkeyc` SDK 9.3.0):**
   - Build target `fr165` (`bin/CatFishingClub-fr165.prg`) dan `fr165m` (`bin/CatFishingClub-fr165m.prg`) dengan type checking strict (`-l 3`) + warning aktif (`-w`).
   - Build test binary (`--unit-test`) untuk memastikan seluruh `(:test)` assertions terkompilasi bersih.
   - Package export `.iq` (`bin/CatFishingClub.iq`) untuk inspeksi struktur paket lengkap.
2. **Verifikasi Artefak dengan REA MCP:**
   - `inspect_byte_entropy` pada `bin/CatFishingClub-fr165.prg`: memverifikasi SHA-256, ukuran biner, dan profil entropi payload/bytecode.
   - `audit_release_exposure` pada `bin/CatFishingClub-fr165.prg`: memastikan tidak ada kebocoran kredensial, token, atau file debug sensitif yang ikut ter-bundle.
   - `open_binary` + `inspect_artifact` pada `bin/CatFishingClub.iq`: mengaudit inventori member paket Garmin IQ (`manifest.xml`, `fr165/*.prg`, `fr165m/*.prg`, `settings.json`) dan hash integritasnya.
