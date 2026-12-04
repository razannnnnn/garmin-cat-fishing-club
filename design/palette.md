# Color Palette Specification — Cat Fishing Club (FR165)

Palet 16-bit retro ini dikembangkan dari 12 warna inti pada `PRD.md` §4.3 dengan tambahan ramp shading agar setiap sprite tetap crisp, konsisten, dan optimal untuk layar **Garmin Forerunner 165 AMOLED (16-bit RGB565)**.

- **Total warna master:** 35 warna (setiap sprite individual dijaga <= 16 warna agar dapat dipacking sebagai 4-bit indexed drawable di Connect IQ).
- **Kontras UI:** Teks jam `#F5EBD3` (Warm Cream) + drop shadow `#152238` diletakkan di atas kanopi hutan `#163225`/`#244D35` atau langit redup, sedangkan metrik bawah `#F5EBD3`/`#B9D0E8` di atas danau dalam `#294B8B`.

## Master Palette (Daytime) + RGB565 Check

| Grup | Token | Daytime Hex | FR165 RGB565 | Evening Hex | Night Hex |
|---|---|---|---|---|---|
| Outlines & Sky | `ink_dark` | `#152238` | `#102038` | `#152238` | `#0B1220` |
| Outlines & Sky | `black_aod` | `#000000` | `#000000` | `#000000` | `#000000` |
| Outlines & Sky | `sky_upper` | `#6BA3D6` | `#68A0D0` | `#6B4E7D` | `#101B33` |
| Outlines & Sky | `sky_horizon` | `#A8D4F0` | `#A8D4F0` | `#E89B6D` | `#1E3257` |
| Lake & Water | `water_deep` | `#294B8B` | `#284888` | `#2C3566` | `#112040` |
| Lake & Water | `water_mid` | `#3D6AB5` | `#3868B0` | `#474F85` | `#1A315E` |
| Lake & Water | `water_lake` | `#568BD5` | `#5088D0` | `#6B6AA3` | `#24437A` |
| Lake & Water | `water_shallow` | `#74B0E3` | `#70B0E0` | `#B8848E` | `#335B99` |
| Lake & Water | `water_highlight` | `#8FC7F2` | `#88C4F0` | `#F0B67F` | `#6A94C7` |
| Lake & Water | `water_foam` | `#D8EEFF` | `#D8ECF8` | `#FFE3B8` | `#B7D2ED` |
| Forest & Shore | `pine_shadow` | `#163225` | `#103020` | `#1C2330` | `#0B1A1B` |
| Forest & Shore | `forest_green` | `#244D35` | `#204C30` | `#2E3D3B` | `#132B29` |
| Forest & Shore | `leaf_mid` | `#467A49` | `#407848` | `#54634A` | `#23453E` |
| Forest & Shore | `grass_highlight` | `#79A85A` | `#78A858` | `#8E8A58` | `#3E6B57` |
| Forest & Shore | `shore_bank` | `#A8835C` | `#A88058` | `#B87B5A` | `#5E534D` |
| Forest & Shore | `shore_rock_dark` | `#6E523C` | `#685038` | `#6E523C` | `#3B3433` |
| Cat & Fishing Hat | `cat_light` | `#F2AB5E` | `#F0A858` | `#F2AB5E` | `#CC8A4E` |
| Cat & Fishing Hat | `cat_fur` | `#D9853B` | `#D88438` | `#D9853B` | `#B06932` |
| Cat & Fishing Hat | `cat_shadow` | `#A9562D` | `#A85428` | `#A9562D` | `#7D4023` |
| Cat & Fishing Hat | `cat_cream` | `#F6E5C8` | `#F0E4C8` | `#F6E5C8` | `#F6E5C8` |
| Cat & Fishing Hat | `cat_blush` | `#E07A7A` | `#E07878` | `#E07A7A` | `#E07A7A` |
| Cat & Fishing Hat | `hat_light` | `#6CA4DF` | `#68A4D8` | `#6CA4DF` | `#6CA4DF` |
| Cat & Fishing Hat | `hat_blue` | `#3B74B5` | `#3874B0` | `#3B74B5` | `#3B74B5` |
| Cat & Fishing Hat | `hat_dark` | `#234978` | `#204878` | `#234978` | `#234978` |
| Boat & Wood | `boat_body` | `#E8E1D1` | `#E8E0D0` | `#E8E1D1` | `#B8B8C2` |
| Boat & Wood | `boat_shadow` | `#B8B09E` | `#B8B098` | `#B8B09E` | `#828594` |
| Boat & Wood | `boat_trim` | `#8C4656` | `#884450` | `#8C4656` | `#693748` |
| Boat & Wood | `wood_light` | `#A86F4D` | `#A86C48` | `#A86F4D` | `#A86F4D` |
| Boat & Wood | `wood_mid` | `#805039` | `#805038` | `#805039` | `#805039` |
| Boat & Wood | `wood_dark` | `#4D2F22` | `#482C20` | `#4D2F22` | `#4D2F22` |
| Accents & UI | `float_red` | `#D94A4A` | `#D84848` | `#D94A4A` | `#D94A4A` |
| Accents & UI | `gold_star` | `#F2C94C` | `#F0C848` | `#F2C94C` | `#F2C94C` |
| Accents & UI | `text_primary` | `#F5EBD3` | `#F0E8D0` | `#F5EBD3` | `#E8E3D5` |
| Accents & UI | `text_secondary` | `#B9D0E8` | `#B8D0E8` | `#E3C5B8` | `#8FAFD1` |
| Accents & UI | `ui_track_bg` | `#1B3054` | `#183050` | `#222647` | `#0F1B33` |

## Visual Swatch

Lihat `design/previews/palette_swatch.png` untuk pratinjau perbandingan Daytime, Evening, dan Night.
