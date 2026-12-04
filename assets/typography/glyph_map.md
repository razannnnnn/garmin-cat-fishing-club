# Pixel Typography & Garmin BMFont Spec — Cat Fishing Club

Kedua font diekspor langsung dalam format **AngelCode BMFont (`.fnt` + `.png`)** yang dikompilasi secara native oleh Garmin Connect IQ `monkeyc` untuk Forerunner 165 (`390 × 390`).

## 1. `cat_fishing_display` (Clock Numerals)
- **Atlas:** `cat_fishing_display.png` (`256 × 126 px`, white-on-transparent untuk pewarnaan dinamis `dc.setColor`)
- **Line Height:** `64 px` (glyph angka `40 × 60 px` @ 4×, tabular fixed advance `44 px`, colon `20 px`, total `10:42` = `192 px`)
- **Glyphs (12):** `0 1 2 3 4 5 6 7 8 9 :` + spasi
- **Drop Shadow Runtime:** Gambar teks dua kali — `(x+3, y+3)` dengan warna `#152238`, lalu `(x, y)` dengan warna `#F5EBD3`.

## 2. `cat_fishing_small` (Date & Metrics)
- **Atlas:** `cat_fishing_small.png` (`512 × 71 px`, white-on-transparent)
- **Line Height:** `24 px` (glyph `15 × 21 px` @ 3×, letter spacing `3 px`)
- **Glyphs (76):** `0–9`, `A–Z`, `a–z`, `: / % + - . , ! ? ' ( ) °` + spasi

## Contoh Deklarasi `resources/fonts/fonts.xml`
```xml
<fonts>
    <font id="FontClock" filename="cat_fishing_display.fnt" filter="0123456789: " />
    <font id="FontSmall" filename="cat_fishing_small.fnt" />
</fonts>
```

Lihat `assets/typography/font_specimen.png` untuk pratinjau lengkap.
