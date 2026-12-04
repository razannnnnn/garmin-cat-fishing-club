# UI/UX & Circular Layout Specification — Cat Fishing Club (Garmin FR165)

Spesifikasi layout ini dirancang khusus untuk layar bulat AMOLED **Garmin Forerunner 165 (`390 × 390 px`)** dengan grid pixel-art seragam **`130 × 130` art-px** (integer scaling **`3×`**, `1 art-px = 3 × 3 display px`).

---

## 1. Geometri Layar & Safe Area (`fr165`)

| Zona | Radius (`px`) | Art-px (`1×`) | Aturan Penggunaan |
|---|---|---|---|
| Display Bezel | `r = 195` | `65` | Batas penuh latar (langit, hutan, danau) |
| UI Safe Zone | `r ≤ 168` | `56` | Margin ≥ 27 px dari bezel untuk ikon, progress bar, dan elemen UI |
| Text Safe Zone | `r ≤ 156` | `52` | Margin ≥ 39 px dari bezel agar angka jam & metrik tidak pernah terpotong |

- **Pusat layar:** `(cx, cy) = (195, 195)` (`(65, 65)` di grid `1×`).
- **Aturan Anti-Tabrakan (PRD §5.5):** Tidak ada teks atau ikon yang boleh menumpuk wajah kucing, topi biru, joran pancing, tali, atau pelampung.

---

## 2. Z-Order Layer Stack (Memori Efisien untuk 128 KB RAM)

Layer dirender dari belakang ke depan menggunakan sprite yang di-crop rapat:

1. **L0 — Sky Strip (`y: 0..108`)**: Gradien langit / kanopi gelap bagian atas sebagai panggung kontras jam.
2. **L1 — Distant Forest & Shoreline (`y: 54..156`)**: Siluet pepohonan pinus/semak gelap, bukit tanah hangat di kanan, serta garis rumput & tepian pantai.
3. **L2 — Layered Lake Surface (`y: 156..390`)**: Gradasi 4 pita biru danau dengan highlight horizontal retro.
4. **L3 — Environmental Props**: Awan pixel, daun mengapung, batu tepi, dan riak air kecil/besar.
5. **L4 — Hero Scene (`y: 129..273`)**:
   - Bayangan perahu & riak air depan (`foreground_water_ripples`)
   - Perahu kayu-putih + kotak kayu (`fishing_boat`, `wooden_box`)
   - Kucing oranye bertopi biru (`cat_*`) dengan anchor seragam untuk animasi 5 FPS
   - Joran pancing (`fishing_rod*`), tali (`fishing_line`), pelampung (`fishing_float*`), ikan kecil & percikan air (`small_fish`, `water_splash*`)
6. **L5 — Watch UI Overlay**:
   - Jam utama (`cat_fishing_display` + drop shadow `#152238`)
   - Tanggal (`cat_fishing_small`)
   - Progress bar target langkah (`step_goal_track`, `step_goal_fill`, `goal_star`)
   - Ikon & angka metrik (Steps, Battery, Heart Rate opsional, Bluetooth opsional)

---

## 3. Spesifikasi 3 Varian Layout + Mode AOD

### Layout B — Scene with Top Time *(Rekomendasi Utama)*
Prioritas tertinggi pada keterbacaan jam instan sambil memberi ruang penuh bagi adegan kucing memancing.

| Elemen | Koordinat Display (`390×390`) | Koordinat Art (`130×130`) | Align & Catatan |
|---|---|---|---|
| Date (`JUM 04 DES` / `FRI 04 DEC`) | `y = 34..55` | `y = 11..18` | Center (`x = 195`), Hari + Tanggal + Bulan (EN / ID), warna `#F5EBD3` + shadow `#152238` |
| Time (`10:42`) | `y = 60..120` | `4×` font (`40×60 px`) | Center (`x = 195`), lebar `192 px`, bebas di atas ujung joran (`y=123`) & aman di dalam lingkaran |
| Shoreline Band | `y = 114..168` | `y = 38..56` | Latar penuh sepanjang sumbu X |
| Boat + Cat Hero | `x = 66..222, y = 147..240` | `x = 22..74, y = 49..80` | Kucing + perahu + joran mengarah kanan-atas |
| Fishing Float | `x = 267..315, y = 228..264` | `x = 89..105, y = 76..88` | Area bebas di kanan-bawah perahu, ruang khusus animasi splash/ikan |
| Step Goal Bar | `x = 117..273, y = 276..297` | `x = 39..91, y = 92..99` | Center (`w = 156 px`), di atas danau biru dalam `#294B8B` |
| Steps + Battery Row | `y = 304..328` | `y = 101..109` | Kiri: `[icon_steps 27×24 @ x=74]` + **6 px gap** + `8,420`; Kanan: `[icon_battery 24×24 @ x=224]` + **9 px gap** + `85%` |
| Optional HR / BT | `y = 331..355` | `y = 110..118` | Center-bawah: `[icon_heart_rate 24×24]` + **9 px gap** + `68` (hilang rapi jika sensor N/A) |

### Layout A — Full Fishing Scene
Menonjolkan panorama alam yang lebih tinggi (pohon hutan lebih penuh, langit terbuka lebih lapang di atas).
- **Time (`10:42`)**: Sedikit lebih tinggi (`y = 42..90`) di atas langit/pucuk pohon.
- **Date (`FRI 04`)**: Tepat di bawah jam (`y = 96..117`) dengan kontras tinggi di atas kanopi gelap.
- **Hero Scene**: Lebih besar/terpusat di tengah layar (`y = 156..270`), danau luas di bawahnya.
- **Compact Metrics**: 1 baris ringkas di bawah (`y = 324..345`) untuk Steps & Battery + mini goal star.

### Layout C — Minimal Fishing Scene
Ruang negatif lebih lega dan tenang, cocok untuk pengguna yang menyukai tampilan minimalis.
- **Date + Time**: Berpusat lega di paruh atas (`y = 54..132`) di atas langit tenang tanpa hutan tebal.
- **Hero Scene**: Komposisi perahu + kucing + pelampung ditempatkan lebih kompak di tengah-bawah (`y = 171..264`) dengan garis pantai tipis.
- **Metrics**: Hanya Steps & Battery bersih di bawah (`y = 309..330`), tanpa ikon tambahan berlebih.

### Mode AMOLED Always-On Display (AOD / Low-Power)
Memenuhi aturan perlindungan burn-in Garmin FR165 AMOLED (**< 10% piksel menyala**, latar hitam murni `#000000`, tanpa animasi kontinu):
- **Background**: `#000000` penuh (piksel mati total, hemat baterai maksimal).
- **Time**: Font pixel redup `#8FA6C4` (tanpa fill solid tebal di belakangnya), bergeser `±6 px` setiap menit (pixel-shift anti burn-in).
- **Date**: `#5A6F8A` tipis di bawah jam.
- **Micro Signature Accent**: Siluet mini pelampung atau ikon kepala kucing super tipis (~1% piksel) agar identitas *Cat Fishing Club* tetap terasa saat layar standby.

---

## 4. Hierarki Visual & Keterbacaan di Pergelangan Tangan

1. **Time** — kontras rasio > 9:1 (`#F5EBD3` di atas `#163225` / `#244D35` dengan outline/drop-shadow `#152238`).
2. **Hero Cat & Boat** — siluet hangat oranye (`#D9853B`) + putih krem (`#E8E1D1`) kontras komplementer terhadap danau biru (`#568BD5`).
3. **Date & Metrics** — ukuran `15 × 21 px` (display) dengan jarak antar-karakter lega dan ikon `21 × 21 px` sejajar baseline.
4. **Fallback State (FR-10)** — jika Heart Rate tidak tersedia tampilkan `--` atau sembunyikan slot; jika Bluetooth mati ikon disembunyikan; jika animasi tidak aktif watch face tetap cantik sebagai ilustrasi statis.
