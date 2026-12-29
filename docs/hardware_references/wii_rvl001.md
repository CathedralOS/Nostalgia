# Nostalgia `RVL-001` — Sub-Millimeter Hardware Reference Dossier

Covers the launch-model vertical-tower **`RVL-001`** console with legacy controller & memory card compatibility, its **`9.0°`** backward-canted metallic satin-silver display stand + frosted circular anti-tip stabilizer disc, the **`RVL-003`** Motion Remote, the **`242 mm`** 10-LED IR Sensor Bar, and the internal 4-layer **`RVL-CPU-01`** motherboard + Broadway/Hollywood silicon + slot-loading 12 cm optical drive.

> **Coordinate Frame (Vertical Stand Mode):** `+X` right (glossy smooth flank), `+Y` up (bench floor at `Y = 0`), `+Z` front (silver-gray slot-loading fascia facing viewer). Values in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[SCAN]` (Wesk 1:1 laser scan), `[OEM]`, `[CALIPER]`, `[DERIVED]`.

---

## 1. Console Outer Envelope & Vertical Stand (`RVL-001`)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Overall Width (`X`)** | **`44.0`** | `[OEM]` / `[SCAN]` | Main body thickness `41.8 mm` (`Top.obj`: `41.76 mm`) + stepped side panels & perimeter bevels = `44.0 mm` |
| **Overall Height (`Y`, vertical)** | **`157.0`** | `[OEM]` / `[SCAN]` | Standing height in vertical mode (`Top.obj`: `158.25 mm`, `Bottom.obj`: `158.15 mm`) |
| **Overall Depth (`Z`, back-to-front)** | **`215.4`** | `[OEM]` / `[SCAN]` | Main glossy body `207.9 mm` (`Top.obj`: `207.88 mm`) + `7.5 mm` forward-stepped silver-gray front fascia |
| **Vertical Stand Cant Angle** | **`9.0°`** backward | `[CALIPER]` | Console leans cleanly backward (`-Z`) inside the metallic satin-silver cradle; front bottom rises `~33.7 mm` higher than rear bottom |
| **Satin-Silver Display Cradle** | `56.4 × 226.0`, front H `47.4`, rear H `26.2` | `[DERIVED]` | Wedge-profile satin-silver trough with chamfered upper rim, dark anti-slip inner pad, and lowered rear cable notch clearing `DC 12V` & `AV MULTI OUT` |
| **Anti-Tip Stabilizer Disc** | **`Ø 136.0 × 2.8`** | `[DERIVED]` | Translucent frosted circular polycarbonate baseplate seated flush on `Y = 0.0`, offset slightly toward `+X` (`+14 mm`) for side-tip stability |
| **Horizontal-Mode Side Feet** | `4×` pads (`12.5 × 4.6 × 1.0`) | `[CALIPER]` | Subtle light-gray rectangular feet along the `-X` perimeter rail (hinge side) |

---

## 2. Front Fascia, Articulated Top Port Deck & Rear I/O Bulkhead

### Front Faceplate (`Z = +107.7 mm`, Cool Metallic Silver-Gray `#DCDFE6`)
- **`POWER` Button (Top-Left, `X = -9.2, Y = 139.0`):** Rectangular flush pill bar (`13.6 × 5.8 mm`) with a circular status LED pinhole on its left end (emerald green `#26E860` when ON, amber in standby) + `POWER` legend directly below.
- **`RESET` Button (`X = -9.2, Y = 123.5`):** Slimmer rectangular flush bar (`13.6 × 4.0 mm`) with `RESET` legend directly below.
- **Hinged SD Card / Red `SYNC` Door (`X ∈ [-16.2, -2.0], Y ∈ [48.0, 104.0]`):** Flush vertical cover hinged along its left (`-X`) edge. Opening reveals a dark recessed bay containing the **burnt-red rectangular `SYNC` button (`#C83A2B`) at the TOP** (`Y = 96.8 mm`) directly ABOVE the vertical **SD Card reader slot** (`Y = 70.5 mm`).
- **`EJECT` Button (`X = -9.2, Y = 24.4`):** Rectangular flush bar (`13.6 × 5.6 mm`) with `EJECT` legend directly ABOVE the button and eject triangle icon on the cap; clean `RVL-001` chin print below (`Y = 9.2 mm`).
- **Illuminated Slot-Loading Optical Aperture (`X ∈ [+7.2, +13.6], Y ∈ [14.0, 143.0]`):** Tall pill-ended vertical recess (`129.0 × 6.4 mm`) with dark dust-felt curtain slit and luminous **ice-blue (`#38C8FF`)** LED lightpipe framing the slot throat.

### Articulated Dual Top Flip Doors (`Y = 157.0 mm`)
- **Dark-Charcoal Recessed Port Deck (`#1C1F26`, `36.4 × 176.0 mm`):**
  - **4× Circular Legacy Controller Ports (Front Half, `Z = +64, +37, +10, -17 mm`):** `Ø 17.6 mm` collars, `Ø 14.2 mm` bores, flat keyway island, and recessed gold contact pins.
  - **2× Legacy Memory Card Slots (Rear Half, `Z = -48, -70 mm`):** Rectangular spring-flapped slots (`31.0 × 8.6 mm` surround).
- **2× Flush Split Top Doors:** Front 4-port door (`114.6 mm`) + rear 2-slot door (`55.6 mm`), both hinged along the `-X` top rail (`0..95°`).

### Rear Wall (`Z = -107.7 mm`, Glossy Pearl White)
| Feature | Position `(X, Y)` (mm) | Size (mm) | Provenance | Details |
|---|---|---|---|---|
| **2× USB-A 2.0 Ports** | `X = +0.8, +8.2`, `Y = 127.0` | `6.4 × 15.2` each | `[CALIPER]` | Side-by-side **vertical** silver-shielded USB-A ports in upper rear bay |
| **5×5 Exhaust Fan Grille** | Centered `X = 0, Y = 79.0` | `30.0 × 43.0` | `[CALIPER]` | Crisp **5×5 (25-cell)** white molded square perforation grid over recessed dark `45 mm` axial exhaust fan blades |
| **`SENSOR BAR` Port** | `X = +7.6, Y = 31.5` | `9.2 × 9.6` | `[OEM]` | Iconic **burnt-orange (`#D85A2A`)** square keyed 2-pin 12V IR bar connector |
| **`AV MULTI OUT`** | `X = -7.2, Y = 33.5` | `11.4 × 25.8` | `[OEM]` | Tall vertical keyed trapezoidal analog/component AV multi-out socket |
| **`DC 12V` Power Inlet** | `X = -6.2, Y = 10.2` | `15.2 × 10.6` | `[OEM]` | Horizontal 2-pin `RVL-002` (`12 V / 3.7 A / 44.4 W`) power socket clearing the stand rear notch |

---

## 3. Scan-Driven `RVL-003` Motion Remote & IR Sensor Bar

### `RVL-003` Motion Remote (Wesk 4-Part 1:1 Laser Scans)
- **Scan Envelope:** **`36.3 × 148.0 × 30.8 mm`** (`TopScan.stl`: `36.31 × 147.99 × 12.94 mm`; `BottomScan.stl`: `36.28 × 148.09 × 26.15 mm`; `B Button.stl`: `15.07 × 33.04 × 17.50 mm`; `BatteryCover.stl`: `35.78 × 88.17 × 12.97 mm`).
- **Front Control Layout (`y` from `-74` tail to `+74` IR nose):**
  - Front endcap (`y = +74.0`): glossy jet-black IR camera filter window (`29.0 × 13.5 mm`).
  - Upper-left (`x = -10.2, y = +59.5`): circular recessed `POWER` button (`Ø 6.1 mm`) with crimson power ring + `POWER` text.
  - Upper-center (`x = 0, y = +43.0`): sculpted glossy-white cross **D-pad** (`20.6 × 20.6 mm`, `6.6 mm` arms, tactile ticks).
  - Center (`x = 0, y = +20.0`): iconic large **clear-acrylic domed circular `A` button** (`Ø 13.6 mm`) with subtle `A`.
  - Mid trio (`y = -2.5`): circular **`-`** (`x = -10.5`), circular **`HOME`** (`x = 0`, cyan-blue house glyph `#38B6F0` + `HOME`), circular **`+`** (`x = +10.5`).
  - Speaker grille (`y = -15.5 .. -29.5`): **3 × 6 = 18** circular pinholes (`Ø 1.3 mm`, `3.3 × 2.75 mm` pitch).
  - Lower buttons (`x = 0`): vertical pair of circular **`1`** (`y = -40.0`) and **`2`** (`y = -53.0`, `Ø 9.4 mm`).
  - Player LEDs (`y = -62.5`): **4 recessed square windows** (`2.2 × 2.2 mm`, LED 1 glowing luminous cyan-blue `#38C8FF`), clean `RVL-003` print below (`y = -68.8`).
  - Underside & tail: curved ergonomic **`B` trigger** (`y = +34.0`), bottom extension port (`y = -74.0`), and woven light-gray wrist strap loop with slide clasp.

### IR Sensor Bar
- **Dimensions:** **`242.0 × 9.4 × 23.0 mm`** (`192 mm` brushed metallic-silver center bar + two `25 mm` smoked-black endcaps housing 5+5 dark-crimson IR emitter LEDs), perched centered atop the `STUDIO PVM-14` front bezel with a thin cable sweeping to the rear burnt-orange port.

---

## 4. Internal `RVL-CPU-01` Stack & 5-Rail Power Architecture

1. **4-Layer `RVL-CPU-01` Motherboard (`190.0 × 135.0 × 1.6 mm`):** Mounted vertically at `X = -12.8 mm` backed by a stamped steel RF shield.
2. **Core Silicon:** `U1` IBM **Broadway** PowerPC 750CL (`729 MHz`, 90 nm SOI), `U2` **Hollywood** MCM (243 MHz Vegas GPU + Starlet ARM926EJ-S IOP + 3 MiB EFB), `U3/U4` 64 MiB GDDR3 MEM2, `U5` 512 MiB Samsung SLC NAND, `WL1` BCM4318 802.11g Wi-Fi, `BT1` BCM2045 Bluetooth HCI.
3. **Thermal & Optical Stack:** Shared aluminum heatsink + copper heatpipe routing heat to the rear `45 mm` exhaust blower; right-side slot-loading 12 cm optical drive (`RVL-ODD`) accepting both 12 cm and 8 cm discs.
4. **Power Tree (`RVL-002`, `12 V / 3.7 A / 44.4 W`):** 5 regulated rails (`+1.15 V` core buck, `+1.80 V` MEM2 buck, `+3.30 V` logic/RF buck, `+5.00 V` USB/ODD buck, `+12.0 V` direct fan/spindle/Sensor Bar bus), 26 nets, 0 DRC violations, 0 opens/shorts.
