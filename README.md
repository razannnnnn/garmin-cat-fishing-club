# Cat Fishing Club — Garmin Forerunner 165 Watch Face

Cozy 16-bit pixel-art watch face untuk **Garmin Forerunner 165 (`fr165` & `fr165m`, 390×390 circular AMOLED)** yang menampilkan kucing tabby oranye bertopi pancing biru memancing dari perahu kayu di danau biru — lengkap dengan animasi burst 5 FPS, mode AMOLED AOD hemat baterai, menu pengaturan langsung di jam (`Menu2`), dan dukungan bahasa **Indonesia & English**.

![Daytime, Evening & Night Themes](design/previews/themes_comparison.png)

![FR165 Layout Variants & AMOLED AOD](design/previews/layouts_comparison.png)

## Dokumentasi Utama
- [PRD.md](PRD.md) — Product Requirements Document
- [docs/PROGRAMMING_PLAN.md](docs/PROGRAMMING_PLAN.md) — Rencana algoritma, prinsip Ponytail, referensi Context7 Connect IQ, dan verifikasi REA
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — Struktur folder & arsitektur runtime
- [design/layout_spec.md](design/layout_spec.md) — Geometri 390×390 & aturan safe zone
- [design/asset_manifest.md](design/asset_manifest.md) — Inventori lengkap seluruh aset pixel-art

## Prasyarat
- **Garmin Connect IQ SDK 9.3.0+** dengan device profile `fr165` (dan `fr165m`)
- Developer key (`developer_key`)
- Python 3 (opsional, hanya bila ingin me-rebuild aset PNG/font dari `tools/build_all.py`)

## Build & Verifikasi (PowerShell)

```powershell
$sdk = "$env:APPDATA\Garmin\ConnectIQ\Sdks\connectiq-sdk-win-9.3.0-2026-10-20-95888f262"
$key = "$env:USERPROFILE\developer_key"

# 1. Build FR165 binary (strict type checking)
& "$sdk\bin\monkeyc.bat" -d fr165 -f monkey.jungle -o bin\CatFishingClub-fr165.prg -y $key -l 3 -w

# 2. Build FR165 Music binary
& "$sdk\bin\monkeyc.bat" -d fr165m -f monkey.jungle -o bin\CatFishingClub-fr165m.prg -y $key -l 3 -w

# 3. Build dengan unit tests (:test)
& "$sdk\bin\monkeyc.bat" -d fr165 -f monkey.jungle -o bin\CatFishingClub-fr165-test.prg -y $key -l 3 --unit-test

# 4. Jalankan di FR165 Simulator (pastikan Connect IQ Simulator terbuka)
& "$sdk\bin\connectiq.bat"
& "$sdk\bin\monkeydo.bat" bin\CatFishingClub-fr165.prg fr165
```

## Rebuild Aset Pixel-Art
```powershell
python tools\build_all.py
```
