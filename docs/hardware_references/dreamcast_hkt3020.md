# Nostalgia `HKT-3020` — Sub-Millimeter Hardware Reference Dossier

Covers the 128-bit **`HKT-3020`** console (`VA1` 4-layer mainboard + internal 3-rail `22 W` switching PSU + articulated `0..68°` top-loading GD-ROM optical drive + removable rear-right dial-up modem module), the scan-driven **`HKT-7700`** swept-wing controller with recessed **VMU** LCD display bay, and the grounded **`STUDIO PVM-14`** broadcast CRT bench.

> **Coordinate Frame:** `+X` right (7-slot intake vent & removable modem side), `+Y` up (bench floor at `Y = 0`), `+Z` front (4-port Maple Bus fascia facing viewer). Values in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[SCAN]` (Wesk 1:1 laser scan), `[OEM]`, `[CALIPER]`, `[DERIVED]`.

---

## 1. Console Outer Envelope (`HKT-3020`, 9-Part Wesk 1:1 Laser Scans)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Overall Width (`X`)** | **`190.1`** | `[SCAN]` | `TopScan.obj`: `190.10 mm` (`-96.49 .. +93.61`); `BottomScan.obj`: `190.09 mm` (`-95.23 .. +94.85`) |
| **Overall Depth (`Z`, back-to-front)** | **`195.5`** | `[SCAN]` | `TopScan.obj`: `195.49 mm` (`-98.92 .. +96.57`); `BottomScan.obj`: `194.30 mm` (`-103.64 .. +90.66`) |
| **Overall Height (`Y`, rear peak)** | **`76.0`** | `[OEM]` / `[SCAN]` | Combined lower tub (`~31.5 mm` outer wall to seam, `48.71 mm` w/ rear bulkhead) + upper deck (`44.74 mm` at rear peak, gentle forward wedge slope to `~63 mm` at front lip) |
| **Lower Tub Underside Taper** | `169.8 × 177.0` base → `190.1 × 193.5` waist | `[SCAN]` | `BottomScan.obj` pulls inward `~10 mm` per side along the lower curved skirt so the console visually floats over its 4 rubber feet |
| **Upper Shell Inward Draft** | `190.1 → 185.5` (`X`) | `[SCAN]` | `TopScan.obj` tapers cleanly inward (`~1.5°` draft) with warm ivory-white matte ABS (`#EAEAE6`) |
| **Circular Articulated GD-ROM Lid** | `Ø 152.0` disc (`170.55 × 174.20` w/ rear hinge wing) | `[SCAN]` | `LidScan.obj` (`170.55 × 32.63 × 174.20 mm`); hinged at rear (`Z = -90.0 mm`, `0..68°` travel); bordered by two crisp diagonal rear wing grooves |
| **Front Triangular LED Gem** | `28.2 × 18.3 × 9.9` | `[SCAN]` | `GemScan.obj` (`28.18 × 18.28 × 9.94 mm`) + `LEDGuideScan.obj`; silver-clear triangular bezel on lid front center with translucent luminous orange (`#F06018`) prism tip |
| **`POWER` & `OPEN` Buttons** | `Ø 19.6` / `Ø 20.4` | `[SCAN]` | `PowerButtonScan.obj` (`18.19 × 19.59 × 21.46 mm`, front-left); `EjectButtonScan.obj` (`20.68 × 14.72 × 20.19 mm`, front-right); flush light-gray (`#D4D4D0`) circular caps in chamfered wells |
| **Front Maple Bus Fascia (`A–D`)** | `128.9 × 22.4 × 35.2` | `[SCAN]` | `ControllerPortScan.obj` (`128.92 × 22.42 × 35.17 mm`); stepped cool light-gray front insert housing 4 evenly spaced circular-keyed 5-pin controller sockets (`A`, `B`, `C`, `D`) |
| **Removable Dial-Up Modem Module** | `70.0 × 35.1 × 115.8` | `[SCAN]` | `ExpCoverScan.obj` (`69.95 × 35.14 × 115.84 mm`); flush rear-right snap-in bay with crisp side seam and recessed rear **RJ-11 `LINE`** telephone jack |

---

## 2. Cooling Vents, Lid Bay & Rear I/O Bulkhead

### Exterior Acoustic & Thermal Vents
- **Right Flank Front Intake (`X = +94.8 mm`, `Z ∈ [+36, +66 mm]`):** **7 vertical louvers** cut cleanly ahead of the removable modem module seam.
- **Left Flank Axial Exhaust (`X = -94.8 mm`, `Z ∈ [-36, +12 mm]`):** Recessed exhaust louver bay directly opposite the internal `50 mm` axial cooling fan & aluminum heatsink tunnel.
- **Rear Lower Exhaust (`Z = -97.5 mm`, `X ∈ [-28, +32 mm]`):** **11 vertical exhaust slots** across the lower rear center-right wall.

### Rear I/O Bulkhead (`Z = -97.5 mm`)
| Port | Position `(X, Y)` (mm) | Size (mm) | Provenance | Details |
|---|---:|---:|---|---|
| **Modem `LINE` (RJ-11)** | `X = +74.0, Y = 22.0` | `13.5 × 15.5` | `[SCAN]` | Recessed RJ-11 6P2C jack integrated into the rear-right `ExpCover` modem module |
| **`AV OUT` Multi-Out** | `X = -32.0, Y = 21.0` | `21.0 × 9.5` | `[OEM]` | 16-pin wide rounded-rectangular analog RGB / VGA / S-Video / Composite + stereo audio socket |
| **`SERIAL` Port** | `X = -63.0, Y = 21.0` | `14.5 × 8.5` | `[OEM]` | 10-pin high-speed synchronous serial extension port beside `AV OUT` |
| **`AC IN` (IEC C8)** | `X = -66.0, Y = 43.0` | `21.0 × 12.5` | `[OEM]` | Figure-8 unpolarized `100–120 V AC` power inlet mounted on stepped upper-left rear shelf directly feeding internal PSU board |

---

## 3. Scan-Driven `HKT-7700` Controller w/ Recessed VMU (`4-Part Wesk Scans`)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Front Shell Envelope** | **`139.8 × 139.6 × 39.0`** | `[SCAN]` | `FrontScanQuad.obj` (`139.83 × 139.57 × 38.98 mm`); peak width `139.8 mm` across thumbstick/button lobes, sweeping down into twin ergonomic grips (`Y = -68.8 mm`) with deep curved U-arch (`Y = -41.8 mm` at center) |
| **Back Shell Envelope** | **`139.9 × 127.4 × 51.4`** | `[SCAN]` | `BackScanQuad.obj` (`139.88 × 127.43 × 51.40 mm`); houses rear twin-slot expansion pack & contoured analog `L` / `R` Hall-effect triggers |
| **VMU Display Bezel** | **`66.1 × 73.8 × 10.4`** | `[SCAN]` | `VMUBezelScanQuad.obj` (`66.11 × 73.81 × 10.41 mm`) + `VMUBracketScanQuad.obj` (`66.02 × 54.13 × 45.96 mm`); centered rounded-U light-gray frame with deeply recessed dark-teal (`#165B56`) `48×32` monochrome VMU LCD window (`31.0 × 24.5 mm`) |
| **Left Controls** | Thumbstick `Ø 19.5`, D-pad `23.5 × 23.5` | `[CALIPER]` | Sculpted light-gray concave thumbstick with dotted rim in raised circular collar (`X = -44.0, Y = +28.0`); flared `+` cross D-pad below (`X = -41.5, Y = -4.5`) |
| **Right Face Buttons** | `4× Ø 11.4` diamond | `[CALIPER]` | Color-coded domed ABS caps: **`Y`** mint-green (`#4AD080`), **`B`** sky-blue (`#2C8CE0`), **`A`** coral-red (`#E44538`), **`X`** bright-yellow (`#F5D218`) |
| **`START` & Cord** | Triangle `16.0 × 13.5`, `Ø 4.8` cord | `[CALIPER]` | Upward-pointing light-gray triangular `START` button at bottom center (`X = 0, Y = -28.0`) along concentric faceplate arc; lavender-gray (`#A4A0BA`) cord exiting bottom center into Port `A` |

---

## 4. Internal `VA1` 4-Layer Mainboard & 3-Rail `22 W` Switching PSU

1. **4-Layer `VA1` Mainboard (`162.0 × 165.0 × 1.6 mm`):** Stackup `F.Cu` / `In1.Cu (GND)` / `In2.Cu (+3.3V / +5V)` / `B.Cu`, 0 DRC violations, 100% routed connectivity, 6 M3 standoffs matching the lower tub bosses.
2. **Core 128-Bit RISC Silicon:**
   - **`U1` SH-4 (`HD6417091`, 200 MHz, 360 MIPS / 1.4 GFLOPS 128-bit FPU)** in `256-pin QFP`.
   - **`U2` PowerVR2 `CLX2` (`315-6211`, 100 MHz tile-based deferred renderer)** in `BGA/QFP` package with shared die-cast heatsink plate.
   - **`U3` AICA Sound SoC (`ARM7DI` 45 MHz + 64-ch ADPCM/PCM DSP)**.
   - **Memory Array:** `U4`/`U5` **16 MiB Main SDRAM** (64-bit @ 100 MHz), `U6` **8 MiB Video SDRAM**, `U7` **2 MiB Audio SDRAM**, `U8` **2 MiB Boot ROM + 128 KiB Flash**.
   - **Interconnects:** `J1` 50-pin **GD-ROM** mezz header, `J2` 10-pin **Front Maple Bus (4× Ports `A–D`)** FFC header, `J3` 16-pin **AV Multi-Out**, `J4` 10-pin **Serial**, `J5` **Modem G2-Bus** right-edge header, `J6` 6-pin **PSU** blade header (`+3.3V / +5V / +12V / GND`).
3. **Internal Switching PSU (`154 × 42 mm`, `22 W` Rated):** Left-side vertical switching supply accepting `AC IN` C8 and delivering three regulated rails across `J6`:
   - **`+3.3 V` (up to `3.0 A`):** SH-4 CPU, PowerVR2 CLX2, AICA, SDRAM, Boot ROM, GD-ROM logic.
   - **`+5.0 V` (up to `2.0 A`):** Maple Bus controller ports (`A–D` + VMUs), AV DAC/buffers, GD-ROM servo.
   - **`+12.0 V` (up to `1.0 A`):** GD-ROM spindle/sled motor & `50 mm` exhaust fan (`< 68 °C` peak junction temp under full 3D load).
